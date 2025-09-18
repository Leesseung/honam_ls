import { ref, onMounted, onUnmounted } from 'vue'
import api from '../services/api'

interface Story {
  id: number
  title: string
  content: string
  location: {
    id: number
    name: string
    latitude: number
    longitude: number
  }
  author: {
    username: string
  }
  created_at: string
}

interface LocationAlert {
  id: string
  story: Story
  distance: number
  shown: boolean
}

const ALERT_DISTANCE = 100 // 100미터 이내에서 알림
const CHECK_INTERVAL = 5000 // 5초마다 위치 확인
const ALERT_COOLDOWN = 30000 // 30초 쿨다운

let watchId: number | null = null
let lastKnownPosition: GeolocationPosition | null = null
let alertCooldowns = new Map<string, number>()

export function useLocationAlerts() {
  const alerts = ref<LocationAlert[]>([])
  const isWatching = ref(false)
  const currentPosition = ref<{ latitude: number; longitude: number } | null>(null)
  const error = ref<string | null>(null)

  function calculateDistance(lat1: number, lon1: number, lat2: number, lon2: number): number {
    const R = 6371e3 // 지구 반지름 (미터)
    const φ1 = lat1 * Math.PI / 180
    const φ2 = lat2 * Math.PI / 180
    const Δφ = (lat2 - lat1) * Math.PI / 180
    const Δλ = (lon2 - lon1) * Math.PI / 180

    const a = Math.sin(Δφ/2) * Math.sin(Δφ/2) +
              Math.cos(φ1) * Math.cos(φ2) *
              Math.sin(Δλ/2) * Math.sin(Δλ/2)
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a))

    return R * c // 미터 단위
  }

  async function checkNearbyStories(position: GeolocationPosition) {
    try {
      const { data: stories } = await api.get('/api/stories/')
      
      const nearbyStories: LocationAlert[] = []
      
      stories.forEach((story: Story) => {
        const distance = calculateDistance(
          position.coords.latitude,
          position.coords.longitude,
          story.location.latitude,
          story.location.longitude
        )
        
        if (distance <= ALERT_DISTANCE) {
          const alertId = `story-${story.id}-${story.location.id}`
          const now = Date.now()
          const lastShown = alertCooldowns.get(alertId) || 0
          
          if (now - lastShown > ALERT_COOLDOWN) {
            nearbyStories.push({
              id: alertId,
              story,
              distance: Math.round(distance),
              shown: false
            })
          }
        }
      })
      
      // 새로운 알림만 추가
      const existingIds = new Set(alerts.value.map(a => a.id))
      const newAlerts = nearbyStories.filter(alert => !existingIds.has(alert.id))
      
      if (newAlerts.length > 0) {
        alerts.value.unshift(...newAlerts)
        
        // 알림 표시
        newAlerts.forEach(alert => {
          showStoryAlert(alert)
          alertCooldowns.set(alert.id, Date.now())
        })
      }
      
    } catch (error) {
      console.error('근처 스토리 확인 실패:', error)
    }
  }

  function showStoryAlert(alert: LocationAlert) {
    // 브라우저 알림 권한 요청
    if (Notification.permission === 'default') {
      Notification.requestPermission()
    }
    
    // 브라우저 알림 표시
    if (Notification.permission === 'granted') {
      const notification = new Notification(`📍 ${alert.story.location.name}`, {
        body: `${alert.story.title}\n${alert.distance}m 거리에 있는 이야기입니다.`,
        icon: '/favicon.ico',
        tag: alert.id
      })
      
      notification.onclick = () => {
        window.focus()
        // 스토리 상세 페이지로 이동하거나 모달 표시
        showStoryModal(alert.story)
        notification.close()
      }
    }
    
    // 인앱 알림도 표시
    alert.shown = true
  }

  function showStoryModal(story: Story) {
    // 간단한 모달 구현 (실제로는 더 복잡한 모달 컴포넌트 사용)
    const modal = document.createElement('div')
    modal.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0,0,0,0.5);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 10000;
      padding: 20px;
    `
    
    modal.innerHTML = `
      <div style="
        background: white;
        border-radius: 8px;
        padding: 24px;
        max-width: 500px;
        width: 100%;
        max-height: 80vh;
        overflow-y: auto;
        position: relative;
      ">
        <button onclick="this.closest('.modal').remove()" style="
          position: absolute;
          top: 12px;
          right: 12px;
          background: none;
          border: none;
          font-size: 24px;
          cursor: pointer;
        ">×</button>
        
        <h3 style="margin: 0 0 16px 0;">${story.title}</h3>
        <div style="margin-bottom: 16px; padding: 12px; background: #f8f9fa; border-radius: 4px;">
          <div style="font-weight: 500; margin-bottom: 4px;">📍 ${story.location.name}</div>
          <div style="font-size: 14px; color: #666;">작성자: ${story.author.username}</div>
        </div>
        <div style="line-height: 1.6; white-space: pre-wrap;">${story.content}</div>
      </div>
    `
    
    modal.className = 'modal'
    document.body.appendChild(modal)
    
    // 배경 클릭으로 닫기
    modal.addEventListener('click', (e) => {
      if (e.target === modal) {
        modal.remove()
      }
    })
  }

  function startWatching() {
    if (!navigator.geolocation) {
      error.value = '이 브라우저는 위치 서비스를 지원하지 않습니다.'
      return
    }

    if (isWatching.value) return

    isWatching.value = true
    error.value = null

    watchId = navigator.geolocation.watchPosition(
      (position) => {
        currentPosition.value = {
          latitude: position.coords.latitude,
          longitude: position.coords.longitude
        }
        lastKnownPosition = position
        checkNearbyStories(position)
      },
      (err) => {
        console.error('위치 감지 오류:', err)
        error.value = '위치를 감지할 수 없습니다.'
        isWatching.value = false
      },
      {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 30000
      }
    )
  }

  function stopWatching() {
    if (watchId !== null) {
      navigator.geolocation.clearWatch(watchId)
      watchId = null
    }
    isWatching.value = false
  }

  function clearAlerts() {
    alerts.value = []
    alertCooldowns.clear()
  }

  function dismissAlert(alertId: string) {
    const index = alerts.value.findIndex(a => a.id === alertId)
    if (index > -1) {
      alerts.value.splice(index, 1)
    }
  }

  onMounted(() => {
    // 알림 권한 요청
    if (Notification.permission === 'default') {
      Notification.requestPermission()
    }
  })

  onUnmounted(() => {
    stopWatching()
  })

  return {
    alerts,
    isWatching,
    currentPosition,
    error,
    startWatching,
    stopWatching,
    clearAlerts,
    dismissAlert
  }
}
