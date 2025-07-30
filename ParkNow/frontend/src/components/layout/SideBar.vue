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
        { label: 'Settings', path: '/settings', icon: 'fa-cog' }
      ]
    : [
        { label: 'Dashboard', path: '/user', icon: 'fa-home' },
        { label: 'Reserve Spot', path: '/reserve_spot', icon: 'fa-square-parking' },
        { label: 'History', path: '/my_reservations', icon: 'fa-history' },
        { label: 'Analytics', path: '/stat_page/user', icon: 'fa-chart-line' },
        { label: 'Settings', path: '/settings', icon: 'fa-cog' }
      ]
})
</script>

<style scoped>
@import "@/assets/base/layout.css";
@import "@/assets/base/sidebar.css";
@import "@/assets/base/magic.css";
/* 🌟 Sidebar Styling */
.sidebar {
  position: fixed;
  top: 64px; /* below topbar */
  left: 0;
  width: 240px;
  height: calc(100vh - 64px);
  background: #1b1b1b;
  padding: 16px 0;
  overflow-y: auto;
  z-index: 998;
  box-shadow: 4px 0 12px rgba(0, 0, 0, 0.3);
  transition: all 0.3s ease-in-out;
  position: fixed;
  top: 56px; /* match topbar height */
  height: calc(100vh - 56px);

}

/* 📋 Nav List */
.nav-list {
  list-style: none;
  padding: 0;
  margin: 0;
}
.nav-list li {
  padding: 12px 20px;
  font-size: 0.95rem;
  color: #eee;
  display: flex;
  align-items: center;
  cursor: pointer;
  transition: all 0.3s ease;
  border-left: 4px solid transparent;
  animation: float-glow 0.6s ease-in-out;
}
.nav-list li:hover {
  background-color: #2a2a2a;
  color: gold;
  animation: float-glow 0.6s ease-in-out;
}
.nav-list li.active {
  background-color: #343434;
  border-left: 4px solid gold;
  color: gold;
}
.nav-list i {
  margin-right: 12px;
  min-width: 20px;
}

/* 🍔 Hamburger Button */
.hamburger-wrapper {
  position: fixed;
  top: 72px; /* pushes it below topbar */
  left: 16px;
  z-index: 999;
}
.hamburger-btn {
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

/* 🎬 Slide Animation */
.slide-fade-enter-active,
.slide-fade-leave-active {
  transition: all 0.3s ease;
}
.slide-fade-enter-from {
  transform: translateX(-100%);
  opacity: 0;
}
.slide-fade-leave-to {
  transform: translateX(-100%);
  opacity: 0;
}

/* ✨ Scroll Magic */
.magic-scroll::-webkit-scrollbar {
  width: 6px;
}
.magic-scroll::-webkit-scrollbar-thumb {
  background-color: gold;
  border-radius: 4px;
}
.magic-scroll {
  scrollbar-width: thin;
  scrollbar-color: gold transparent;
}

/* 📜 Parchment Glow */
.parchment-glow {
  background-image: url('@/assets/parchment.jpg');
  background-size: cover;
  background-repeat: no-repeat;
  box-shadow: inset 0 0 8px rgba(255, 215, 0, 0.6);
}

/* 🔮 Magical Floating Glow */
@keyframes float-glow {
  0% {
    transform: translateY(0);
    box-shadow: none;
  }
  50% {
    transform: translateY(-2px);
    box-shadow: 0 0 8px gold;
  }
  100% {
    transform: translateY(0);
    box-shadow: none;
  }
}
</style>
