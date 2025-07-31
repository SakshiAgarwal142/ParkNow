<template>
  <div class="dashboard-container text-light">

    <!-- 🌟 Welcome Hero -->
    <div class="dashboard-welcome-container">
      <div class="glow-pulse-circle"></div>
      <div class="glass-card text-center welcome-card">
        
        <div class="user-icon mb-3">
          <i class="fas fa-user-astronaut fa-3x glowing-icon"></i>
        </div>

        <h1 class="welcome-text">
          Hey {{ username }}, great to see you again! 👋
        </h1>

        <p class="dashboard-desc">
          Your personal parking cockpit is ready.<br>
          Reserve smartly, skip the chaos, and glide into your spot like a VIP. 🅿️✨
        </p>

        <div class="badge bg-warning text-dark mt-3 shadow">
          🛡️ Role: <strong>{{ auth.user?.role || 'User' }}</strong>
        </div>
        <div class="badge bg-dark text-gold mt-2 shadow-sm">
          🚀 ParkNow - Where Spaces Meet Intelligence
        </div>
      </div>
    </div>

    <!-- 🚘 Vehicle Parade -->
    <div class="animated-vehicles">
      <i class="fas fa-car-side car-1"></i>
      <i class="fas fa-truck-pickup car-2"></i>
      <i class="fas fa-motorcycle car-3"></i>
    </div>

    <!-- 💡 Dashboard Cards -->
    <div class="feature-grid">
      <div class="feature-card glow-hover"><i class="fas fa-bolt text-warning fa-2x"></i><p>Quick Book</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-map-marker-alt text-info fa-2x"></i><p>Nearby Slots</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-star text-success fa-2x"></i><p>Saved Zones</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-wallet text-light fa-2x"></i><p>Recharge Wallet</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-calendar-check text-success fa-2x"></i><p>My Bookings</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-history text-danger fa-2x"></i><p>Parking History</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-lightbulb text-primary fa-2x"></i><p>AI Suggestions</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-shield-alt text-secondary fa-2x"></i><p>Safe Zones</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-comments text-warning fa-2x"></i><p>Support Chat</p></div>
      <div class="feature-card glow-hover"><i class="fas fa-trophy text-gold fa-2x"></i><p>Top Rewards</p></div>
    </div>

  </div>
</template>


<script setup>
import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth.js'

const auth = useAuthStore()
const username = computed(() => auth.user?.username || 'User')
</script>

<style scoped>
@import "@/assets/user/dashboard.css";
</style>
