# 🌟 Echo Traveler

호남 지역 AI 기반 초개인화 여행 가이드 모바일 웹 애플리케이션

## 📋 목차

- [프로젝트 소개](#프로젝트-소개)
- [주요 기능](#주요-기능)
- [기술 스택](#기술-스택)
- [빠른 시작](#빠른-시작)
- [수동 설치](#수동-설치)
- [환경 변수 설정](#환경-변수-설정)
- [API 문서](#api-문서)
- [프로젝트 구조](#프로젝트-구조)
- [개발 가이드](#개발-가이드)
- [배포](#배포)
- [라이선스](#라이선스)

## 🎯 프로젝트 소개

Echo Traveler는 AI 기술을 활용하여 사용자의 취향, 예산, 동반자, 위치 등을 종합적으로 분석해 호남 지역의 맞춤형 여행지를 추천하는 스마트 여행 가이드입니다.

### 🌟 핵심 가치
- **개인화**: 사용자별 맞춤 추천
- **지역성**: 호남 지역 특화 콘텐츠
- **상호작용**: 커뮤니티 기반 스토리 공유
- **접근성**: 모바일 최적화 반응형 디자인

## 🚀 주요 기능

### 1. 🤖 AI 개인화 추천 시스템
- **다중 기준 분석**: 취향, 예산, 동반자, 활동 강도, 거리 등 종합 고려
- **실시간 학습**: 사용자 행동 패턴 학습으로 추천 정확도 향상
- **상세한 추천 이유**: 왜 이 장소를 추천하는지 구체적 설명

### 2. 🗺️ 스마트 동선 관리
- **동선 생성/수정**: 직관적인 UI로 여행 계획 수립
- **지도 시각화**: 실시간 지도 위 경로 및 마커 표시
- **순서 최적화**: 효율적인 이동 경로 제안

### 3. 📖 위치 기반 스토리텔링
- **실시간 알림**: GPS 기반 근처 스토리 자동 감지
- **커뮤니티 참여**: 현지인과 여행객의 이야기 공유
- **멀티미디어**: 텍스트, 이미지, 음성 콘텐츠 지원

### 4. 📱 완전 반응형 디자인
- **모바일 최적화**: 터치 친화적 UI/UX
- **실시간 상호작용**: 새로고침 없는 즉시 업데이트
- **접근성**: 다양한 사용자를 고려한 포용적 디자인

## 🛠 기술 스택

### Backend
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: SQLite (개발) / PostgreSQL (운영)
- **AI/ML**: scikit-learn, pandas, numpy
- **Authentication**: JWT (SimpleJWT)
- **Documentation**: drf-spectacular (Swagger)

### Frontend
- **Framework**: Vue 3 + TypeScript
- **Build Tool**: Vite
- **State Management**: Pinia
- **HTTP Client**: Axios
- **Styling**: CSS Variables + 반응형 디자인

### DevOps
- **Version Control**: Git
- **Package Management**: pip (Python), npm (Node.js)
- **Environment**: Cross-platform (Mac/Linux/Windows)

## ⚡ 빠른 시작

### 자동 설치 (권장)

**Mac/Linux:**
```bash
git clone [repository-url]
cd HONAM_LS
chmod +x setup.sh
./setup.sh
```

**Windows:**
```cmd
git clone [repository-url]
cd HONAM_LS
setup.bat
```

### 서버 실행

**백엔드:**
```bash
cd backend
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python manage.py runserver
```

**프론트엔드:**
```bash
cd frontend/echo-traveler
npm run dev
```

## 🔧 수동 설치

### 시스템 요구사항
- Python 3.9+
- Node.js 16+
- Git

### 1. 저장소 클론
```bash
git clone [repository-url]
cd HONAM_LS
```

### 2. 백엔드 설정
```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 환경변수 설정
cp .env.example .env
# .env 파일을 수정하세요

# 데이터베이스 마이그레이션
python manage.py migrate

# 샘플 데이터 생성 (선택사항)
python create_sample_data.py
```

### 3. 프론트엔드 설정
```bash
cd frontend/echo-traveler

# 의존성 설치
npm install

# 환경변수 설정
cp .env.example .env.development
# .env.development 파일을 수정하세요
```

## ⚙️ 환경 변수 설정

### Backend (.env)
```env
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=true
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173
```

### Frontend (.env.development)
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_NAVER_MAP_CLIENT_ID=your-naver-client-id
```

## 📚 API 문서

서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

### 주요 엔드포인트

```
POST /api/users/signup/          # 회원가입
POST /api/users/token/           # 로그인
GET  /api/users/profile/         # 프로필 조회
POST /api/recommendations/smart/ # AI 맞춤 추천
GET  /api/locations/             # 장소 목록
POST /api/itineraries/           # 동선 생성
GET  /api/stories/               # 스토리 목록
```

## 📁 프로젝트 구조

```
HONAM_LS/
├── backend/                 # Django 백엔드
│   ├── core/               # 프로젝트 설정
│   ├── users/              # 사용자 관리
│   ├── locations/          # 장소 관리
│   ├── itineraries/        # 동선 관리
│   ├── stories/            # 스토리 관리
│   ├── recommendations/    # AI 추천 시스템
│   └── requirements.txt    # Python 의존성
├── frontend/               # Vue.js 프론트엔드
│   └── echo-traveler/
│       ├── src/
│       │   ├── components/ # Vue 컴포넌트
│       │   ├── views/      # 페이지 컴포넌트
│       │   ├── stores/     # Pinia 스토어
│       │   └── services/   # API 서비스
│       └── package.json    # Node.js 의존성
├── setup.sh               # Mac/Linux 설정 스크립트
├── setup.bat              # Windows 설정 스크립트
└── README.md              # 프로젝트 문서
```

## 👨‍💻 개발 가이드

### 브랜치 전략
```
main     # 운영 브랜치
develop  # 개발 브랜치
feature/ # 기능 개발 브랜치
hotfix/  # 긴급 수정 브랜치
```

### 커밋 컨벤션
```
feat: 새로운 기능 추가
fix: 버그 수정
docs: 문서 수정
style: 코드 포맷팅
refactor: 코드 리팩토링
test: 테스트 코드
chore: 빌드/설정 변경
```

### 코딩 스타일
- **Python**: PEP 8
- **JavaScript/TypeScript**: ESLint + Prettier
- **Vue**: Vue Style Guide

## 🚀 배포

### 백엔드 배포 (Django)
```bash
# 운영 환경 설정
pip install gunicorn
python manage.py collectstatic
python manage.py migrate

# 서버 실행
gunicorn core.wsgi:application --bind 0.0.0.0:8000
```

### 프론트엔드 배포 (Vue)
```bash
# 빌드
npm run build

# dist 폴더를 웹 서버에 배포
```

### Docker 배포 (선택사항)
```bash
# Docker Compose 사용
docker-compose up -d
```

## 🔍 테스트

### 백엔드 테스트
```bash
cd backend
python manage.py test
```

### 프론트엔드 테스트
```bash
cd frontend/echo-traveler
npm run test
```

## 🤝 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## �� 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 📞 문의

프로젝트에 대한 문의사항이 있으시면 Issues를 통해 연락해주세요.

---

**Echo Traveler** - 당신만의 특별한 호남 여행을 시작하세요! 🌟
