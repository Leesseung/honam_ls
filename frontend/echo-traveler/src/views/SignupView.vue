<template>
  <div class="auth-page">
    <div class="container-sm">
      <div class="auth-card card fade-in">
        <div class="card-header text-center">
          <div class="auth-icon mb-3">✨</div>
          <h2 class="mb-1">회원가입</h2>
          <p class="text-secondary">새로운 여행 경험을 시작해보세요</p>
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
              <label class="form-label">이메일 (선택사항)</label>
              <input 
                v-model="email" 
                type="email"
                class="form-control" 
                placeholder="이메일을 입력하세요"
                autocomplete="email"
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
                autocomplete="new-password"
              />
            </div>
            
            <div class="form-group">
              <label class="form-label">비밀번호 확인</label>
              <input 
                v-model="confirmPassword" 
                type="password"
                class="form-control" 
                placeholder="비밀번호를 다시 입력하세요"
                required 
                autocomplete="new-password"
              />
              <div v-if="confirmPassword && password !== confirmPassword" class="form-error">
                비밀번호가 일치하지 않습니다.
              </div>
            </div>
            
            <button 
              type="submit" 
              :disabled="loading || (confirmPassword && password !== confirmPassword)"
              class="btn btn-primary btn-lg w-full"
            >
              <span v-if="loading" class="spinner"></span>
              {{ loading ? '가입 중...' : '🎉 회원가입' }}
            </button>
          </form>
          
          <div class="auth-divider">
            <span>또는</span>
          </div>
          
          <div class="auth-links text-center">
            <p class="text-secondary">
              이미 계정이 있으신가요?
              <router-link to="/login" class="auth-link">
                🔐 로그인하기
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
import { useRouter } from 'vue-router'

const username = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const loading = ref(false)
const router = useRouter()

async function onSubmit() {
  if (!username.value || !password.value) return
  
  if (password.value !== confirmPassword.value) {
    alert('비밀번호가 일치하지 않습니다.')
    return
  }
  
  loading.value = true
  try {
    await api.post('/api/users/signup/', { 
      username: username.value, 
      email: email.value, 
      password: password.value 
    })
    
    alert('🎉 회원가입이 완료되었습니다! 로그인해주세요.')
    router.push({ name: 'login' })
  } catch (error: any) {
    console.error('회원가입 실패:', error)
    
    // 사용자 친화적 에러 메시지
    let errorMessage = '회원가입에 실패했습니다.'
    if (error.response?.data?.username) {
      errorMessage = '이미 사용 중인 아이디입니다.'
    } else if (error.response?.data?.password) {
      errorMessage = '비밀번호가 너무 간단합니다. 더 복잡한 비밀번호를 사용해주세요.'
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
  background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
}

.auth-card {
  max-width: 450px;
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

.form-error {
  color: var(--danger-color);
  font-size: 0.875rem;
  margin-top: var(--spacing-xs);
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
