<template>
  <section style="padding:16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
      <h2>스토리</h2>
      <div style="display:flex; gap:12px;">
        <button @click="toggleLocationAlerts" :style="{
          padding: '8px 16px',
          background: locationAlerts.isWatching ? '#dc3545' : '#28a745',
          color: 'white',
          border: 'none',
          borderRadius: '4px',
          cursor: 'pointer'
        }">
          {{ locationAlerts.isWatching ? '위치 알림 중지' : '위치 알림 시작' }}
        </button>
        <button @click="locationAlerts.clearAlerts()" style="padding:8px 16px; background:#6c757d; color:white; border:none; border-radius:4px; cursor:pointer;">
          알림 초기화
        </button>
      </div>
    </div>

    <!-- 위치 알림 상태 -->
    <div v-if="locationAlerts.isWatching" style="margin-bottom:20px; padding:12px; background:#d4edda; border:1px solid #c3e6cb; border-radius:4px;">
      <div style="display:flex; align-items:center; gap:8px;">
        <div style="width:8px; height:8px; background:#28a745; border-radius:50%; animation:pulse 2s infinite;"></div>
        <span>위치 기반 스토리 알림이 활성화되었습니다.</span>
      </div>
      <div v-if="locationAlerts.currentPosition" style="margin-top:4px; font-size:12px; color:#666;">
        현재 위치: {{ locationAlerts.currentPosition.latitude.toFixed(6) }}, {{ locationAlerts.currentPosition.longitude.toFixed(6) }}
      </div>
    </div>

    <div v-if="locationAlerts.error" style="margin-bottom:20px; padding:12px; background:#f8d7da; border:1px solid #f5c6cb; border-radius:4px; color:#721c24;">
      {{ locationAlerts.error }}
    </div>

    <!-- 활성 알림 목록 -->
    <div v-if="locationAlerts.alerts.length > 0" style="margin-bottom:20px;">
      <h3>근처 스토리 알림</h3>
      <div style="display:grid; gap:8px;">
        <div v-for="alert in locationAlerts.alerts" :key="alert.id" style="padding:12px; background:#fff3cd; border:1px solid #ffeaa7; border-radius:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
              <div style="font-weight:500;">📍 {{ alert.story.location.name }}</div>
              <div style="font-size:14px; color:#666; margin:4px 0;">{{ alert.story.title }}</div>
              <div style="font-size:12px; color:#888;">{{ alert.distance }}m 거리</div>
            </div>
            <div style="display:flex; gap:4px;">
              <button @click="showStoryModal(alert.story)" style="padding:4px 8px; background:#007bff; color:white; border:none; border-radius:4px; cursor:pointer; font-size:12px;">보기</button>
              <button @click="locationAlerts.dismissAlert(alert.id)" style="padding:4px 8px; background:#6c757d; color:white; border:none; border-radius:4px; cursor:pointer; font-size:12px;">닫기</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div v-if="!auth.isAuthenticated" style="text-align:center; padding:40px; background:#f8f9fa; border-radius:8px;">
      <p>스토리를 작성하려면 로그인이 필요합니다.</p>
      <router-link to="/login" style="display:inline-block; padding:12px 24px; background:#007bff; color:white; text-decoration:none; border-radius:6px;">로그인하기</router-link>
    </div>

    <div v-else>
      <!-- 스토리 작성 폼 -->
      <div style="margin:12px 0;">
        <button @click="showForm = !showForm" style="padding:12px 24px; background:#007bff; color:white; border:none; border-radius:6px; cursor:pointer;">
          {{ showForm ? '닫기' : '스토리 작성' }}
        </button>
        <form v-if="showForm" @submit.prevent="onSubmit" style="display:grid; gap:8px; margin-top:12px; max-width:560px;">
          <input v-model="title" placeholder="제목" required style="padding:8px; border:1px solid #ccc; border-radius:4px;" />
          <textarea v-model="content" placeholder="내용" rows="5" required style="padding:8px; border:1px solid #ccc; border-radius:4px; resize:vertical;"></textarea>
          <select v-model.number="locationId" required style="padding:8px; border:1px solid #ccc; border-radius:4px;">
            <option value="" disabled>장소를 선택하세요</option>
            <option v-for="loc in locations" :key="loc.id" :value="loc.id">{{ loc.name }} ({{ loc.category }})</option>
          </select>
          <button type="submit" :disabled="saving" style="padding:12px 24px; background:#28a745; color:white; border:none; border-radius:6px; cursor:pointer;">
            {{ saving ? '등록 중...' : '등록' }}
          </button>
        </form>
      </div>

      <!-- 스토리 목록 -->
      <div style="margin-top:20px;">
        <h3>모든 스토리</h3>
        <div v-if="stories.length === 0" style="text-align:center; padding:40px; background:#f8f9fa; border-radius:8px;">
          <p>아직 등록된 스토리가 없습니다.</p>
        </div>
        <div v-else style="display:grid; gap:12px;">
          <div v-for="story in stories" :key="story.id" style="border:1px solid #ddd; border-radius:8px; overflow:hidden;">
            <div style="padding:16px; background:#f8f9fa; border-bottom:1px solid #ddd;">
              <div style="display:flex; justify-content:space-between; align-items:center;">
                <h4 style="margin:0;">{{ story.title }}</h4>
                <div style="font-size:12px; color:#666;">{{ new Date(story.created_at).toLocaleDateString() }}</div>
              </div>
              <div style="margin-top:4px; font-size:14px; color:#666;">
                📍 {{ story.location.name }} • 작성자: {{ story.author.username }}
              </div>
            </div>
            <div style="padding:16px;">
              <p style="margin:0; line-height:1.6; white-space:pre-wrap;">{{ story.content }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 스토리 모달 -->
    <div v-if="selectedStory" @click.self="selectedStory = null" style="position:fixed; inset:0; background:rgba(0,0,0,0.5); display:flex; align-items:center; justify-content:center; padding:16px; z-index:1000;">
      <div style="background:white; border-radius:8px; padding:24px; max-width:600px; width:100%; max-height:80vh; overflow-y:auto;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
          <h3 style="margin:0;">{{ selectedStory.title }}</h3>
          <button @click="selectedStory = null" style="background:none; border:none; font-size:24px; cursor:pointer;">×</button>
        </div>
        <div style="margin-bottom:16px; padding:12px; background:#f8f9fa; border-radius:4px;">
          <div style="font-weight:500; margin-bottom:4px;">�� {{ selectedStory.location.name }}</div>
          <div style="font-size:14px; color:#666;">작성자: {{ selectedStory.author.username }} • {{ new Date(selectedStory.created_at).toLocaleDateString() }}</div>
        </div>
        <div style="line-height:1.6; white-space:pre-wrap;">{{ selectedStory.content }}</div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'
import { useLocationAlerts } from '../composables/useLocationAlerts'

interface StoryItem { 
  id: number
  title: string
  content: string
  location: { id: number; name: string }
  author: { username: string }
  created_at: string
}
interface LocationItem { id: number; name: string; category: string }

const auth = useAuthStore()
const locationAlerts = useLocationAlerts()
const stories = ref<StoryItem[]>([])
const locations = ref<LocationItem[]>([])
const showForm = ref(false)
const selectedStory = ref<StoryItem | null>(null)
const title = ref('')
const content = ref('')
const locationId = ref<number | null>(null)
const saving = ref(false)

function toggleLocationAlerts() {
  if (locationAlerts.isWatching.value) {
    locationAlerts.stopWatching()
  } else {
    locationAlerts.startWatching()
  }
}

function showStoryModal(story: StoryItem) {
  selectedStory.value = story
}

async function fetchStories() {
  const { data } = await api.get('/api/stories/')
  stories.value = data
}

async function fetchLocations() {
  const { data } = await api.get('/api/locations/')
  locations.value = data
}

async function onSubmit() {
  if (!locationId.value) return
  saving.value = true
  try {
    await api.post('/api/stories/', {
      title: title.value,
      content: content.value,
      location: locationId.value,
    })
    title.value = ''
    content.value = ''
    locationId.value = null
    showForm.value = false
    await fetchStories()
  } catch (error) {
    console.error('스토리 등록 실패:', error)
    alert('스토리 등록에 실패했습니다.')
  } finally {
    saving.value = false
  }
}

onMounted(async () => {
  await Promise.all([fetchStories(), fetchLocations()])
})
</script>

<style>
@keyframes pulse {
  0% { opacity: 1; }
  50% { opacity: 0.5; }
  100% { opacity: 1; }
}
</style>
