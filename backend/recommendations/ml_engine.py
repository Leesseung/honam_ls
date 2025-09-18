import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
from django.contrib.auth.models import User
from locations.models import Location
from itineraries.models import Itinerary, VisitedPlace
from users.models import UserProfile
import math
from typing import List, Dict, Tuple
import json


class EnhancedRecommendationEngine:
    def __init__(self):
        self.location_features = None
        self.user_profiles = None
        self.location_similarity_matrix = None
        self.user_similarity_matrix = None
        self.scaler = StandardScaler()
        
    def calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """두 지점 간의 거리를 계산 (미터 단위)"""
        R = 6371e3
        φ1 = lat1 * math.pi / 180
        φ2 = lat2 * math.pi / 180
        Δφ = (lat2 - lat1) * math.pi / 180
        Δλ = (lon2 - lon1) * math.pi / 180

        a = math.sin(Δφ/2) * math.sin(Δφ/2) + math.cos(φ1) * math.cos(φ2) * math.sin(Δλ/2) * math.sin(Δλ/2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        return R * c

    def prepare_enhanced_location_features(self):
        """향상된 장소 특성 벡터 준비"""
        locations = Location.objects.all()
        features = []
        
        for location in locations:
            # 카테고리 원핫인코딩
            category_features = {
                'sight': 1 if location.category == 'sight' else 0,
                'food': 1 if location.category == 'food' else 0,
                'cafe': 1 if location.category == 'cafe' else 0,
                'museum': 1 if location.category == 'museum' else 0,
                'nature': 1 if location.category == 'nature' else 0,
            }
            
            # 키워드 기반 특성 추출
            description = location.description.lower()
            name = location.name.lower()
            text = f"{description} {name}"
            
            keyword_features = {
                'traditional': 1 if any(word in text for word in ['전통', '한옥', '문화재']) else 0,
                'modern': 1 if any(word in text for word in ['현대', '신식', '트렌드']) else 0,
                'quiet': 1 if any(word in text for word in ['조용', '평화', '힐링']) else 0,
                'active': 1 if any(word in text for word in ['활동', '체험', '스포츠']) else 0,
                'family': 1 if any(word in text for word in ['가족', '아이', '어린이']) else 0,
                'romantic': 1 if any(word in text for word in ['로맨틱', '데이트', '야경']) else 0,
                'budget_friendly': 1 if any(word in text for word in ['무료', '저렴', '공원']) else 0,
                'premium': 1 if any(word in text for word in ['고급', '프리미엄', '특급']) else 0,
                'crowded': 1 if any(word in text for word in ['인기', '유명', '명소']) else 0,
                'hidden': 1 if any(word in text for word in ['숨겨진', '로컬', '현지']) else 0,
            }
            
            # 방문 통계 (인기도)
            visit_count = VisitedPlace.objects.filter(location=location).count()
            popularity_score = min(visit_count / 10.0, 1.0)  # 정규화
            
            feature_vector = {
                'id': location.id,
                'latitude': float(location.latitude),
                'longitude': float(location.longitude),
                'popularity': popularity_score,
                **category_features,
                **keyword_features
            }
            features.append(feature_vector)
        
        self.location_features = pd.DataFrame(features)
        return self.location_features

    def prepare_enhanced_user_profiles(self):
        """향상된 사용자 프로필 벡터 준비"""
        profiles = UserProfile.objects.select_related('user').all()
        user_features = []
        
        for profile in profiles:
            # 다중 선택 취향 처리
            preferences = profile.preferences if isinstance(profile.preferences, list) else []
            preference_features = {
                'pref_food': 1 if 'food' in preferences else 0,
                'pref_history': 1 if 'history' in preferences else 0,
                'pref_nature': 1 if 'nature' in preferences else 0,
                'pref_culture': 1 if 'culture' in preferences else 0,
                'pref_activity': 1 if 'activity' in preferences else 0,
            }
            
            # 성향 원핫인코딩
            trait_features = {
                'trait_active': 1 if profile.trait == 'active' else 0,
                'trait_calm': 1 if profile.trait == 'calm' else 0,
                'trait_adventure': 1 if profile.trait == 'adventure' else 0,
                'trait_relaxed': 1 if profile.trait == 'relaxed' else 0,
            }
            
            # 예산 원핫인코딩
            budget_features = {
                'budget_low': 1 if profile.budget == 'low' else 0,
                'budget_medium': 1 if profile.budget == 'medium' else 0,
                'budget_high': 1 if profile.budget == 'high' else 0,
            }
            
            # 동반자 원핫인코딩
            companion_features = {
                'companion_solo': 1 if profile.companion == 'solo' else 0,
                'companion_couple': 1 if profile.companion == 'couple' else 0,
                'companion_family': 1 if profile.companion == 'family' else 0,
                'companion_friends': 1 if profile.companion == 'friends' else 0,
            }
            
            # 수치형 특성 정규화
            age_normalized = (profile.age or 30) / 100.0
            activity_level = (profile.activity_level or 5) / 10.0
            crowd_preference = (profile.crowd_preference or 5) / 10.0
            
            feature_vector = {
                'user_id': profile.user.id,
                'age': age_normalized,
                'activity_level': activity_level,
                'crowd_preference': crowd_preference,
                'current_latitude': float(profile.current_latitude) if profile.current_latitude else 35.1595,
                'current_longitude': float(profile.current_longitude) if profile.current_longitude else 126.8526,
                **preference_features,
                **trait_features,
                **budget_features,
                **companion_features
            }
            user_features.append(feature_vector)
        
        self.user_profiles = pd.DataFrame(user_features)
        return self.user_profiles

    def calculate_enhanced_similarity(self, user_id: int) -> List[Dict]:
        """향상된 유사도 기반 추천"""
        if self.user_profiles is None:
            self.prepare_enhanced_user_profiles()
        if self.location_features is None:
            self.prepare_enhanced_location_features()
        
        # 사용자 프로필 가져오기
        user_profile = self.user_profiles[self.user_profiles['user_id'] == user_id]
        if len(user_profile) == 0:
            return []
        
        user_profile = user_profile.iloc[0]
        visited_locations = set(self.get_user_visited_locations(user_id))
        
        recommendations = []
        
        for _, location in self.location_features.iterrows():
            if location['id'] in visited_locations:
                continue
            
            # 다중 기준 점수 계산
            scores = {}
            
            # 1. 취향 매칭 점수
            preference_score = self._calculate_preference_score(user_profile, location)
            scores['preference'] = preference_score
            
            # 2. 거리 점수
            distance_score = self._calculate_distance_score(user_profile, location)
            scores['distance'] = distance_score
            
            # 3. 인기도 점수
            popularity_score = location['popularity']
            scores['popularity'] = popularity_score
            
            # 4. 활동 레벨 매칭
            activity_score = self._calculate_activity_score(user_profile, location)
            scores['activity'] = activity_score
            
            # 5. 군중 선호도 매칭
            crowd_score = self._calculate_crowd_score(user_profile, location)
            scores['crowd'] = crowd_score
            
            # 가중 평균 계산
            weights = {
                'preference': 0.3,
                'distance': 0.2,
                'popularity': 0.15,
                'activity': 0.2,
                'crowd': 0.15
            }
            
            total_score = sum(scores[key] * weights[key] for key in scores)
            
            # 추천 이유 생성
            reason = self._generate_enhanced_reason(scores, user_profile, location)
            
            recommendations.append({
                'location_id': int(location['id']),
                'score': float(total_score),
                'reason': reason,
                'detailed_scores': scores
            })
        
        # 점수 순으로 정렬
        recommendations.sort(key=lambda x: x['score'], reverse=True)
        return recommendations[:10]

    def _calculate_preference_score(self, user_profile, location):
        """취향 매칭 점수 계산"""
        score = 0.0
        
        # 카테고리 매칭
        if user_profile['pref_food'] and location['food']:
            score += 0.8
        if user_profile['pref_history'] and (location['museum'] or location['traditional']):
            score += 0.8
        if user_profile['pref_nature'] and location['nature']:
            score += 0.8
        if user_profile['pref_culture'] and (location['museum'] or location['traditional']):
            score += 0.7
        if user_profile['pref_activity'] and location['active']:
            score += 0.7
        
        # 성향 매칭
        if user_profile['trait_active'] and location['active']:
            score += 0.3
        if user_profile['trait_calm'] and location['quiet']:
            score += 0.3
        if user_profile['trait_adventure'] and not location['traditional']:
            score += 0.2
        if user_profile['trait_relaxed'] and location['quiet']:
            score += 0.3
        
        return min(score, 1.0)

    def _calculate_distance_score(self, user_profile, location):
        """거리 점수 계산"""
        distance = self.calculate_distance(
            user_profile['current_latitude'],
            user_profile['current_longitude'],
            location['latitude'],
            location['longitude']
        )
        
        # 거리에 따른 점수 (가까울수록 높음)
        if distance < 5000:  # 5km 이내
            return 1.0
        elif distance < 20000:  # 20km 이내
            return 0.8
        elif distance < 50000:  # 50km 이내
            return 0.6
        else:
            return 0.3

    def _calculate_activity_score(self, user_profile, location):
        """활동 레벨 매칭 점수"""
        user_activity = user_profile['activity_level']
        
        if location['active'] and user_activity > 0.7:
            return 1.0
        elif location['quiet'] and user_activity < 0.4:
            return 1.0
        elif location['nature'] and 0.4 <= user_activity <= 0.7:
            return 0.8
        else:
            return 0.5

    def _calculate_crowd_score(self, user_profile, location):
        """군중 선호도 매칭 점수"""
        user_crowd_pref = user_profile['crowd_preference']
        
        if location['crowded'] and user_crowd_pref > 0.6:
            return 1.0
        elif location['hidden'] and user_crowd_pref < 0.4:
            return 1.0
        else:
            return 0.6

    def _generate_enhanced_reason(self, scores, user_profile, location):
        """향상된 추천 이유 생성"""
        reasons = []
        
        if scores['preference'] > 0.7:
            reasons.append("당신의 취향과 완벽 매칭")
        elif scores['preference'] > 0.5:
            reasons.append("당신의 취향에 적합")
        
        if scores['distance'] > 0.8:
            reasons.append("가까운 거리")
        
        if scores['popularity'] > 0.5:
            reasons.append("인기 장소")
        
        if scores['activity'] > 0.8:
            if user_profile['activity_level'] > 0.7:
                reasons.append("활동적인 당신에게 추천")
            else:
                reasons.append("편안한 휴식을 위한 장소")
        
        if scores['crowd'] > 0.8:
            if user_profile['crowd_preference'] > 0.6:
                reasons.append("활기찬 분위기")
            else:
                reasons.append("조용하고 한적한 곳")
        
        # 동반자별 추천 이유
        if user_profile['companion_family']:
            if location['family']:
                reasons.append("가족 여행에 적합")
        elif user_profile['companion_couple']:
            if location['romantic']:
                reasons.append("로맨틱한 데이트 코스")
        
        return ", ".join(reasons) if reasons else "새로운 경험을 위한 추천"

    def get_user_visited_locations(self, user_id: int) -> List[int]:
        """사용자가 방문한 장소 ID 목록 반환"""
        visited_places = VisitedPlace.objects.filter(
            itinerary__user_id=user_id
        ).select_related('location')
        return [vp.location.id for vp in visited_places]

    def get_smart_recommendations(self, user_id: int, limit: int = 10) -> List[Dict]:
        """스마트 추천 (메인 추천 함수)"""
        try:
            profile = UserProfile.objects.get(user_id=user_id)
            
            if not profile.is_ready_for_recommendation():
                # 프로필이 부족하면 인기 장소 추천
                return self.get_popular_locations(limit)
            
            # 향상된 AI 추천 실행
            return self.calculate_enhanced_similarity(user_id)[:limit]
            
        except UserProfile.DoesNotExist:
            return self.get_popular_locations(limit)

    def get_popular_locations(self, top_n: int = 10) -> List[Dict]:
        """인기 장소 추천"""
        from django.db.models import Count
        
        popular_locations = Location.objects.annotate(
            visit_count=Count('visits')
        ).order_by('-visit_count')[:top_n]
        
        recommendations = []
        for location in popular_locations:
            recommendations.append({
                'location_id': location.id,
                'score': min(float(location.visit_count) / 5.0, 1.0),
                'reason': f"인기 장소 (방문 {location.visit_count}회)"
            })
        
        return recommendations
