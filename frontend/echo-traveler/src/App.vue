<template>
  <div id="app">
    <!-- 모바일 친화적 네비게이션 -->
    <nav class="navbar">
      <div class="navbar-content">
        <router-link to="/" class="navbar-brand">
          🌟 Echo Traveler
        </router-link>
        
        <div class="navbar-nav">
          <router-link to="/" class="nav-link">🏠 홈</router-link>
          <router-link to="/locations" class="nav-link">📍 장소</router-link>
          <router-link to="/stories" class="nav-link">�� 스토리</router-link>
          <router-link to="/itineraries" class="nav-link">🗺️ 동선</router-link>
          
          <div v-if="auth.isAuthenticated" class="navbar-nav">
            <router-link to="/profile" class="nav-link">👤 프로필</router-link>
            <button @click="logout" class="btn btn-sm btn-secondary">로그아웃</button>
          </div>
          <router-link v-else to="/login" class="btn btn-sm btn-primary">로그인</router-link>
        </div>
      </div>
    </nav>

    <!-- 메인 콘텐츠 -->
    <main class="main-content">
      <router-view />
    </main>

    <!-- 푸터 -->
    <footer class="footer">
      <div class="container text-center">
        <p class="text-muted">© 2024 Echo Traveler. 호남 지역 AI 기반 여행 가이드</p>
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from './stores/auth'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const router = useRouter()

function logout() {
  auth.clear()
  router.push({ name: 'home' })
}
</script>

<style scoped>
#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
  padding-bottom: 2rem;
}

.footer {
  background: var(--bg-card);
  border-top: 1px solid var(--border-light);
  padding: var(--spacing-lg) 0;
  margin-top: auto;
}

/* 모바일 네비게이션 반응형 */
@media (max-width: 768px) {
  .navbar-nav {
    flex-wrap: wrap;
    justify-content: center;
  }
  
  .nav-link {
    font-size: 0.75rem;
    padding: var(--spacing-xs) var(--spacing-sm);
  }
  
  .navbar-brand {
    font-size: 1rem;
  }
}

@media (max-width: 480px) {
  .navbar-content {
    flex-direction: column;
    gap: var(--spacing-sm);
  }
  
  .navbar-nav {
    width: 100%;
    justify-content: space-around;
  }
}
</style>
