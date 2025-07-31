<template>
  <div class="container-fluid login-wrapper d-flex justify-content-center align-items-stretch p-0" style="min-height: 100vh; background-color: #000;">
    
    <!-- 🚘 Yellow Visual Panel (65%) -->
    <div class="yellow-panel d-none d-md-flex position-relative">
      <!-- 🔰 Background Accent Icon -->
      <i class="fas fa-square-parking fa-8x text-dark position-absolute top-0 start-0 m-4 opacity-25"></i>

      <!-- 💡 Floating Icons Cluster -->
      <div class="icon-stack z-2 position-absolute top-0 end-0 p-4 d-flex flex-column gap-3">
        <i class="fas fa-road fa-lg text-warning float-icon delay-1"></i>
        <i class="fas fa-gas-pump fa-lg text-warning float-icon delay-2"></i>
        <i class="fas fa-traffic-light fa-lg text-warning float-icon delay-3"></i>
      </div>

      <!-- 🏁 Neon Banner -->
      <div class="neon-banner text-center text-dark fw-bold fs-4 mb-3 banner-gap">
        🚦 Welcome to Smart Parking Portal 🚦
      </div>

      <!-- 🅿️ Parking Section -->
      <div class="parking-lot">
        <div class="neon-banner">🚦 Smart Parking System 🚦</div>
        <div class="available-text">
          Available Spots:
          <span class="text-danger fw-bold fs-5">{{ availableSpots }}</span>
        </div>

        <div class="parking-grid">
          <div class="parking-spot"><i class="fas fa-car-side parked-car text-white"></i></div>
          <div class="parking-spot"><i class="fas fa-car parked-car text-warning"></i></div>
          <div class="parking-spot"></div>
          <div class="parking-spot"><i class="fas fa-car-side parked-car text-danger"></i></div>
          <div class="parking-spot"><i class="fas fa-car parked-car text-info"></i></div>
          <div class="parking-spot"></div>
          <div class="parking-spot"></div>
          <div class="parking-spot"><i class="fas fa-car parked-car text-light"></i></div>
        </div>

        <div class="parking-grid">
          <div class="parking-spot"><i class="fas fa-car text-light parked-car"></i></div>
          <div class="parking-spot"><i class="fas fa-car-side text-warning parked-car"></i></div>
          <div class="parking-spot"></div>
          <div class="parking-spot"><i class="fas fa-car text-danger parked-car"></i></div>
          <div class="parking-spot"><i class="fas fa-car-side text-info parked-car"></i></div>
          <div class="parking-spot"></div>
          <div class="parking-spot"></div>
        </div>
      </div>

      <!-- 🚗 Animated Cars -->
      <div class="car-animation car-one z-1">
        <i class="fas fa-car text-warning vehicle-hover"></i>
      </div>
      <div class="car-animation car-two z-1">
        <i class="fas fa-car-side text-info vehicle-hover"></i>
      </div>
      <div class="car-animation car-three z-1">
        <i class="fas fa-car text-danger vehicle-hover"></i>
      </div>

      <!-- 🧱 Entrance Gate -->
      <div class="parking-gate position-absolute bottom-0 start-0 z-1 mb-4 ms-4">
        <i class="fas fa-warehouse text-dark" style="font-size: 60px;"></i>
      </div>

      <!-- 💡 Light Beam Accent -->
      <div class="light-beam z-0"></div>
    </div>

    <!-- 🔐 Signup Panel (35%) -->
    <div class="login-panel d-flex justify-content-center align-items-center">
      <MDBCard
        class="p-5 shadow-5 rounded-9 w-100"
        style="max-width: 450px; background-color: #1c1c1c;"
      >
        <div class="text-center mb-4">
          <i class="fas fa-parking fa-3x text-warning mb-3"></i>
          <h3 class="fw-bold text-white">Sign Up for Smart Parking</h3>
          <p class="text-muted">Fill your details to get started</p>
        </div>

                  <form @submit.prevent="handleRegister">
            <MDBInput
              v-model="fullName"
              label="📝 Full Name"
              type="text"
              class="mb-3"
              size="lg"
              autocomplete="name"
              wrapperClass="text-white"
              labelClass="text-warning"
              required
            />
            <MDBInput
              v-model="username"
              label="👤 Username"
              type="text"
              class="mb-3"
              size="lg"
              autocomplete="username"
              wrapperClass="text-white"
              labelClass="text-warning"
              required
            />

            <MDBInput
              v-model="email"
              label="📧 Email"
              type="email"
              class="mb-3"
              size="lg"
              autocomplete="email"
              wrapperClass="text-white"
              labelClass="text-warning"
              required
            />

            <MDBInput
              v-model="password"
              label="🔒 Password"
              type="password"
              class="mb-3"
              size="lg"
              autocomplete="new-password"
              wrapperClass="text-white"
              labelClass="text-warning"
              required
            />
          <MDBBtn block type="submit" class="w-100 mb-3" color="warning">
            <i class="fas fa-right-to-bracket me-2"></i> Register
          </MDBBtn>

          <div v-if="error" class="text-danger text-center mt-2">
            {{ error }}
          </div>
        </form>

        <div class="text-center mt-4">
          <p class="text-muted mb-0">
            <i class="fas fa-user-plus me-1"></i>
            Already have an account?
            <span class="text-warning fw-bold register-link" @click="goToLogin">
              Login
            </span>
          </p>
        </div>
      </MDBCard>
    </div>
  </div>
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
@import "@/assets/auth/login.css";
</style>
