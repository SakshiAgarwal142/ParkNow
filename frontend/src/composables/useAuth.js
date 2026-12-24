import { ref } from 'vue'


const isAuthenticated = ref(false)
const userRole = ref(null)


export function useAuth() {
  const checkAuth = () => {
    const token = localStorage.getItem('access_token')
    const user = JSON.parse(localStorage.getItem('user') || 'null')

    if (token && user?.role) {
      isAuthenticated.value = true
      userRole.value = user.role
    } else {
      isAuthenticated.value = false
      userRole.value = null
    }
  }


  return {
    isAuthenticated,
    userRole,
    checkAuth
  }
}
