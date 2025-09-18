<template>
  <div class="home-page">
    <!-- 히어로 섹션 -->
    <section class="hero-section">
      <div class="container text-center">
        <div class="hero-content fade-in">
          <h1 class="hero-title">🌟 Echo Traveler</h1>
          <p class="hero-subtitle">호남 지역 AI 기반 초개인화 여행 가이드</p>
          <p class="hero-description">당신만의 특별한 여행 이야기를 만들어보세요</p>
        </div>
      </div>
    </section>

    <!-- 추천 섹션 -->
    <section class="recommendation-section">
      <div class="container">
        <div v-if="auth.isAuthenticated" class="recommendation-card card slide-in-up">
          <!-- 프로필 상태 표시 -->
          <div v-if="profileStatus" class="profile-status-bar" :class="getProfileStatusClass()">
            <div class="status-content">
              <div class="status-icon">{{ getProfileStatusIcon() }}</div>
              <div class="status-text">
                <div class="status-title">{{ getProfileStatusTitle() }}</div>
                <div class="status-subtitle">{{ getProfileStatusSubtitle() }}</div>
              </div>
              <div class="status-progress">
                <div class="progress-circle">
                  <svg viewBox="0 0 36 36" class="circular-chart">
                    <path class="circle-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
                    <path 
                      class="circle" 
                      :stroke-dasharray="`${profileStatus.completion_percentage}, 100`"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" 
                    />
                    <text x="18" y="20.35" class="percentage">{{ profileStatus.completion_percentage }}%</text>
                  </svg>
                </div>
              </div>
            </div>
            <router-link v-if="!profileStatus.profile_completed" to="/profile" class="btn btn-sm btn-primary">
              프로필 완성하기
            </router-link>
          </div>

          <div class="card-header">
            <h2 class="mb-0">🎯 {{ getRecommendationTitle() }}</h2>
            <p class="text-secondary mb-0">{{ getRecommendationDescription() }}</p>
          </div>
          
          <div class="card-body">
            <button 
              @click="requestRecommendations" 
              :disabled="loading" 
              class="btn btn-primary btn-lg w-full mb-4 recommendation-btn"
              :class="{ 'btn-success': profileStatus?.ready_for_recommendation }"
            >
              <span v-if="loading" class="spinner"></span>
              <span v-else class="btn-content">
                <span class="btn-icon">{{ getRecommendationButtonIcon() }}</span>
                <span class="btn-text">{{ getRecommendationButtonText() }}</span>
              </span>
            </button>
            
            <!-- 추천 결과 -->
            <div v-if="recommendations.length > 0" class="recommendations-list">
              <div class="recommendations-header">
                <h3 class="mb-3">✨ {{ getRecommendationResultTitle() }}</h3>
                <div class="recommendation-type-badge">
                  <span class="badge" :class="getRecommendationTypeBadgeClass()">
                    {{ getRecommendationTypeText() }}
                  </span>
                </div>
              </div>
              
              <div class="recommendations-grid">
                <div 
                  v-for="(item, index) in recommendations" 
                  :key="item.location_id" 
                  class="recommendation-item card"
                  :style="{ animationDelay: `${index * 0.1}s` }"
                >
                  <div class="card-body">
                    <div class="recommendation-header">
                      <div class="recommendation-info">
                        <h4 class="recommendation-title">
                          {{ getLocationName(item.location_id) }}
                        </h4>
                        <div class="recommendation-meta">
                          <span class="recommendation-score">
                            <span class="score-stars">{{ getStarRating(item.score) }}</span>
                            <span class="score-value">{{ item.score.toFixed(1) }}점</span>
                          </span>
                        </div>
                        <p v-if="item.reason" class="recommendation-reason">
                          {{ item.reason }}
                        </p>
                      </div>
                      <div class="recommendation-actions">
                        <button 
                          @click="addToItinerary(item.location_id)" 
                          class="btn btn-success btn-sm add-btn"
                          :disabled="addingToItinerary === item.location_id"
                        >
                          <span v-if="addingToItinerary === item.location_id" class="spinner"></span>
                          <span v-else>➕ 동선 추가</span>
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <!-- 추천 개선 제안 -->
            <div v-if="profileStatus && !profileStatus.ready_for_recommendation" class="improvement-suggestions">
              <div class="suggestion-card">
                <div class="suggestion-icon">💡</div>
                <div class="suggestion-content">
                  <h4>더 정확한 추천을 받으려면</h4>
                  <ul class="suggestion-list">
                    <li>여행 취향을 선택해주세요</li>
                    <li>여행 스타일을 설정해주세요</li>
                    <li>예산과 동반자 정보를 입력해주세요</li>
                  </ul>
                  <router-link to="/profile" class="btn btn-primary btn-sm">
                    프로필 설정하러 가기
                  </router-link>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 비로그인 사용자 -->
        <div v-else class="auth-prompt card slide-in-up">
          <div class="card-body text-center">
            <div class="auth-icon mb-3">🔐</div>
            <h3 class="mb-3">개인화된 여행 추천</h3>
            <p class="text-secondary mb-4">
              로그인하시면 AI가 당신만을 위한 특별한 여행지를 추천해드립니다.
            </p>
            <div class="auth-buttons">
              <router-link to="/login" class="btn btn-primary btn-lg">
                🚀 로그인하기
              </router-link>
              <router-link to="/signup" class="btn btn-secondary btn-lg">
                ✨ 회원가입
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 기능 소개 섹션 -->
    <section class="features-section">
      <div class="container">
        <div class="section-header">
          <h2>🎨 주요 기능</h2>
          <p class="text-secondary">Echo Traveler가 제공하는 특별한 여행 경험</p>
        </div>
        
        <div class="features-grid grid grid-cols-3">
          <div class="feature-card card">
            <div class="card-body text-center">
              <div class="feature-icon mb-3">🤖</div>
              <h3 class="feature-title">AI 개인화 추천</h3>
              <p class="text-secondary">
                당신의 취향, 예산, 동반자를 분석한 맞춤형 여행지 추천
              </p>
            </div>
          </div>
          
          <div class="feature-card card">
            <div class="card-body text-center">
              <div class="feature-icon mb-3">🗺️</div>
              <h3 class="feature-title">스마트 동선 관리</h3>
              <p class="text-secondary">
                효율적인 여행 경로 계획과 실시간 지도 시각화
              </p>
            </div>
          </div>
          
          <div class="feature-card card">
            <div class="card-body text-center">
              <div class="feature-icon mb-3">📖</div>
              <h3 class="feature-title">위치 기반 스토리</h3>
              <p class="text-secondary">
                현지인의 이야기와 숨겨진 명소 발견
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 성공 알림 토스트 -->
    <div v-if="showSuccessToast" class="success-toast">
      <div class="toast-content">
        <span class="toast-icon">🎉</span>
        <span class="toast-message">동선에 추가되었습니다!</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

interface RecommendationItem {
  location_id: number
  score: number
  reason: string
}

interface LocationItem {
  id: number
  name: string
  category: string
}

interface ProfileStatus {
  completion_percentage: number
  ready_for_recommendation: boolean
  profile_completed: boolean
}

const auth = useAuthStore()
const loading = ref(false)
const recommendations = ref<RecommendationItem[]>([])
const locations = ref<LocationItem[]>([])
const profileStatus = ref<ProfileStatus | null>(null)
const recommendationType = ref<string>('popular')
const addingToItinerary = ref<number | null>(null)
const showSuccessToast = ref(false)

const getRecommendationTitle = () => {
  if (!profileStatus.value) return 'AI 추천'
  if (profileStatus.value.ready_for_recommendation) return 'AI 맞춤 추천'
  return 'AI 추천 (프로필 완성 필요)'
}

const getRecommendationDescription = () => {
  if (!profileStatus.value) return 'AI가 분석한 추천 장소'
  if (profileStatus.value.ready_for_recommendation) {
    return '당신의 취향을 분석한 완벽한 맞춤 추천'
  }
  return '프로필을 완성하면 더 정확한 추천을 받을 수 있어요'
}

const getRecommendationButtonIcon = () => {
  if (!profileStatus.value?.ready_for_recommendation) return '🔍'
  return '✨'
}

const getRecommendationButtonText = () => {
  if (loading.value) return '추천 분석 중...'
  if (!profileStatus.value?.ready_for_recommendation) return '여행지 둘러보기'
  return 'AI 맞춤 추천받기'
}

const getRecommendationResultTitle = () => {
  switch (recommendationType.value) {
    case 'ai': return 'AI 맞춤 추천 결과'
    case 'popular': return '인기 여행지'
    default: return '추천 결과'
  }
}

const getRecommendationTypeText = () => {
  switch (recommendationType.value) {
    case 'ai': return 'AI 개인화'
    case 'popular': return '인기 장소'
    default: return '추천'
  }
}

const getRecommendationTypeBadgeClass = () => {
  switch (recommendationType.value) {
    case 'ai': return 'badge-primary'
    case 'popular': return 'badge-secondary'
    default: return 'badge-secondary'
  }
}

const getProfileStatusClass = () => {
  if (!profileStatus.value) return ''
  if (profileStatus.value.profile_completed) return 'status-completed'
  if (profileStatus.value.completion_percentage >= 50) return 'status-progress'
  return 'status-incomplete'
}

const getProfileStatusIcon = () => {
  if (!profileStatus.value) return '👤'
  if (profileStatus.value.profile_completed) return '✅'
  if (profileStatus.value.completion_percentage >= 50) return '⚡'
  return '⏰'
}

const getProfileStatusTitle = () => {
  if (!profileStatus.value) return '프로필 설정'
  if (profileStatus.value.profile_completed) return '프로필 완성!'
  if (profileStatus.value.completion_percentage >= 50) return '프로필 설정 중'
  return '프로필 설정 필요'
}

const getProfileStatusSubtitle = () => {
  if (!profileStatus.value) return ''
  if (profileStatus.value.profile_completed) return 'AI 맞춤 추천이 가능합니다'
  return `${profileStatus.value.completion_percentage}% 완료`
}

function getStarRating(score: number): string {
  const stars = Math.round(score * 5)
  return '⭐'.repeat(Math.max(1, Math.min(5, stars)))
}

function getLocationName(locationId: number): string {
  const location = locations.value.find(loc => loc.id === locationId)
  return location ? `${location.name}` : `장소 ID: ${locationId}`
}

async function fetchLocations() {
  try {
    const { data } = await api.get('/api/locations/')
    locations.value = data
  } catch (error) {
    console.error('장소 로드 실패:', error)
  }
}

async function requestRecommendations() {
  loading.value = true
  try {
    const { data } = await api.post('/api/recommendations/smart/', {})
    recommendations.value = data.items || []
    profileStatus.value = data.profile_status || null
    recommendationType.value = data.recommendation_type || 'popular'
  } catch (error) {
    console.error('추천 요청 실패:', error)
    alert('추천을 받는 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요.')
  } finally {
    loading.value = false
  }
}

async function addToItinerary(locationId: number) {
  addingToItinerary.value = locationId
  try {
    const locationName = getLocationName(locationId)
    
    // 새 동선 생성
    const { data: itinerary } = await api.post('/api/itineraries/', {
      title: `${locationName} 여행`,
      description: 'AI 추천으로 생성된 동선입니다.'
    })
    
    // 장소를 동선에 추가
    await api.post(`/api/itineraries/${itinerary.id}/add_place/`, {
      location_id: locationId,
      order: 1
    })
    
    // 성공 토스트 표시
    showSuccessToast.value = true
    setTimeout(() => {
      showSuccessToast.value = false
    }, 3000)
    
  } catch (error) {
    console.error('동선 추가 실패:', error)
    alert('동선 추가 중 오류가 발생했습니다.')
  } finally {
    addingToItinerary.value = null
  }
}

onMounted(() => {
  fetchLocations()
  if (auth.isAuthenticated) {
    requestRecommendations()
  }
})
</script>

<style scoped>
/* 기존 스타일 유지 + 새로운 스타일 추가 */
.home-page {
  min-height: calc(100vh - 200px);
}

.hero-section {
  background: linear-gradient(135deg, var(--primary-color), var(--primary-dark));
  color: var(--text-inverse);
  padding: var(--spacing-2xl) 0;
  margin-bottom: var(--spacing-2xl);
}

.hero-content {
  max-width: 600px;
  margin: 0 auto;
}

.hero-title {
  font-size: clamp(2rem, 5vw, 3rem);
  margin-bottom: var(--spacing-md);
  background: linear-gradient(45deg, #ffffff, #f0f9ff);
  background-clip: text;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.hero-subtitle {
  font-size: clamp(1.125rem, 3vw, 1.5rem);
  margin-bottom: var(--spacing-md);
  opacity: 0.9;
}

.hero-description {
  font-size: 1.125rem;
  opacity: 0.8;
  margin-bottom: 0;
}

/* 프로필 상태 바 */
.profile-status-bar {
  padding: var(--spacing-lg);
  border-radius: var(--radius-lg) var(--radius-lg) 0 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--spacing-md);
}

.profile-status-bar.status-completed {
  background: linear-gradient(135deg, #10b981, #34d399);
  color: white;
}

.profile-status-bar.status-progress {
  background: linear-gradient(135deg, #f59e0b, #fbbf24);
  color: white;
}

.profile-status-bar.status-incomplete {
  background: linear-gradient(135deg, #6b7280, #9ca3af);
  color: white;
}

.status-content {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  flex: 1;
}

.status-icon {
  font-size: 1.5rem;
}

.status-text {
  flex: 1;
}

.status-title {
  font-weight: 600;
  margin-bottom: var(--spacing-xs);
}

.status-subtitle {
  opacity: 0.9;
  font-size: 0.875rem;
}

.status-progress {
  flex-shrink: 0;
}

.progress-circle {
  width: 50px;
  height: 50px;
}

.circular-chart {
  display: block;
  margin: 0 auto;
  max-width: 100%;
  max-height: 100%;
}

.circle-bg {
  fill: none;
  stroke: rgba(255, 255, 255, 0.2);
  stroke-width: 2;
}

.circle {
  fill: none;
  stroke: white;
  stroke-width: 2;
  stroke-linecap: round;
  animation: progress 1s ease-in-out forwards;
}

.percentage {
  fill: white;
  font-family: sans-serif;
  font-size: 0.4em;
  text-anchor: middle;
  font-weight: bold;
}

@keyframes progress {
  0% {
    stroke-dasharray: 0 100;
  }
}

/* 추천 섹션 */
.recommendation-section {
  margin-bottom: var(--spacing-2xl);
}

.recommendation-card {
  max-width: 900px;
  margin: 0 auto;
  overflow: hidden;
}

.recommendation-btn {
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}

.recommendation-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: var(--shadow-xl);
}

.btn-content {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-sm);
}

.btn-icon {
  font-size: 1.25rem;
}

/* 추천 결과 */
.recommendations-list {
  border-top: 1px solid var(--border-light);
  padding-top: var(--spacing-lg);
}

.recommendations-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--spacing-lg);
}

.recommendation-type-badge {
  flex-shrink: 0;
}

.recommendations-grid {
  display: grid;
  gap: var(--spacing-md);
}

.recommendation-item {
  transition: all 0.3s ease;
  animation: slideInUp 0.5s ease-out both;
}

.recommendation-item:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
}

.recommendation-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: var(--spacing-md);
}

.recommendation-info {
  flex: 1;
}

.recommendation-title {
  font-size: 1.125rem;
  margin-bottom: var(--spacing-xs);
  color: var(--text-primary);
}

.recommendation-meta {
  margin-bottom: var(--spacing-sm);
}

.recommendation-score {
  display: flex;
  align-items: center;
  gap: var(--spacing-xs);
}

.score-stars {
  font-size: 0.875rem;
}

.score-value {
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--success-color);
}

.recommendation-reason {
  font-size: 0.875rem;
  color: var(--text-secondary);
  margin: 0;
  line-height: 1.4;
}

.recommendation-actions {
  flex-shrink: 0;
}

.add-btn {
  min-width: 100px;
  transition: all 0.2s ease;
}

.add-btn:hover:not(:disabled) {
  transform: scale(1.05);
}

/* 개선 제안 */
.improvement-suggestions {
  margin-top: var(--spacing-lg);
  padding-top: var(--spacing-lg);
  border-top: 1px solid var(--border-light);
}

.suggestion-card {
  display: flex;
  gap: var(--spacing-lg);
  padding: var(--spacing-lg);
  background: linear-gradient(135deg, #fef3c7, #fde68a);
  border-radius: var(--radius-lg);
  align-items: flex-start;
}

.suggestion-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.suggestion-content {
  flex: 1;
}

.suggestion-content h4 {
  margin-bottom: var(--spacing-sm);
  color: var(--text-primary);
}

.suggestion-list {
  margin: var(--spacing-md) 0;
  padding-left: var(--spacing-lg);
}

.suggestion-list li {
  margin-bottom: var(--spacing-xs);
  color: var(--text-secondary);
}

/* 기능 섹션 */
.features-section {
  background: var(--bg-secondary);
  padding: var(--spacing-2xl) 0;
}

.features-grid {
  max-width: 900px;
  margin: 0 auto;
}

.feature-card {
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-4px);
}

.feature-icon {
  font-size: 2.5rem;
}

.feature-title {
  font-size: 1.25rem;
  margin-bottom: var(--spacing-sm);
}

/* 인증 프롬프트 */
.auth-prompt {
  max-width: 500px;
  margin: 0 auto;
}

.auth-icon {
  font-size: 3rem;
}

.auth-buttons {
  display: flex;
  gap: var(--spacing-md);
  justify-content: center;
}

/* 성공 토스트 */
.success-toast {
  position: fixed;
  top: 100px;
  right: 20px;
  z-index: 1000;
  animation: toastSlideIn 0.3s ease-out;
}

.toast-content {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  padding: var(--spacing-md) var(--spacing-lg);
  background: var(--success-color);
  color: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  font-weight: 500;
}

.toast-icon {
  font-size: 1.25rem;
}

@keyframes toastSlideIn {
  from {
    transform: translateX(100%);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}

@keyframes slideInUp {
  from {
    transform: translateY(20px);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

/* 모바일 반응형 */
@media (max-width: 768px) {
  .hero-section {
    padding: var(--spacing-xl) 0;
  }
  
  .profile-status-bar {
    flex-direction: column;
    text-align: center;
    gap: var(--spacing-sm);
  }
  
  .status-content {
    justify-content: center;
  }
  
  .recommendations-header {
    flex-direction: column;
    align-items: stretch;
    gap: var(--spacing-sm);
  }
  
  .recommendation-header {
    flex-direction: column;
    align-items: stretch;
    gap: var(--spacing-sm);
  }
  
  .auth-buttons {
    flex-direction: column;
    align-items: center;
  }
  
  .auth-buttons .btn {
    width: 100%;
    max-width: 200px;
  }
  
  .features-grid {
    grid-template-columns: 1fr;
  }
  
  .suggestion-card {
    flex-direction: column;
    text-align: center;
  }
  
  .success-toast {
    right: 10px;
    left: 10px;
    top: 90px;
  }
}

@media (max-width: 480px) {
  .hero-section {
    padding: var(--spacing-lg) 0;
  }
  
  .recommendation-section,
  .features-section {
    margin-bottom: var(--spacing-xl);
  }
  
  .progress-circle {
    width: 40px;
    height: 40px;
  }
}
</style>
