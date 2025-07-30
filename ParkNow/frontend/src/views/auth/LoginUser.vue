<template>
  <div class="login-wrapper">
    <div class="overlay">
      <MDBContainer class="d-flex justify-content-center align-items-center" style="min-height: 100vh">
        <MDBCard class="p-5 shadow-5 glass-card rounded-9" style="width: 100%; max-width: 450px;">
          <div class="text-center mb-4">
            <i class="fas fa-parking fa-3x text-primary mb-3"></i>
            <h3 class="fw-bold">Smart Parking Login</h3>
            <p class="text-muted">Enter your credentials to continue</p>
          </div>
          <form @submit.prevent="handleLogin">
            <!-- ✅ Username Input -->
            <MDBInput
              v-model="username"
              label="👤 Username"
              type="text"
              class="mb-3"
              size="lg"
              autocomplete="username"
              required
            />
            <!-- ✅ Password Input -->
            <MDBInput
              v-model="password"
              label="🔒 Password"
              type="password"
              class="mb-3"
              size="lg"
              autocomplete="current-password"
              required
            />
            <!-- ✅ Login Button -->
            <MDBBtn block type="submit" class="w-100 btn-glow mb-2" color="primary">
              🚗 Login
            </MDBBtn>
            <!-- ✅ Error Display -->
            <div v-if="error" class="text-danger text-center mt-2">{{ error }}</div>
          </form>

          <!-- 🌟 Register Link -->
          <div class="text-center mt-3">
            <p class="text-muted mb-0">
              Not yet registered?
              <span class="text-primary fw-bold register-link" @click="goToRegister">Register</span>
            </p>
          </div>
        </MDBCard>
      </MDBContainer>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const username = ref('')
const password = ref('')
const error = ref('')
const auth = useAuthStore()
const router = useRouter()

// ✅ Login Handler
const handleLogin = async () => {
  try {
    error.value = ''
    await auth.login(username.value, password.value)
  } catch (err) {
    error.value = err?.response?.data?.msg || 'Invalid credentials'
  }
}

// 🌟 Navigate to Register Page
const goToRegister = () => {
  router.push('/signup')
}
</script>

<style scoped>
@import "@/assets/auth/pN_style.css";

.register-link {
  cursor: pointer;
  text-decoration: underline;
}
.register-link:hover {
  color: #0d6efd; /* Bootstrap primary */
}
</style>
