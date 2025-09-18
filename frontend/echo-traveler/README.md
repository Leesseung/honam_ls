# Echo Traveler

호남 지역 AI 기반 초개인화 여행 가이드 모바일 웹 애플리케이션

## 🚀 주요 기능

### 1. AI 기반 초개인화 추천 시스템
- 사용자 프로필 기반 맞춤형 여행지 추천
- 협업 필터링 + 콘텐츠 기반 필터링 하이브리드 알고리즘
- 실시간 위치 기반 근거리 추천

### 2. 동선 관리 및 시각화
- 개인 여행 동선 생성/수정/삭제
- 지도 위 동선 시각화 (마커 + 경로)
- 장소 순서 변경 및 메모 기능

### 3. 커뮤니티 기반 스토리텔링
- 장소별 스토리 등록/조회
- 위치 기반 실시간 스토리 알림
- 멀티미디어 콘텐츠 지원

### 4. 지도 연동
- 네이버 지도 SDK 완전 연동
- 동선 시각화 및 마커 표시
- 위치 기반 서비스

## 🛠 기술 스택

### Backend
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: SQLite (개발) / PostgreSQL (운영)
- **ML/AI**: scikit-learn, pandas, numpy
- **Authentication**: JWT (SimpleJWT)
- **API Documentation**: drf-spectacular (Swagger)

### Frontend
- **Framework**: Vue 3 + TypeScript
- **Build Tool**: Vite
- **State Management**: Pinia
- **Routing**: Vue Router
- **HTTP Client**: Axios
- **Map SDK**: Naver Maps JavaScript API

## 📦 설치 및 실행

### 1. 백엔드 설정

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### 2. 프론트엔드 설정

```bash
cd frontend/echo-traveler
npm install
cp .env.example .env.development
# .env.development 파일에서 VITE_NAVER_MAP_CLIENT_ID 설정
npm run dev
```

### 3. 네이버 지도 설정

1. [네이버 클라우드 플랫폼](https://www.ncloud.com/) 접속
2. Maps API 신청 및 Client ID 발급
3. `.env.development` 파일에 `VITE_NAVER_MAP_CLIENT_ID` 설정

## 🔧 환경 변수

### Backend (.env)
```env
DJANGO_SECRET_KEY=your-secret-key
DEBUG=true
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Frontend (.env.development)
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_NAVER_MAP_CLIENT_ID=your-naver-client-id
```

## 📱 사용법

### 1. 회원가입 및 프로필 설정
- 회원가입 후 프로필 페이지에서 취향/성향/교통수단 설정
- 현재 위치 설정으로 더 정확한 추천 받기

### 2. 여행지 추천
- 홈 페이지에서 "여행지 추천받기" 버튼 클릭
- AI가 개인 취향과 위치를 고려한 맞춤 추천 제공

### 3. 동선 관리
- 동선 페이지에서 여행 계획 생성
- 장소 추가/삭제/순서 변경
- 지도에서 동선 시각화 확인

### 4. 스토리 공유
- 스토리 페이지에서 장소별 이야기 등록
- 위치 알림 활성화로 근처 스토리 자동 감지

## 🎯 API 엔드포인트

### 인증
- `POST /api/users/signup/` - 회원가입
- `POST /api/users/token/` - 로그인
- `POST /api/users/token/refresh/` - 토큰 갱신
- `GET/PATCH /api/users/profile/` - 프로필 조회/수정

### 장소
- `GET /api/locations/` - 장소 목록
- `POST /api/locations/` - 장소 생성
- `GET /api/locations/{id}/` - 장소 상세

### 동선
- `GET /api/itineraries/` - 동선 목록
- `POST /api/itineraries/` - 동선 생성
- `POST /api/itineraries/{id}/add_place/` - 장소 추가

### 스토리
- `GET /api/stories/` - 스토리 목록
- `POST /api/stories/` - 스토리 생성

### 추천
- `POST /api/recommendations/recommend/` - 개인화 추천
- `GET /api/recommendations/popular/` - 인기 장소

## 📊 데이터베이스 모델

### UserProfile
- 사용자 취향, 성향, 교통수단, 현재 위치

### Location
- 장소명, 주소, 좌표, 카테고리, 설명

### Itinerary
- 동선 제목, 설명, 사용자 연결

### VisitedPlace
- 동선 내 방문 장소, 순서, 메모

### Story
- 스토리 제목, 내용, 장소 연결, 작성자

## 🤖 ML 추천 알고리즘

### 협업 필터링
- 유사한 사용자들의 방문 패턴 분석
- 사용자-장소 행렬 기반 추천

### 콘텐츠 기반 필터링
- 사용자 프로필과 장소 특성 매칭
- 거리 가중치 적용

### 하이브리드 추천
- 협업 필터링 (30%) + 콘텐츠 기반 (70%)
- 실시간 개인화 추천

## 🚀 배포

### Backend (Django)
```bash
pip install gunicorn
gunicorn core.wsgi:application --bind 0.0.0.0:8000
```

### Frontend (Vue)
```bash
npm run build
# dist 폴더를 웹 서버에 배포
```

## 📝 라이선스

MIT License

## 👥 기여

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
