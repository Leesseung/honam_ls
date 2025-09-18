<template>
  <section style="padding:16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
      <h2>나의 동선</h2>
      <button @click="showCreateForm = true" style="padding:12px 24px; background:#007bff; color:white; border:none; border-radius:6px; cursor:pointer;">
        새 동선 만들기
      </button>
    </div>

    <div v-if="!auth.isAuthenticated" style="text-align:center; padding:40px; background:#f8f9fa; border-radius:8px;">
      <p>동선을 관리하려면 로그인이 필요합니다.</p>
      <router-link to="/login" style="display:inline-block; padding:12px 24px; background:#007bff; color:white; text-decoration:none; border-radius:6px;">로그인하기</router-link>
    </div>

    <div v-else>
      <!-- 동선 목록 -->
      <div v-if="itineraries.length === 0" style="text-align:center; padding:40px; background:#f8f9fa; border-radius:8px;">
        <p>아직 생성된 동선이 없습니다.</p>
        <p>새 동선을 만들어보세요!</p>
      </div>

      <div v-else style="display:grid; gap:16px;">
        <div v-for="itinerary in itineraries" :key="itinerary.id" style="border:1px solid #ddd; border-radius:8px; overflow:hidden;">
          <div style="padding:16px; background:#f8f9fa; border-bottom:1px solid #ddd;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <h3 style="margin:0;">{{ itinerary.title }}</h3>
              <div style="display:flex; gap:8px;">
                <button @click="editItinerary(itinerary)" style="padding:6px 12px; background:#ffc107; color:black; border:none; border-radius:4px; cursor:pointer;">수정</button>
                <button @click="deleteItinerary(itinerary.id)" style="padding:6px 12px; background:#dc3545; color:white; border:none; border-radius:4px; cursor:pointer;">삭제</button>
              </div>
            </div>
            <p v-if="itinerary.description" style="margin:8px 0 0 0; color:#666; font-size:14px;">{{ itinerary.description }}</p>
          </div>
          
          <div style="padding:16px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
              <h4 style="margin:0;">방문 장소 ({{ itinerary.visited_places?.length || 0 }}개)</h4>
              <button @click="openAddPlaceModal(itinerary)" style="padding:6px 12px; background:#28a745; color:white; border:none; border-radius:4px; cursor:pointer;">장소 추가</button>
            </div>
            
            <div v-if="itinerary.visited_places?.length === 0" style="text-align:center; padding:20px; background:#f8f9fa; border-radius:4px; color:#666;">
              아직 추가된 장소가 없습니다.
            </div>
            
            <div v-else style="display:grid; gap:8px;">
              <div v-for="(place, index) in itinerary.visited_places" :key="place.id" style="display:flex; align-items:center; gap:12px; padding:12px; background:#f8f9fa; border-radius:4px;">
                <span style="background:#007bff; color:white; width:24px; height:24px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:12px; font-weight:bold;">{{ place.order }}</span>
                <div style="flex:1;">
                  <div style="font-weight:500;">{{ place.location.name }}</div>
                  <div style="font-size:12px; color:#666;">{{ place.location.category }} • {{ place.location.address }}</div>
                  <div v-if="place.note" style="font-size:12px; color:#888; margin-top:4px;">{{ place.note }}</div>
                </div>
                <div style="display:flex; gap:4px;">
                  <button @click="movePlaceUp(itinerary, place)" :disabled="index === 0" style="padding:4px 8px; background:#6c757d; color:white; border:none; border-radius:4px; cursor:pointer; font-size:12px;">↑</button>
                  <button @click="movePlaceDown(itinerary, place)" :disabled="index === itinerary.visited_places.length - 1" style="padding:4px 8px; background:#6c757d; color:white; border:none; border-radius:4px; cursor:pointer; font-size:12px;">↓</button>
                  <button @click="removePlace(place.id)" style="padding:4px 8px; background:#dc3545; color:white; border:none; border-radius:4px; cursor:pointer; font-size:12px;">삭제</button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 동선 생성/수정 모달 -->
    <div v-if="showCreateForm || editingItinerary" @click.self="closeForm" style="position:fixed; inset:0; background:rgba(0,0,0,0.5); display:flex; align-items:center; justify-content:center; padding:16px; z-index:1000;">
      <div style="background:white; border-radius:8px; padding:24px; max-width:500px; width:100%; max-height:80vh; overflow-y:auto;">
        <h3 style="margin:0 0 20px 0;">{{ editingItinerary ? '동선 수정' : '새 동선 만들기' }}</h3>
        <form @submit.prevent="saveItinerary" style="display:grid; gap:16px;">
          <div>
            <label style="display:block; margin-bottom:4px; font-weight:500;">제목</label>
            <input v-model="form.title" required style="width:100%; padding:8px; border:1px solid #ccc; border-radius:4px;" />
          </div>
          <div>
            <label style="display:block; margin-bottom:4px; font-weight:500;">설명</label>
            <textarea v-model="form.description" rows="3" style="width:100%; padding:8px; border:1px solid #ccc; border-radius:4px; resize:vertical;"></textarea>
          </div>
          <div style="display:flex; gap:12px; justify-content:flex-end;">
            <button type="button" @click="closeForm" style="padding:12px 24px; background:#6c757d; color:white; border:none; border-radius:6px; cursor:pointer;">취소</button>
            <button type="submit" :disabled="saving" style="padding:12px 24px; background:#007bff; color:white; border:none; border-radius:6px; cursor:pointer;">{{ saving ? '저장 중...' : '저장' }}</button>
          </div>
        </form>
      </div>
    </div>

    <!-- 장소 추가 모달 -->
    <div v-if="showAddPlaceModal" @click.self="closeAddPlaceForm" style="position:fixed; inset:0; background:rgba(0,0,0,0.5); display:flex; align-items:center; justify-content:center; padding:16px; z-index:1000;">
      <div style="background:white; border-radius:8px; padding:24px; max-width:500px; width:100%; max-height:80vh; overflow-y:auto;">
        <h3 style="margin:0 0 20px 0;">장소 추가</h3>
        <form @submit.prevent="addPlace" style="display:grid; gap:16px;">
          <div>
            <label style="display:block; margin-bottom:4px; font-weight:500;">장소 선택</label>
            <select v-model.number="placeForm.location_id" required style="width:100%; padding:8px; border:1px solid #ccc; border-radius:4px;">
              <option value="" disabled>장소를 선택하세요</option>
              <option v-for="location in locations" :key="location.id" :value="location.id">{{ location.name }} ({{ location.category }})</option>
            </select>
          </div>
          <div>
            <label style="display:block; margin-bottom:4px; font-weight:500;">메모 (선택사항)</label>
            <textarea v-model="placeForm.note" rows="2" style="width:100%; padding:8px; border:1px solid #ccc; border-radius:4px; resize:vertical;"></textarea>
          </div>
          <div style="display:flex; gap:12px; justify-content:flex-end;">
            <button type="button" @click="closeAddPlaceForm" style="padding:12px 24px; background:#6c757d; color:white; border:none; border-radius:6px; cursor:pointer;">취소</button>
            <button type="submit" :disabled="addingPlace" style="padding:12px 24px; background:#28a745; color:white; border:none; border-radius:6px; cursor:pointer;">{{ addingPlace ? '추가 중...' : '추가' }}</button>
          </div>
        </form>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

interface VisitedPlace {
  id: number
  location: {
    id: number
    name: string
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

interface Location {
  id: number
  name: string
  category: string
}

const auth = useAuthStore()
const itineraries = ref<Itinerary[]>([])
const locations = ref<Location[]>([])
const showCreateForm = ref(false)
const editingItinerary = ref<Itinerary | null>(null)
const showAddPlaceModal = ref(false)
const currentItinerary = ref<Itinerary | null>(null)
const saving = ref(false)
const addingPlace = ref(false)

const form = ref({
  title: '',
  description: ''
})

const placeForm = ref({
  location_id: null as number | null,
  note: ''
})

async function loadItineraries() {
  try {
    const { data } = await api.get('/api/itineraries/')
    itineraries.value = data
  } catch (error) {
    console.error('동선 로드 실패:', error)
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

async function saveItinerary() {
  saving.value = true
  try {
    if (editingItinerary.value) {
      await api.patch(`/api/itineraries/${editingItinerary.value.id}/`, form.value)
    } else {
      await api.post('/api/itineraries/', form.value)
    }
    await loadItineraries()
    closeForm()
  } catch (error) {
    console.error('동선 저장 실패:', error)
    alert('동선 저장에 실패했습니다.')
  } finally {
    saving.value = false
  }
}

async function deleteItinerary(id: number) {
  if (!confirm('정말로 이 동선을 삭제하시겠습니까?')) return
  
  try {
    await api.delete(`/api/itineraries/${id}/`)
    await loadItineraries()
  } catch (error) {
    console.error('동선 삭제 실패:', error)
    alert('동선 삭제에 실패했습니다.')
  }
}

function editItinerary(itinerary: Itinerary) {
  editingItinerary.value = itinerary
  form.value = {
    title: itinerary.title,
    description: itinerary.description
  }
}

function closeForm() {
  showCreateForm.value = false
  editingItinerary.value = null
  form.value = { title: '', description: '' }
}

function openAddPlaceModal(itinerary: Itinerary) {
  currentItinerary.value = itinerary
  showAddPlaceModal.value = true
  placeForm.value = { location_id: null, note: '' }
}

function closeAddPlaceForm() {
  showAddPlaceModal.value = false
  currentItinerary.value = null
  placeForm.value = { location_id: null, note: '' }
}

async function addPlace() {
  if (!currentItinerary.value || !placeForm.value.location_id) return
  
  addingPlace.value = true
  try {
    await api.post(`/api/itineraries/${currentItinerary.value.id}/add_place/`, {
      location_id: placeForm.value.location_id,
      note: placeForm.value.note
    })
    await loadItineraries()
    closeAddPlaceForm()
  } catch (error) {
    console.error('장소 추가 실패:', error)
    alert('장소 추가에 실패했습니다.')
  } finally {
    addingPlace.value = false
  }
}

async function removePlace(placeId: number) {
  if (!confirm('정말로 이 장소를 삭제하시겠습니까?')) return
  
  try {
    await api.delete(`/api/visited-places/${placeId}/`)
    await loadItineraries()
  } catch (error) {
    console.error('장소 삭제 실패:', error)
    alert('장소 삭제에 실패했습니다.')
  }
}

async function movePlaceUp(itinerary: Itinerary, place: VisitedPlace) {
  const currentIndex = itinerary.visited_places.findIndex(p => p.id === place.id)
  if (currentIndex <= 0) return
  
  const newOrder = itinerary.visited_places[currentIndex - 1].order
  await updatePlaceOrder(place.id, newOrder)
}

async function movePlaceDown(itinerary: Itinerary, place: VisitedPlace) {
  const currentIndex = itinerary.visited_places.findIndex(p => p.id === place.id)
  if (currentIndex >= itinerary.visited_places.length - 1) return
  
  const newOrder = itinerary.visited_places[currentIndex + 1].order
  await updatePlaceOrder(place.id, newOrder)
}

async function updatePlaceOrder(placeId: number, newOrder: number) {
  try {
    await api.patch(`/api/visited-places/${placeId}/`, { order: newOrder })
    await loadItineraries()
  } catch (error) {
    console.error('순서 변경 실패:', error)
    alert('순서 변경에 실패했습니다.')
  }
}

onMounted(() => {
  if (auth.isAuthenticated) {
    loadItineraries()
    loadLocations()
  }
})
</script>
