<template>
  <div class="profile-page">
    <div class="container-sm">
      <!-- 프로필 완성도 -->
      <div class="profile-progress card fade-in mb-4">
        <div class="card-body">
          <div class="progress-header">
            <h3 class="mb-2">🎯 프로필 완성도</h3>
            <div class="progress-percentage">{{ completionPercentage }}%</div>
          </div>
          <div class="progress-bar">
            <div 
              class="progress-fill" 
              :style="{ width: completionPercentage + '%' }"
            ></div>
          </div>
          <p class="progress-text text-secondary">
            {{ completionPercentage >= 80 ? '🎉 완벽한 프로필입니다!' : '더 정확한 추천을 위해 프로필을 완성해보세요' }}
          </p>
        </div>
      </div>

      <div v-if="!auth.isAuthenticated" class="auth-prompt card">
        <div class="card-body text-center">
          <div class="auth-icon mb-3">🔐</div>
          <h3>프로필 설정</h3>
          <p class="text-secondary mb-4">프로필을 설정하려면 로그인이 필요합니다.</p>
          <router-link to="/login" class="btn btn-primary">로그인하기</router-link>
        </div>
      </div>

      <div v-else class="profile-form">
        <form @submit.prevent="saveProfile" class="grid gap-4">
          <!-- 기본 정보 -->
          <div class="profile-section card slide-in-up">
            <div class="card-header">
              <h3 class="mb-0">👤 기본 정보</h3>
            </div>
            <div class="card-body">
              <div class="grid grid-cols-2 gap-4">
                <div class="form-group">
                  <label class="form-label">나이</label>
                  <input 
                    v-model.number="profile.age" 
                    type="number" 
                    min="1" 
                    max="120" 
                    class="form-control" 
                    placeholder="나이를 입력하세요"
                    @input="onProfileChange"
                  />
                </div>
                <div class="form-group">
                  <label class="form-label">성별</label>
                  <select v-model="profile.gender" class="form-control" @change="onProfileChange">
                    <option value="">선택해주세요</option>
                    <option value="male">남성</option>
                    <option value="female">여성</option>
                    <option value="other">기타</option>
                  </select>
                </div>
              </div>
            </div>
          </div>

          <!-- 여행 취향 -->
          <div class="profile-section card slide-in-up">
            <div class="card-header">
              <h3 class="mb-0">🎨 여행 취향 (복수 선택 가능)</h3>
            </div>
            <div class="card-body">
              <div class="preference-grid">
                <label 
                  v-for="(label, value) in preferenceOptions" 
                  :key="value"
                  class="preference-item"
                  :class="{ active: profile.preferences.includes(value) }"
                >
                  <input 
                    type="checkbox" 
                    :value="value" 
                    v-model="profile.preferences"
                    @change="onProfileChange"
                    style="display: none;"
                  />
                  <div class="preference-content">
                    <div class="preference-icon">{{ getPreferenceIcon(value) }}</div>
                    <div class="preference-label">{{ label }}</div>
                  </div>
                </label>
              </div>
            </div>
          </div>

          <!-- 여행 스타일 -->
          <div class="profile-section card slide-in-up">
            <div class="card-header">
              <h3 class="mb-0">✨ 여행 스타일</h3>
            </div>
            <div class="card-body grid grid-cols-2 gap-4">
              <div class="form-group">
                <label class="form-label">성향</label>
                <select v-model="profile.trait" class="form-control" @change="onProfileChange">
                  <option value="">선택해주세요</option>
                  <option v-for="(label, value) in traitOptions" :key="value" :value="value">
                    {{ label }}
                  </option>
                </select>
              </div>
              <div class="form-group">
                <label class="form-label">교통수단</label>
                <select v-model="profile.transport" class="form-control" @change="onProfileChange">
                  <option value="">선택해주세요</option>
                  <option v-for="(label, value) in transportOptions" :key="value" :value="value">
                    {{ label }}
                  </option>
                </select>
              </div>
              <div class="form-group">
                <label class="form-label">예산</label>
                <select v-model="profile.budget" class="form-control" @change="onProfileChange">
                  <option value="">선택해주세요</option>
                  <option v-for="(label, value) in budgetOptions" :key="value" :value="value">
                    {{ label }}
                  </option>
                </select>
              </div>
              <div class="form-group">
                <label class="form-label">동반자</label>
                <select v-model="profile.companion" class="form-control" @change="onProfileChange">
                  <option value="">선택해주세요</option>
                  <option v-for="(label, value) in companionOptions" :key="value" :value="value">
                    {{ label }}
                  </option>
                </select>
              </div>
            </div>
          </div>

          <!-- 세부 선호도 -->
          <div class="profile-section card slide-in-up">
            <div class="card-header">
              <h3 class="mb-0">🎯 세부 선호도</h3>
            </div>
            <div class="card-body">
              <div class="slider-group">
                <div class="form-group">
                  <label class="form-label">
                    활동 강도 ({{ profile.activity_level }}/10)
                    <span class="text-muted">- {{ getActivityLevelText(profile.activity_level) }}</span>
                  </label>
                  <input 
                    type="range" 
                    min="1" 
                    max="10" 
                    v-model.number="profile.activity_level"
                    class="range-slider"
                    @input="onProfileChange"
                  />
                </div>
                <div class="form-group">
                  <label class="form-label">
                    인파 선호도 ({{ profile.crowd_preference }}/10)
                    <span class="text-muted">- {{ getCrowdPreferenceText(profile.crowd_preference) }}</span>
                  </label>
                  <input 
                    type="range" 
                    min="1" 
                    max="10" 
                    v-model.number="profile.crowd_preference"
                    class="range-slider"
                    @input="onProfileChange"
                  />
                </div>
              </div>
            </div>
          </div>

          <!-- 위치 정보 -->
          <div class="profile-section card slide-in-up">
            <div class="card-header">
              <h3 class="mb-0">📍 현재 위치</h3>
            </div>
            <div class="card-body">
              <div class="location-controls">
                <div class="location-buttons">
                  <button 
                    type="button" 
                    @click="getCurrentLocation" 
                    :disabled="locationLoading"
                    class="btn btn-success"
                  >
                    <span v-if="locationLoading" class="spinner"></span>
                    {{ locationLoading ? '위치 감지 중...' : '📍 현재 위치 사용' }}
                  </button>
                  <button 
                    type="button" 
                    @click="clearLocation" 
                    class="btn btn-secondary"
                  >
                    🗑️ 위치 초기화
                  </button>
                </div>
                <div v-if="profile.current_latitude && profile.current_longitude" class="location-info alert alert-success">
                  <div><strong>📍 현재 위치가 설정되었습니다</strong></div>
                  <div class="location-coords">
                    위도: {{ profile.current_latitude }}, 경도: {{ profile.current_longitude }}
                  </div>
                </div>
                <div v-else class="location-info alert alert-warning">
                  <div>📍 현재 위치를 설정하면 더 정확한 추천을 받을 수 있습니다.</div>
                </div>
              </div>
            </div>
          </div>

          <!-- 실시간 추천 미리보기 -->
          <div v-if="readyForRecommendation && previewRecommendations.length > 0" class="preview-section card slide-in-up">
            <div class="card-header">
              <h3 class="mb-0">✨ 추천 미리보기</h3>
              <p class="text-secondary mb-0">현재 설정으로 추천되는 장소들</p>
            </div>
            <div class="card-body">
              <div class="preview-grid">
                <div 
                  v-for="item in previewRecommendations" 
                  :key="item.location_id"
                  class="preview-item"
                >
                  <div class="preview-content">
                    <div class="preview-name">{{ getLocationName(item.location_id) }}</div>
                    <div class="preview-score">⭐ {{ item.score.toFixed(1) }}</div>
                    <div class="preview-reason text-muted">{{ item.reason }}</div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- 저장 버튼 -->
          <div class="form-actions">
            <div class="action-buttons">
              <button type="button" @click="resetProfile" class="btn btn-secondary">
                🔄 초기화
              </button>
              <button 
                type="submit" 
                :disabled="saving"
                class="btn btn-primary btn-lg"
              >
                <span v-if="saving" class="spinner"></span>
                {{ saving ? '저장 중...' : '�� 프로필 저장' }}
              </button>
            </div>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

interface UserProfile {
  age: number | null
  gender: string
  preferences: string[]
  trait: string
  transport: string
  budget: string
  companion: string
  duration: string
  current_latitude: number | null
  current_longitude: number | null
  food_preferences: string[]
  activity_level: number
  crowd_preference: number
  profile_completed: boolean
  completion_percentage?: number
  ready_for_recommendation?: boolean
}

interface LocationItem {
  id: number
  name: string
  category: string
}

interface RecommendationItem {
  location_id: number
  score: number
  reason: string
}

const auth = useAuthStore()
const saving = ref(false)
const locationLoading = ref(false)
const locations = ref<LocationItem[]>([])
const previewRecommendations = ref<RecommendationItem[]>([])

const preferenceOptions = {
  food: '맛집',
  history: '역사',
  nature: '자연',
  culture: '문화',
  activity: '액티비티'
}

const traitOptions = {
  active: '활동적',
  calm: '조용함',
  adventure: '모험적',
  relaxed: '여유로운'
}

const transportOptions = {
  car: '자차',
  public: '대중교통',
  walk: '도보',
  bike: '자전거'
}

const budgetOptions = {
  low: '10만원 이하',
  medium: '10-30만원',
  high: '30만원 이상'
}

const companionOptions = {
  solo: '혼자',
  couple: '연인/부부',
  family: '가족',
  friends: '친구들'
}

const profile = ref<UserProfile>({
  age: null,
  gender: '',
  preferences: [],
  trait: '',
  transport: '',
  budget: '',
  companion: '',
  duration: '',
  current_latitude: null,
  current_longitude: null,
  food_preferences: [],
  activity_level: 5,
  crowd_preference: 5,
  profile_completed: false
})

const completionPercentage = computed(() => {
  return profile.value.completion_percentage || 0
})

const readyForRecommendation = computed(() => {
  return profile.value.ready_for_recommendation || false
})

function getPreferenceIcon(preference: string): string {
  const icons: Record<string, string> = {
    food: '🍽️',
    history: '🏛️',
    nature: '🌿',
    culture: '🎭',
    activity: '🏃'
  }
  return icons[preference] || '📍'
}

function getActivityLevelText(level: number): string {
  if (level <= 3) return '편안한 휴식'
  if (level <= 6) return '적당한 활동'
  if (level <= 8) return '활발한 활동'
  return '극한 스포츠'
}

function getCrowdPreferenceText(level: number): string {
  if (level <= 3) return '한적한 곳 선호'
  if (level <= 6) return '보통'
  if (level <= 8) return '활기찬 곳 선호'
  return '인기 명소 선호'
}

function getLocationName(locationId: number): string {
  const location = locations.value.find(loc => loc.id === locationId)
  return location ? `${location.name}` : `장소 ID: ${locationId}`
}

let debounceTimer: number | null = null

function onProfileChange() {
  // 디바운스를 사용한 실시간 추천 미리보기
  if (debounceTimer) {
    clearTimeout(debounceTimer)
  }
  
  debounceTimer = setTimeout(async () => {
    if (readyForRecommendation.value) {
      await getPreviewRecommendations()
    }
  }, 1000) as unknown as number
}

async function getPreviewRecommendations() {
  try {
    const { data } = await api.post('/api/recommendations/quick/', {
      profile_data: profile.value
    })
    previewRecommendations.value = data.items || []
  } catch (error) {
    console.error('미리보기 추천 실패:', error)
  }
}

async function loadProfile() {
  try {
    const { data } = await api.get('/api/users/profile/')
    profile.value = { ...profile.value, ...data }
  } catch (error) {
    console.error('프로필 로드 실패:', error)
  }
}

async function loadLocations() {
  try {
    const { data } = await api.get('/api/locations/')
    locations.value = data
  } catch (error) {
    console.error('장소 로드 실패:', error)
  }
}

async function saveProfile() {
  saving.value = true
  try {
    const { data } = await api.patch('/api/users/profile/', profile.value)
    profile.value = { ...profile.value, ...data }
    
    // 저장 완료 후 실제 추천 받기
    if (readyForRecommendation.value) {
      await getPreviewRecommendations()
    }
    
    alert('🎉 프로필이 저장되었습니다!')
  } catch (error) {
    console.error('프로필 저장 실패:', error)
    alert('프로필 저장에 실패했습니다.')
  } finally {
    saving.value = false
  }
}

function resetProfile() {
  if (confirm('프로필을 초기화하시겠습니까?')) {
    profile.value = {
      age: null,
      gender: '',
      preferences: [],
      trait: '',
      transport: '',
      budget: '',
      companion: '',
      duration: '',
      current_latitude: null,
      current_longitude: null,
      food_preferences: [],
      activity_level: 5,
      crowd_preference: 5,
      profile_completed: false
    }
    previewRecommendations.value = []
  }
}

function getCurrentLocation() {
  if (!navigator.geolocation) {
    alert('이 브라우저는 위치 서비스를 지원하지 않습니다.')
    return
  }

  locationLoading.value = true
  navigator.geolocation.getCurrentPosition(
    (position) => {
      profile.value.current_latitude = Number(position.coords.latitude.toFixed(6))
      profile.value.current_longitude = Number(position.coords.longitude.toFixed(6))
      locationLoading.value = false
      onProfileChange()
    },
    (error) => {
      console.error('위치 감지 실패:', error)
      alert('위치를 감지할 수 없습니다. 브라우저 설정을 확인해주세요.')
      locationLoading.value = false
    },
    {
      enableHighAccuracy: true,
      timeout: 10000,
      maximumAge: 300000
    }
  )
}

function clearLocation() {
  profile.value.current_latitude = null
  profile.value.current_longitude = null
  onProfileChange()
}

onMounted(async () => {
  if (auth.isAuthenticated) {
    await Promise.all([loadProfile(), loadLocations()])
  }
})
</script>

<style scoped>
.profile-page {
  padding: var(--spacing-xl) 0;
  min-height: calc(100vh - 200px);
}

/* 진행률 표시 */
.profile-progress {
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  color: white;
}

.progress-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--spacing-md);
}

.progress-percentage {
  font-size: 2rem;
  font-weight: 700;
}

.progress-bar {
  height: 12px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: var(--radius-full);
  overflow: hidden;
  margin-bottom: var(--spacing-md);
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #10b981, #34d399);
  border-radius: var(--radius-full);
  transition: width 0.5s ease;
}

.progress-text {
  margin: 0;
  opacity: 0.9;
}

/* 취향 선택 그리드 */
.preference-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: var(--spacing-md);
}

.preference-item {
  cursor: pointer;
  border: 2px solid var(--border-color);
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);
  text-align: center;
  transition: all 0.2s ease;
  background: var(--bg-card);
}

.preference-item:hover {
  border-color: var(--primary-color);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

.preference-item.active {
  border-color: var(--primary-color);
  background: rgba(99, 102, 241, 0.1);
}

.preference-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--spacing-sm);
}

.preference-icon {
  font-size: 2rem;
}

.preference-label {
  font-weight: 500;
  color: var(--text-primary);
}

/* 슬라이더 */
.slider-group {
  display: grid;
  gap: var(--spacing-lg);
}

.range-slider {
  width: 100%;
  height: 8px;
  border-radius: var(--radius-full);
  background: var(--bg-tertiary);
  outline: none;
  -webkit-appearance: none;
}

.range-slider::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--primary-color);
  cursor: pointer;
  box-shadow: var(--shadow-md);
}

.range-slider::-moz-range-thumb {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--primary-color);
  cursor: pointer;
  border: none;
  box-shadow: var(--shadow-md);
}

/* 위치 정보 */
.location-controls {
  display: grid;
  gap: var(--spacing-md);
}

.location-buttons {
  display: flex;
  gap: var(--spacing-md);
  flex-wrap: wrap;
}

.location-info {
  border-radius: var(--radius-lg);
}

.location-coords {
  font-size: 0.875rem;
  opacity: 0.8;
  margin-top: var(--spacing-xs);
}

/* 미리보기 섹션 */
.preview-section {
  background: linear-gradient(135deg, #f0f9ff, #e0f2fe);
}

.preview-grid {
  display: grid;
  gap: var(--spacing-md);
}

.preview-item {
  padding: var(--spacing-md);
  background: white;
  border-radius: var(--radius-lg);
  border: 1px solid var(--border-light);
}

.preview-content {
  display: grid;
  gap: var(--spacing-xs);
}

.preview-name {
  font-weight: 500;
  color: var(--text-primary);
}

.preview-score {
  font-size: 0.875rem;
  color: var(--success-color);
}

.preview-reason {
  font-size: 0.75rem;
}

/* 액션 버튼 */
.form-actions {
  margin-top: var(--spacing-xl);
}

.action-buttons {
  display: flex;
  gap: var(--spacing-md);
  justify-content: flex-end;
}

/* 모바일 반응형 */
@media (max-width: 768px) {
  .progress-header {
    flex-direction: column;
    text-align: center;
    gap: var(--spacing-sm);
  }
  
  .preference-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .location-buttons {
    flex-direction: column;
  }
  
  .action-buttons {
    flex-direction: column;
  }
  
  .action-buttons .btn {
    width: 100%;
  }
}

@media (max-width: 480px) {
  .preference-grid {
    grid-template-columns: 1fr;
  }
  
  .grid-cols-2 {
    grid-template-columns: 1fr;
  }
}
</style>
