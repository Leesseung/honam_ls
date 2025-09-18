import { ref } from 'vue'
import { initNaverMap } from './useNaverMap'

interface Location {
  id: number
  name: string
  latitude: number
  longitude: number
  category: string
  address: string
}

interface VisitedPlace {
  id: number
  location: Location
  order: number
  note: string
}

let mapInstance: any = null
let markers: any[] = []
let polylines: any[] = []

export function useItineraryMap() {
  const isMapReady = ref(false)

  async function initMap(container: HTMLElement) {
    try {
      mapInstance = await initNaverMap(container, {
        center: new (window as any).naver.maps.LatLng(35.1595, 126.8526),
        zoom: 10
      })
      isMapReady.value = true
      return mapInstance
    } catch (error) {
      console.error('지도 초기화 실패:', error)
      throw error
    }
  }

  function clearMap() {
    // 기존 마커와 선 제거
    markers.forEach(marker => marker.setMap(null))
    polylines.forEach(polyline => polyline.setMap(null))
    markers = []
    polylines = []
  }

  function addLocationMarker(location: Location, order: number) {
    if (!mapInstance) return

    const naver = (window as any).naver
    const position = new naver.maps.LatLng(location.latitude, location.longitude)
    
    // 마커 아이콘 생성 (순서 번호 포함)
    const markerContent = `
      <div style="
        background: #007bff;
        color: white;
        width: 30px;
        height: 30px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        font-size: 14px;
        border: 2px solid white;
        box-shadow: 0 2px 4px rgba(0,0,0,0.3);
      ">${order}</div>
    `
    
    const marker = new naver.maps.Marker({
      position: position,
      map: mapInstance,
      title: location.name,
      icon: {
        content: markerContent,
        size: new naver.maps.Size(30, 30),
        anchor: new naver.maps.Point(15, 15)
      }
    })

    // 마커 클릭 시 정보창 표시
    const infoWindow = new naver.maps.InfoWindow({
      content: `
        <div style="padding: 8px; max-width: 200px;">
          <div style="font-weight: bold; margin-bottom: 4px;">${order}. ${location.name}</div>
          <div style="font-size: 12px; color: #666; margin-bottom: 4px;">${location.category}</div>
          <div style="font-size: 11px; color: #888;">${location.address}</div>
        </div>
      `
    })

    naver.maps.Event.addListener(marker, 'click', () => {
      infoWindow.open(mapInstance, marker)
    })

    markers.push(marker)
    return marker
  }

  function drawItineraryPath(visitedPlaces: VisitedPlace[]) {
    if (!mapInstance || visitedPlaces.length < 2) return

    const naver = (window as any).naver
    const sortedPlaces = [...visitedPlaces].sort((a, b) => a.order - b.order)
    
    // 경로 좌표 배열 생성
    const pathCoords = sortedPlaces.map(place => 
      new naver.maps.LatLng(place.location.latitude, place.location.longitude)
    )

    // 폴리라인 생성
    const polyline = new naver.maps.Polyline({
      path: pathCoords,
      strokeColor: '#007bff',
      strokeOpacity: 0.8,
      strokeWeight: 4,
      map: mapInstance
    })

    polylines.push(polyline)

    // 모든 마커가 보이도록 지도 범위 조정
    if (sortedPlaces.length > 0) {
      const bounds = new naver.maps.LatLngBounds()
      sortedPlaces.forEach(place => {
        bounds.extend(new naver.maps.LatLng(place.location.latitude, place.location.longitude))
      })
      mapInstance.fitBounds(bounds, { padding: 50 })
    }
  }

  function showItinerary(itinerary: { visited_places: VisitedPlace[] }) {
    clearMap()
    
    if (!itinerary.visited_places || itinerary.visited_places.length === 0) {
      return
    }

    // 각 장소에 마커 추가
    itinerary.visited_places.forEach(place => {
      addLocationMarker(place.location, place.order)
    })

    // 경로 그리기
    drawItineraryPath(itinerary.visited_places)
  }

  function showAllItineraries(itineraries: { visited_places: VisitedPlace[] }[]) {
    clearMap()
    
    let allPlaces: VisitedPlace[] = []
    itineraries.forEach(itinerary => {
      if (itinerary.visited_places) {
        allPlaces = allPlaces.concat(itinerary.visited_places)
      }
    })

    if (allPlaces.length === 0) return

    // 모든 장소에 마커 추가 (동선별로 다른 색상)
    const colors = ['#007bff', '#28a745', '#ffc107', '#dc3545', '#6f42c1', '#fd7e14']
    itineraries.forEach((itinerary, index) => {
      if (itinerary.visited_places) {
        const color = colors[index % colors.length]
        itinerary.visited_places.forEach(place => {
          addLocationMarkerWithColor(place.location, place.order, color)
        })
        drawItineraryPathWithColor(itinerary.visited_places, color)
      }
    })

    // 모든 마커가 보이도록 지도 범위 조정
    const bounds = new (window as any).naver.maps.LatLngBounds()
    allPlaces.forEach(place => {
      bounds.extend(new (window as any).naver.maps.LatLng(place.location.latitude, place.location.longitude))
    })
    mapInstance.fitBounds(bounds, { padding: 50 })
  }

  function addLocationMarkerWithColor(location: Location, order: number, color: string) {
    if (!mapInstance) return

    const naver = (window as any).naver
    const position = new naver.maps.LatLng(location.latitude, location.longitude)
    
    const markerContent = `
      <div style="
        background: ${color};
        color: white;
        width: 30px;
        height: 30px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        font-size: 14px;
        border: 2px solid white;
        box-shadow: 0 2px 4px rgba(0,0,0,0.3);
      ">${order}</div>
    `
    
    const marker = new naver.maps.Marker({
      position: position,
      map: mapInstance,
      title: location.name,
      icon: {
        content: markerContent,
        size: new naver.maps.Size(30, 30),
        anchor: new naver.maps.Point(15, 15)
      }
    })

    markers.push(marker)
    return marker
  }

  function drawItineraryPathWithColor(visitedPlaces: VisitedPlace[], color: string) {
    if (!mapInstance || visitedPlaces.length < 2) return

    const naver = (window as any).naver
    const sortedPlaces = [...visitedPlaces].sort((a, b) => a.order - b.order)
    
    const pathCoords = sortedPlaces.map(place => 
      new naver.maps.LatLng(place.location.latitude, place.location.longitude)
    )

    const polyline = new naver.maps.Polyline({
      path: pathCoords,
      strokeColor: color,
      strokeOpacity: 0.8,
      strokeWeight: 4,
      map: mapInstance
    })

    polylines.push(polyline)
  }

  return {
    isMapReady,
    initMap,
    clearMap,
    showItinerary,
    showAllItineraries
  }
}
