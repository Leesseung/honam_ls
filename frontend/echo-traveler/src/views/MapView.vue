<template>
  <section style="padding:16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
      <h2>지도</h2>
      <div style="display:flex; gap:12px;">
        <button @click="showAllItineraries" :disabled="!auth.isAuthenticated || itineraries.length === 0" style="padding:8px 16px; background:#28a745; color:white; border:none; border-radius:4px; cursor:pointer;">
          모든 동선 보기
        </button>
        <button @click="clearMapView" style="padding:8px 16px; background:#6c757d; color:white; border:none; border-radius:4px; cursor:pointer;">
          지도 초기화
        </button>
      </div>
    </div>

    <div v-if="!auth.isAuthenticated" style="text-align:center; padding:40px; background:#f8f9fa; border-radius:8px; margin-bottom:20px;">
      <p>동선을 지도에서 확인하려면 로그인이 필요합니다.</p>
      <router-link to="/login" style="display:inline-block; padding:12px 24px; background:#007bff; color:white; text-decoration:none; border-radius:6px;">로그인하기</router-link>
    </div>

    <div v-else-if="itineraries.length === 0" style="text-align:center; padding:40px; background:#f8f9fa; border-radius:8px; margin-bottom:20px;">
      <p>아직 생성된 동선이 없습니다.</p>
      <router-link to="/itineraries" style="display:inline-block; padding:12px 24px; background:#007bff; color:white; text-decoration:none; border-radius:6px;">동선 만들기</router-link>
    </div>

    <!-- 동선 선택 -->
    <div v-if="itineraries.length > 0" style="margin-bottom:20px;">
      <h3>동선 선택</h3>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button 
          v-for="itinerary in itineraries" 
          :key="itinerary.id"
          @click="showItinerary(itinerary)"
          :style="{
            padding: '8px 16px',
            background: selectedItinerary?.id === itinerary.id ? '#007bff' : '#f8f9fa',
            color: selectedItinerary?.id === itinerary.id ? 'white' : 'black',
            border: '1px solid #ddd',
            borderRadius: '4px',
            cursor: 'pointer'
          }"
        >
          {{ itinerary.title }} ({{ itinerary.visited_places?.length || 0 }}개 장소)
        </button>
      </div>
    </div>

    <!-- 지도 컨테이너 -->
    <div ref="mapRef" style="height:60vh; background:#f0f0f0; border-radius:8px; position:relative;">
      <div v-if="!isMapReady" style="position:absolute; inset:0; display:flex; align-items:center; justify-content:center; background:rgba(240,240,240,0.9); border-radius:8px;">
        <div style="text-align:center;">
          <div style="margin-bottom:8px;">지도를 불러오는 중...</div>
          <div style="font-size:12px; color:#666;">네이버 지도 Client ID가 설정되어 있는지 확인해주세요</div>
        </div>
      </div>
    </div>

    <!-- 범례 -->
    <div v-if="itineraries.length > 1" style="margin-top:16px; padding:12px; background:#f8f9fa; border-radius:8px;">
      <h4 style="margin:0 0 8px 0;">범례</h4>
      <div style="display:flex; gap:16px; flex-wrap:wrap;">
        <div v-for="(itinerary, index) in itineraries" :key="itinerary.id" style="display:flex; align-items:center; gap:8px;">
          <div :style="{
            width: '16px',
            height: '16px',
            borderRadius: '50%',
            background: colors[index % colors.length]
          }"></div>
          <span style="font-size:14px;">{{ itinerary.title }}</span>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'
import { useItineraryMap } from '../composables/useItineraryMap'

interface VisitedPlace {
  id: number
  location: {
    id: number
    name: string
    latitude: number
    longitude: number
    category: string
    address: string
  }
  order: number
  note: string
}

interface Itinerary {
  id: number
  title: string
  description: string
  visited_places: VisitedPlace[]
}

const auth = useAuthStore()
const mapRef = ref<HTMLElement | null>(null)
const itineraries = ref<Itinerary[]>([])
const selectedItinerary = ref<Itinerary | null>(null)

const { isMapReady, initMap, clearMap, showItinerary: showItineraryOnMap, showAllItineraries: showAllItinerariesOnMap } = useItineraryMap()

const colors = ['#007bff', '#28a745', '#ffc107', '#dc3545', '#6f42c1', '#fd7e14']

async function loadItineraries() {
  try {
    const { data } = await api.get('/api/itineraries/')
    itineraries.value = data
  } catch (error) {
    console.error('동선 로드 실패:', error)
  }
}

async function showItinerary(itinerary: Itinerary) {
  selectedItinerary.value = itinerary
  showItineraryOnMap(itinerary)
}

function showAllItineraries() {
  selectedItinerary.value = null
  showAllItinerariesOnMap(itineraries.value)
}

function clearMapView() {
  selectedItinerary.value = null
  clearMap()
}

onMounted(async () => {
  if (mapRef.value) {
    try {
      await initMap(mapRef.value)
    } catch (error) {
      console.error('지도 초기화 실패:', error)
    }
  }
  
  if (auth.isAuthenticated) {
    await loadItineraries()
  }
})

onUnmounted(() => {
  clearMap()
})
</script>
