<template>
  <div>
    <!-- 🍔 Hamburger Toggle (Below Topbar) -->
    <div class="hamburger-wrapper" v-if="!visible">
      <MDBBtn size="sm" color="light" class="hamburger-btn" @click="visible = true">
        <i class="fas fa-bars"></i>
      </MDBBtn>
    </div>

    <!-- 🧙 Sidebar Navigation -->
    <transition name="slide-fade">
      <aside
        v-if="visible"
        class="sidebar parchment-glow magic-scroll"
      >
        <nav>
          <ul class="nav-list">
            <li
              v-for="item in navLinks"
              :key="item.path"
              :class="{ active: isActive(item.path) }"
              @click="navigate(item.path)"
            >
              <i :class="['fas', item.icon]"></i>
              <span>{{ item.label }}</span>
            </li>
          </ul>
        </nav>
      </aside>
    </transition>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { MDBBtn } from 'mdb-vue-ui-kit'

const visible = ref(false)
const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

// Auto-hide sidebar on route change
watch(() => route.path, () => {
  visible.value = false
})

const isActive = (path) => route.path.startsWith(path)

const navigate = (path) => {
  router.push(path)
}

const navLinks = computed(() => {
  return auth.role === 'admin'
    ? [
        { label: 'Dashboard', path: '/admin', icon: 'fa-tachometer-alt' },
        { label: 'User Info', path: '/user_info', icon: 'fa-users' },
        { label: 'Parking Lots', path: '/parking_lot', icon: 'fa-warehouse' },
        { label: 'All Reservation', path: '/all_reservations', icon: 'fa-list-alt' },
        { label: 'Analytics', path: '/stat_page/admin', icon: 'fa-chart-line' },
        // { label: 'Settings', path: '/settings', icon: 'fa-cog' }
      ]
    : [
        { label: 'Dashboard', path: '/user', icon: 'fa-home' },
        { label: 'Reserve Spot', path: '/reserve_spot', icon: 'fa-square-parking' },
        { label: 'History', path: '/my_reservations', icon: 'fa-history' },
        { label: 'Analytics', path: '/stat_page/user', icon: 'fa-chart-line' },
        // { label: 'Settings', path: '/settings', icon: 'fa-cog' }
      ]
})
</script>

<style scoped>
@import "@/assets/base/sidebar.css";
</style>
