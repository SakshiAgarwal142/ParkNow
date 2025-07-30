<template>
  <MDBContainer>
    <MDBCard class="p-4 mt-5 shadow-4" style="max-width: 500px; margin: auto;">
      <h2 class="text-center mb-4">Sign Up</h2>
      <form @submit.prevent="handleRegister">
        <!-- ✅ Full Name Input -->
        <MDBInput v-model="fullName" label="Full Name" class="mb-3" required />

        <!-- ✅ Username Input -->
        <MDBInput v-model="username" label="Username" class="mb-3" required />

        <!-- ✅ Email Input -->
        <MDBInput v-model="email" label="Email" type="email" class="mb-3" required />

        <!-- ✅ Password Input -->
        <MDBInput v-model="password" label="Password" type="password" class="mb-3" required />

        <!-- ✅ Submit Button -->
        <MDBBtn type="submit" :disabled="loading" class="w-100">
          <span v-if="loading">
            <i class="fas fa-spinner fa-spin me-2"></i> Registering...
          </span>
          <span v-else>
            ✍️ Signup
          </span>
        </MDBBtn>

        <!-- ✅ Error Display -->
        <div v-if="error" class="text-danger text-center mt-3">{{ error }}</div>
      </form>

      <!-- 🌟 Login Link -->
      <div class="text-center mt-3">
        <p class="text-muted mb-0">
          Already have an account?
          <span class="text-primary fw-bold login-link" @click="goToLogin">Login</span>
        </p>
      </div>
    </MDBCard>
  </MDBContainer>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const router = useRouter()

const fullName = ref('')
const username = ref('')
const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

// ✅ Register Handler
const handleRegister = async () => {
  try {
    error.value = ''
    loading.value = true
    await auth.register({
      fullName: fullName.value,
      username: username.value,
      email: email.value,
      password: password.value
    })
  } catch (err) {
    error.value = err?.response?.data?.msg || 'Registration failed'
  } finally {
    loading.value = false
  }
}

// 🌟 Navigate to Login Page
const goToLogin = () => {
  router.push('/login')
}
</script>

<style scoped>
@import "@/assets/auth/pN_style.css";

.login-link {
  cursor: pointer;
  text-decoration: underline;
}
.login-link:hover {
  color: #0d6efd; /* Bootstrap primary */
}
</style>
