<template>
  <div>
    <!-- Header with Logout Button -->
    <header class="d-flex justify-content-between align-items-center p-3 bg-light border-bottom">
      <h2 class="m-0">🚗 ParkNow</h2>
      <div class="d-flex align-items-center gap-3">
        <span class="text-muted">
          👤 {{ auth.user?.full_name || auth.user?.username }} | 🎭 {{ auth.user?.role }}
        </span>
        <MDBBtn color="danger" size="sm" @click="handleLogout">
          🔓 Logout
        </MDBBtn>
      </div>
    </header>

    <!-- Welcome Message -->
    <main class="text-center mt-5">
      <h1>Welcome to ParkNow</h1>
      <p class="lead">Manage your parking with ease.</p>
    </main>
  </div>
</template>
<script setup>
import { useAuthStore } from '@/stores/auth'
import { MDBBtn } from 'mdb-vue-ui-kit'

const auth = useAuthStore()

function handleLogout() {
  auth.logout()
}
</script>
<style scoped>
@import "@/assets/main.css";
</style>
