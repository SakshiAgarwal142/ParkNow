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

    <!-- 🔐 Login Panel (35%) -->
    <div class="login-panel d-flex justify-content-center align-items-center">
      <MDBCard
        class="p-5 shadow-5 rounded-9 w-100"
        style="max-width: 450px; background-color: #1c1c1c;"
      >
        <div class="text-center mb-4">
          <i class="fas fa-parking fa-3x text-warning mb-3"></i>
          <h3 class="fw-bold text-white">Smart Parking Login</h3>
          <p class="text-muted">Enter your credentials to continue</p>
        </div>

        <form @submit.prevent="handleLogin">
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
            v-model="password"
            label="🔒 Password"
            type="password"
            class="mb-3"
            size="lg"
            autocomplete="current-password"
            wrapperClass="text-white"
            labelClass="text-warning"
            required
          />
          <MDBBtn block type="submit" class="w-100 mb-3" color="warning">
            <i class="fas fa-right-to-bracket me-2"></i> Login
          </MDBBtn>

          <div v-if="error" class="text-danger text-center mt-2">
            {{ error }}
          </div>
        </form>

        <div class="text-center mt-4">
          <p class="text-muted mb-0">
            <i class="fas fa-user-plus me-1"></i>
            Not yet registered?
            <span class="text-warning fw-bold register-link" @click="goToRegister">
              Register
            </span>
          </p>
        </div>
      </MDBCard>
    </div>
  </div>
</template>




<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const username = ref('')
const password = ref('')
const error = ref('')
const auth = useAuthStore()
const router = useRouter()

const handleLogin = async () => {
  try {
    error.value = ''
    await auth.login(username.value, password.value)
  } catch (err) {
    error.value = err?.response?.data?.msg || 'Invalid credentials'
  }
}

const goToRegister = () => {
  router.push('/signup')
}

const availableSpots = ref(3)

const randomizeSpots = () => {
  availableSpots.value = Math.floor(Math.random() * 5)
}

onMounted(() => {
  const car = document.querySelector('.car-animation')
  if (car) {
    car.style.animation = 'driveIn 4s ease-in-out forwards'
  }
})
</script>

<style scoped>
@import url('https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css');
@import url('https://fonts.googleapis.com/css2?family=Orbitron&display=swap');

@import "@/assets/auth/login.css";

</style>
