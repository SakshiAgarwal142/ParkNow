<template>
  <div class="landing-wrapper">
<!-- HEADER -->
<MDBNavbar dark class="px-4 py-3 bg-black border-bottom border-secondary shadow-sm">
  <MDBNavbarBrand @click="goTo('/')" class="text-warning fw-bold fs-4 cursor-pointer">
    <MDBIcon icon="car-side" class="me-2" /> ParkNow Pro
  </MDBNavbarBrand>
  <div class="ms-auto d-flex align-items-center gap-2">
    <MDBBtn size="sm" color="dark" outline @click="goTo('/admin')">
      <MDBIcon icon="user-shield" class="me-1" /> Admin
    </MDBBtn>
    <MDBBtn size="sm" color="dark" outline @click="goTo('/login')">
      <MDBIcon icon="sign-in-alt" class="me-1" /> Login
    </MDBBtn>
    <MDBBtn size="sm" color="warning" @click="goTo('/register')">
      <MDBIcon icon="user-plus" class="me-1" /> Register
    </MDBBtn>
  </div>
</MDBNavbar>


    <!-- HERO SECTION -->
    <section class="hero d-flex flex-column justify-content-center align-items-center text-white">
      <h1 class="display-3 fw-bold text-center mb-3">
        Smart Parking Management <br /><span class="text-warning">Made Simple</span>
      </h1>
      <p class="lead text-center mb-4 px-3 px-md-5">
        Book, manage, and track your 4-wheeler parking space in real-time — wherever you are.
      </p>
      <div class="d-flex gap-3 flex-wrap justify-content-center">
        <MDBBtn color="warning" size="lg" @click="goTo('/register')">Get Started</MDBBtn>
        <MDBBtn outline="light" size="lg" @click="goTo('/book')">Instant Booking</MDBBtn>
      </div>

      <!-- Stats Row -->
      <div class="stats-row mt-5 d-flex gap-5 flex-wrap justify-content-center">
        <div class="stat-box">
          <h4 class="text-warning fw-bold">50K+</h4>
          <small>Parking Spots</small>
        </div>
        <div class="stat-box">
          <h4 class="text-warning fw-bold">99.9%</h4>
          <small>Uptime</small>
        </div>
        <div class="stat-box">
          <h4 class="text-warning fw-bold">24/7</h4>
          <small>Support</small>
        </div>
      </div>
    </section>

    <!-- FEATURES SECTION -->
    <section class="features bg-dark text-white py-5">
      <h2 class="text-center text-warning mb-4">Why Choose ParkNow Pro?</h2>
      <MDBContainer class="d-grid gap-4 feature-grid">
        <MDBCard v-for="f in features" :key="f.title" class="bg-black text-white p-3 rounded-4">
          <MDBCardBody>
            <h5 class="text-warning mb-2">
              <MDBIcon :icon="f.icon" class="me-2" /> {{ f.title }}
            </h5>
            <p class="small text-light">{{ f.desc }}</p>
          </MDBCardBody>
        </MDBCard>
      </MDBContainer>
    </section>

    <!-- CTA SECTION -->
    <section class="cta text-white text-center py-5" style="background: linear-gradient(to right, #1a1a1a, #2c2c2c);">
      <h3 class="fw-bold">Ready to Transform Your Parking Experience?</h3>
      <p class="mb-4">Join thousands of users managing parking with ParkNow Pro.</p>
      <MDBBtn color="light" class="me-3" @click="goTo('/trial')">Start Free Trial</MDBBtn>
      <MDBBtn color="warning" outline @click="goTo('/admin')">Admin Portal</MDBBtn>
    </section>

    <!-- HOW IT WORKS -->
    <section class="how-it-works py-5 bg-black text-white">
      <h4 class="text-center text-warning mb-4">How It Works</h4>
      <MDBContainer class="d-flex flex-wrap justify-content-center gap-4">
        <div v-for="(step, idx) in steps" :key="idx" class="step-box p-3 text-center">
          <h5 class="text-warning">{{ idx + 1 }}. {{ step.title }}</h5>
          <p class="small text-light">{{ step.desc }}</p>
        </div>
      </MDBContainer>
    </section>

    <!-- TESTIMONIALS -->
    <section class="testimonials bg-dark text-white py-5">
      <h4 class="text-center text-warning mb-4">User Reviews</h4>
      <MDBContainer class="d-flex flex-wrap justify-content-center gap-4">
        <MDBCard v-for="(review, idx) in testimonials" :key="idx" class="bg-black text-white p-3 w-100" style="max-width: 320px">
          <MDBCardBody>
            <p class="fst-italic">"{{ review.comment }}"</p>
            <h6 class="text-warning mt-2">- {{ review.user }}</h6>
          </MDBCardBody>
        </MDBCard>
      </MDBContainer>
    </section>

<!-- FOOTER -->
<MDBFooter class="bg-black text-light border-top border-secondary pt-5 pb-3">
  <MDBContainer>
    <div class="d-flex flex-column flex-md-row justify-content-between gap-4">
      <!-- Branding -->
      <div>
        <h5 class="text-warning">ParkNow Pro</h5>
        <p class="small mb-1">Smart & secure vehicle parking platform.</p>
        <p class="text-muted small mb-0">© 2025 All rights reserved.</p>
      </div>

      <!-- Support -->
      <div>
        <h6 class="text-warning">Support</h6>
        <ul class="list-unstyled small">
          <li><a href="/help" class="text-light text-decoration-none">Help Center</a></li>
          <li><a href="/terms" class="text-light text-decoration-none">Terms & Conditions</a></li>
          <li><a href="/privacy" class="text-light text-decoration-none">Privacy Policy</a></li>
        </ul>
      </div>

      <!-- Contact -->
      <div>
        <h6 class="text-warning">Contact</h6>
        <p class="small mb-1">📍 123 Tech District</p>
        <p class="small mb-1">📧 support@parknow.com</p>
        <p class="small mb-0">📞 +91 12345 67890</p>
      </div>
    </div>
  </MDBContainer>
</MDBFooter>

  </div>
</template>

<script setup>
import {
  MDBContainer,
  MDBNavbar,
  MDBNavbarBrand,
  MDBNavbarNav,
  MDBBtn,
  MDBCard,
  MDBCardBody,
  MDBFooter,
  MDBIcon
} from 'mdb-vue-ui-kit';
import { useRouter } from 'vue-router';

const router = useRouter();
const goTo = (path) => router.push(path);

const features = [
  { title: 'Mobile Optimized', icon: 'mobile-alt', desc: 'Responsive design for mobile-first experience.' },
  { title: 'Instant Booking', icon: 'bolt', desc: 'Book in real-time, no waiting.' },
  { title: 'Smart Analytics', icon: 'chart-line', desc: 'Track parking trends and performance.' },
  { title: 'Secure & Reliable', icon: 'shield-alt', desc: 'End-to-end encryption and fast uptime.' },
  { title: 'Multi-User Support', icon: 'users', desc: 'Manage drivers and admins with access control.' },
  { title: '24/7 Availability', icon: 'clock', desc: 'Book or manage your spot anytime, anywhere.' },
];

const steps = [
  { title: 'Register/Login', desc: 'Create an account to get started.' },
  { title: 'Choose Location', desc: 'Select your preferred area.' },
  { title: 'Book Spot', desc: 'Get instant confirmation on booking.' },
  { title: 'Park & Pay', desc: 'Drive in and pay via secure portal.' }
];

const testimonials = [
  { user: 'Aditi S.', comment: 'Super seamless booking. Saved me tons of time!' },
  { user: 'Rohan M.', comment: 'Reliable and intuitive. The future of parking!' },
  { user: 'Sana K.', comment: 'Used it daily for work parking. Highly recommend!' },
];
</script>

<style>
@import "@/assets/auth/home.css";
html, body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
  overflow-x: hidden;
  background-color: #000;
}

.landing-wrapper {
  min-height: 100vh;
  background-color: #000;
  color: #fff;
}

.hero {
  width: 100%;
  padding: 5rem 1rem;
  background: url('/background-grid.svg') center/cover no-repeat;
  background-color: black;
  box-sizing: border-box;
}

.stat-box {
  text-align: center;
}

.feature-grid {
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
}

.step-box {
  background-color: #1a1a1a;
  border-radius: 16px;
  width: 200px;
}
</style>
