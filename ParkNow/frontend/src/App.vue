<template>
  <div id="app" class="app-layout d-flex flex-column min-vh-100">
    <Topbar v-if="auth.isAuthenticated" />
    <Searchbar v-if="auth.isAuthenticated" />

    <div class="d-flex flex-grow-1">
      <Sidebar v-if="auth.isAuthenticated" />
      <main class="flex-fill">
        <RouterView />
      </main>
    </div>

    <Footer v-if="auth.isAuthenticated" />
  </div>
</template>



<script setup>
import { RouterView, useRoute} from 'vue-router'
import { onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'

import Topbar from '@/components/layout/TopBar.vue'
import Searchbar from '@/components/layout/SearchBar.vue'
import Sidebar from '@/components/layout/SideBar.vue'
import Footer from '@/components/layout/Footer.vue'

const route = useRoute()
const auth = useAuthStore()


onMounted(() => {
  const token = localStorage.getItem('access_token')
  let user = null
  try {
    user = JSON.parse(localStorage.getItem('user'))
  } catch (e) {
    console.warn('Invalid user JSON in localStorage')
  }
  if (localStorage.getItem('theme') === 'dark') {
    document.body.classList.add('dark-mode')
  }
  
  if (token && user) {
    auth.setAuth(token, user)
  }
})
</script>

<style scoped>
@import "@/assets/base/layout.css";
@import "@/assets/base/magic.css";

</style>