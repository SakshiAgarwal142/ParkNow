import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import HomeView from '../views/auth/HomeView.vue'
import LoginUser from '@/views/auth/LoginUser.vue'
import RegisterUser from '@/views/auth/RegisterUser.vue'

// Admin Views
import AdminDashboard from '@/views/admin/AdminDashboard.vue'
import UserInfo from '@/views/admin/UserInfo.vue'
import ParkingLot from '@/views/admin/ParkingLot.vue'
import AllReservation from '@/views/admin/AllReservation.vue' 

// User Views
import UserDashboard from '@/views/user/UserDashboard.vue'
import History from '@/views/user/History.vue'
import Reserve from '@/views/user/Reserve.vue'
import StatPage_admin from '@/views/admin/StatPage_admin.vue'
import StatPage_user from '@/views/user/StatPage_user.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/login', name: 'login', component: LoginUser },
  { path: '/signup', name: 'register', component: RegisterUser },
  { path: '/admin', name: 'admin', component: AdminDashboard, meta: { requiresAuth: true, requiresAdmin: true }, },
  { path: '/user_info', name: 'user info', component: UserInfo, meta: { requiresAuth: true, requiresAdmin: true }, },
  { path: '/user', name: 'user', component: UserDashboard,  meta: { requiresAuth: true, requiresUser: true }, },
  { path: '/parking_lot', name: 'parking Lot', component: ParkingLot, meta: { requiresAuth: true, role: 'admin' } },
  { path: '/reserve_spot',  name: 'reserve',  component: Reserve,  meta: { requiresAuth: true, requiresUser: true } },
  { path: '/all_reservations', name: 'allreservations', component: AllReservation, meta: { requiresAuth: true, requiresAdmin: true } },
  { path: '/my_reservations', name: 'history', component: History, meta: { requiresAuth: true, requiresUser: true } },
  { path: '/stat_page/admin', name: 'AdminStats', component: StatPage_admin, meta: { requiresAuth: true, requiresAdmin: true } },
  { path: '/stat_page/user', name: 'UserStats', component: StatPage_user, meta: { requiresAuth: true, requiresUser: true } },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

router.beforeEach((to, from, next) => {
   const auth = useAuthStore()

  // Wait until Pinia is hydrated in case of refresh
  if (to.meta.requiresAuth) {
    if (!auth.isAuthenticated) {
      next('/login')
    } else if (to.meta.role && auth.role !== to.meta.role) {
      // Authenticated but wrong role
      if (auth.role === 'admin') next('/admin')
      else if (auth.role === 'user') next('/user')
      else next('/login')
    } else {
      next()
    }
  } else {
    next()
  }
})

export default router






// } else if (to.meta.role && auth.role !== to.meta.role) {