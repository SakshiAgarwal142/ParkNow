<template>
  <MDBContainer fluid class="home-container text-white d-flex flex-column justify-content-center align-items-center">
    <div class="tagline mb-3">
      <MDBBadge color="warning" pill>🚗 New Platform Launch</MDBBadge>
    </div>

    <h1 class="display-3 fw-bold text-center mb-4">
      Park Smart with <span class="text-warning">ParkNow</span>
    </h1>

    <p class="lead text-center w-75 mb-5">
      Discover and reserve the perfect 4-wheeler parking space in seconds. Seamlessly manage, monitor, and move — whether you're an admin or a driver.
    </p>

    <div class="d-flex gap-3">
      <MDBBtn color="warning" size="lg" @click="$router.push('/register')">Get Started</MDBBtn>
      <MDBBtn outline="light" size="lg" @click="$router.push('/login')">Login</MDBBtn>
    </div>
   
    <!-- Visual Feature Grid -->
    <div class="feature-grid mt-5">
      <div v-for="feature in features" :key="feature.title" class="feature-tile">
        <div class="icon-box mb-2">
          <i :class="feature.icon" class="text-warning fs-3"></i>
        </div>
        <h5 class="text-white mb-1">{{ feature.title }}</h5>
        <p class="small text-secondary">{{ feature.desc }}</p>
      </div>
    </div>
  </MDBContainer>
</template>

<script setup>
import {
  MDBContainer,
  MDBBadge,
  MDBBtn
} from 'mdb-vue-ui-kit';

const features = [
  {
    title: 'Track Availability',
    desc: 'Live updates on all parking spots',
    icon: 'fas fa-parking'
  },
  {
    title: 'Auto Spot Allocation',
    desc: 'No hassle – first available spot is yours!',
    icon: 'fas fa-car'
  },
  {
    title: 'Smart Admin Dashboard',
    desc: 'Real-time control & insights',
    icon: 'fas fa-tools'
  },
  {
    title: 'User History',
    desc: 'Know your parking patterns',
    icon: 'fas fa-history'
  },
  {
    title: 'Secure Login',
    desc: 'JWT-based role authentication',
    icon: 'fas fa-lock'
  },
];
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  background: linear-gradient(to right, #0a0a0a, #1a1a1a);
  padding: 3rem 1rem;
  position: relative;
  text-align: center;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 2rem;
  width: 100%;
  max-width: 1100px;
}

.feature-tile {
  background-color: #121212;
  border-radius: 15px;
  padding: 1.5rem;
  box-shadow: 0 0 10px rgba(255, 255, 0, 0.1);
  transition: transform 0.3s ease;
}

.feature-tile:hover {
  transform: scale(1.05);
  box-shadow: 0 0 20px rgba(255, 255, 0, 0.4);
}

.icon-box {
  width: 60px;
  height: 60px;
  margin: 0 auto;
  border-radius: 50%;
  background-color: rgba(255, 255, 0, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
