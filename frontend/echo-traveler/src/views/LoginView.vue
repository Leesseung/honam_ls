<template>
  <div class="auth-page">
    <div class="container-sm">
      <div class="auth-card card fade-in">
        <div class="card-header text-center">
          <div class="auth-icon mb-3">🔐</div>
          <h2 class="mb-1">로그인</h2>
          <p class="text-secondary">Echo Traveler에 오신 것을 환영합니다</p>
        </div>
        
        <div class="card-body">
          <form @submit.prevent="onSubmit" class="auth-form">
            <div class="form-group">
              <label class="form-label">아이디</label>
              <input 
                v-model="username" 
                type="text"
                class="form-control" 
                placeholder="아이디를 입력하세요"
                required 
                autocomplete="username"
              />
            </div>
            
            <div class="form-group">
              <label class="form-label">비밀번호</label>
              <input 
                v-model="password" 
                type="password"
                class="form-control" 
                placeholder="비밀번호를 입력하세요"
                required 
                autocomplete="current-password"
              />
            </div>
            
            <button 
              type="submit" 
              :disabled="loading"
              class="btn btn-primary btn-lg w-full"
            >
              <span v-if="loading" class="spinner"></span>
              {{ loading ? '로그인 중...' : '🚀 로그인' }}
            </button>
          </form>
          
          <div class="auth-divider">
            <span>또는</span>
          </div>
          
          <div class="auth-links text-center">
            <p class="text-secondary">
              아직 계정이 없으신가요?
              <router-link to="/signup" class="auth-link">
                ✨ 회원가입하기
              </router-link>
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const username = ref('')
const password = ref('')
const loading = ref(false)
const auth = useAuthStore()
const router = useRouter()

async function onSubmit() {
  if (!username.value || !password.value) return
  
  loading.value = true
  try {
    const { data } = await api.post('/api/users/token/', { 
      username: username.value, 
      password: password.value 
    })
    
    auth.setTokens(data.access, data.refresh)
    router.push({ name: 'home' })
  } catch (error: any) {
    console.error('로그인 실패:', error)
    
    // 사용자 친화적 에러 메시지
    let errorMessage = '로그인에 실패했습니다.'
    if (error.response?.status === 401) {
      errorMessage = '아이디 또는 비밀번호가 올바르지 않습니다.'
    } else if (error.response?.status >= 500) {
      errorMessage = '서버 오류가 발생했습니다. 잠시 후 다시 시도해주세요.'
    }
    
    alert(errorMessage)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  min-height: calc(100vh - 200px);
  display: flex;
  align-items: center;
  padding: var(--spacing-xl) 0;
  background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
}

.auth-card {
  max-width: 400px;
  margin: 0 auto;
  box-shadow: var(--shadow-xl);
}

.auth-icon {
  font-size: 3rem;
  opacity: 0.8;
}

.auth-form {
  margin-bottom: var(--spacing-lg);
}

.auth-divider {
  position: relative;
  text-align: center;
  margin: var(--spacing-lg) 0;
  color: var(--text-muted);
  font-size: 0.875rem;
}

.auth-divider::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 0;
  right: 0;
  height: 1px;
  background: var(--border-color);
  z-index: 1;
}

.auth-divider span {
  background: var(--bg-card);
  padding: 0 var(--spacing-md);
  position: relative;
  z-index: 2;
}

.auth-link {
  color: var(--primary-color);
  font-weight: 500;
  text-decoration: none;
}

.auth-link:hover {
  text-decoration: underline;
}

/* 모바일 최적화 */
@media (max-width: 480px) {
  .auth-page {
    padding: var(--spacing-md) 0;
  }
  
  .auth-card {
    margin: var(--spacing-sm);
  }
  
  .card-header, .card-body {
    padding: var(--spacing-md);
  }
}
</style>
