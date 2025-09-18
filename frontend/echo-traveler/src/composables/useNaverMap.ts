let naverMapLoaderPromise: Promise<void> | null = null

function loadNaverScript(clientId: string): Promise<void> {
  if (typeof window === 'undefined') return Promise.resolve()
  if ((window as any).naver && (window as any).naver.maps) return Promise.resolve()
  if (naverMapLoaderPromise) return naverMapLoaderPromise

  naverMapLoaderPromise = new Promise<void>((resolve, reject) => {
    const script = document.createElement('script')
    script.src = `https://oapi.map.naver.com/openapi/v3/maps.js?ncpClientId=${clientId}`
    script.async = true
    script.onload = () => resolve()
    script.onerror = () => reject(new Error('Failed to load Naver Maps script'))
    document.head.appendChild(script)
  })
  return naverMapLoaderPromise
}

export async function initNaverMap(el: HTMLElement, options?: any) {
  const clientId = import.meta.env.VITE_NAVER_MAP_CLIENT_ID
  if (!clientId) throw new Error('VITE_NAVER_MAP_CLIENT_ID 가 설정되어 있지 않습니다.')
  await loadNaverScript(clientId)
  const naver: any = (window as any).naver
  const map = new naver.maps.Map(el, {
    center: new naver.maps.LatLng(35.1595, 126.8526),
    zoom: 11,
    ...options,
  })
  return map
} 