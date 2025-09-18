from rest_framework import views, permissions, status
from rest_framework.response import Response
from users.models import UserProfile
from .ml_engine import EnhancedRecommendationEngine
from .serializers import RecommendationResponseSerializer
import logging

logger = logging.getLogger(__name__)


class SmartRecommendView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            user_id = request.user.id
            engine = EnhancedRecommendationEngine()
            
            # 스마트 추천 실행
            recommendations = engine.get_smart_recommendations(user_id, limit=10)
            
            # 프로필 완성도 체크
            try:
                profile = UserProfile.objects.get(user_id=user_id)
                profile_status = {
                    'completion_percentage': profile.get_completion_percentage(),
                    'ready_for_recommendation': profile.is_ready_for_recommendation(),
                    'profile_completed': profile.profile_completed
                }
            except UserProfile.DoesNotExist:
                profile_status = {
                    'completion_percentage': 0,
                    'ready_for_recommendation': False,
                    'profile_completed': False
                }
            
            response_data = {
                'items': recommendations,
                'profile_status': profile_status,
                'recommendation_type': 'ai' if profile_status['ready_for_recommendation'] else 'popular'
            }
            
            logger.info(f"Generated {len(recommendations)} recommendations for user {user_id}")
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.error(f"Recommendation error for user {request.user.id}: {str(e)}")
            
            # 오류 발생 시 기본 추천 반환
            try:
                engine = EnhancedRecommendationEngine()
                recommendations = engine.get_popular_locations(10)
                response_data = {
                    'items': recommendations,
                    'profile_status': {'completion_percentage': 0, 'ready_for_recommendation': False},
                    'recommendation_type': 'fallback'
                }
                return Response(response_data, status=status.HTTP_200_OK)
            except Exception as fallback_error:
                logger.error(f"Fallback recommendation error: {str(fallback_error)}")
                return Response(
                    {"error": "추천을 생성할 수 없습니다."}, 
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )


class QuickRecommendView(views.APIView):
    """프로필 기반 즉시 추천 (프로필 작성 후 바로 호출)"""
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            user_id = request.user.id
            
            # 프로필 데이터가 요청에 포함된 경우 임시로 사용
            profile_data = request.data.get('profile_data', {})
            
            engine = EnhancedRecommendationEngine()
            
            if profile_data:
                # 임시 프로필로 추천 생성
                recommendations = self._get_recommendations_with_temp_profile(
                    engine, user_id, profile_data
                )
                recommendation_type = 'preview'
            else:
                # 저장된 프로필로 추천 생성
                recommendations = engine.get_smart_recommendations(user_id, limit=5)
                recommendation_type = 'saved'
            
            response_data = {
                'items': recommendations,
                'recommendation_type': recommendation_type
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.error(f"Quick recommendation error: {str(e)}")
            return Response(
                {"error": "추천을 생성할 수 없습니다."}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    def _get_recommendations_with_temp_profile(self, engine, user_id, profile_data):
        """임시 프로필 데이터로 추천 생성"""
        # 간단한 규칙 기반 추천
        recommendations = []
        
        # 기본 추천 로직 (실제로는 더 복잡한 로직 필요)
        preferences = profile_data.get('preferences', [])
        budget = profile_data.get('budget', 'medium')
        
        # 예시 추천 (실제 구현에서는 ML 엔진 사용)
        if 'food' in preferences:
            recommendations.append({
                'location_id': 7,  # 전주 비빔밥 맛집
                'score': 0.9,
                'reason': '맛집 취향에 완벽 매칭'
            })
        
        if 'nature' in preferences:
            recommendations.append({
                'location_id': 2,  # 순천만습지
                'score': 0.85,
                'reason': '자연 애호가를 위한 추천'
            })
        
        return recommendations


class PopularLocationsView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        try:
            engine = EnhancedRecommendationEngine()
            recommendations = engine.get_popular_locations(10)
            
            response_data = {
                'items': recommendations,
                'recommendation_type': 'popular'
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(f"Popular locations error: {str(e)}")
            return Response(
                {"error": "인기 장소를 불러올 수 없습니다."}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
