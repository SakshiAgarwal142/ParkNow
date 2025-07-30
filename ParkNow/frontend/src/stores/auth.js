// src/stores/auth.js
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/services/api' 
import { useToast } from 'vue-toastification'



export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('access_token') || null)
  const user = ref(JSON.parse(localStorage.getItem('user')) || null)

  const isAuthenticated = computed(() => !!token.value && !!user.value)
  const role = computed(() => user.value?.role || null)

  const hasNotifications = ref(true)
  const isDark = ref(localStorage.getItem('theme') === 'dark')

  const defaultPrefs = {
    accentColor: 'blue',
    fontSize: 'medium',
    timeFormat: '24',
    dateFormat: 'DD-MM-YYYY',
    timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
    language: 'en',
    notifications: {
      enabled: true,
      onUpdates: true,
      dailyTime: '09:00',
    },
    accessibility: {
      highContrast: false,
      soundFx: false,
    },
    session: {
      autoLogout: '30',
      rememberMe: true,
    }
  }

  const storedPrefs = JSON.parse(localStorage.getItem('preferences') || 'null')
  const preferences = ref(storedPrefs || defaultPrefs)

  const router = useRouter()
  const toast = useToast()


  // 🔐 Set token and user after login
  function setAuth(newToken, newUser) {
    token.value = newToken
    user.value = newUser
    localStorage.setItem('access_token', newToken)
    localStorage.setItem('user', JSON.stringify(newUser))
  }

  async function login(username, password) {
    try {
      const res = await api.post('/login', { username, password })
      const token = res.data.access_token
      if (!token) {
        throw new Error('No token received')
      }
      localStorage.setItem('access_token', token)
      api.defaults.headers.common['Authorization'] = `Bearer ${token}`
      const user = res.data.user || { role: res.data.role }
      setAuth(token, user)
      toast.success(`✅ ${user.username} logged in successfully!`)
      router.push(user.role === 'admin' ? '/admin' : '/user')
    } catch (err) {
      const message = err?.response?.data?.message || 'Invalid credentials'
      toast.error(`Login failed: ${message}`)
      throw new Error(message)
    }
  }

  async function register({ fullName, username, email, password }) {
    if (!email.includes('@') || password.length < 6) {
      toast.error('Please enter a valid email and password (min 6 chars)')
      return
    }
    try {
      await api.post('/signup', {
        full_name: fullName,
        username,
        email,
        password
      })
      toast.success(`✅ Registration successful! Please login.`)
      router.push('/login')
    } catch (err) {
      toast.error(err.response?.data?.message || 'Signup failed')
    }
  }
function clearAuth() {
  token.value = null
  user.value = null
  localStorage.removeItem('access_token')
  localStorage.removeItem('user')
}
async function logout() {
  try {
    if (token.value) {
      await api.post('/logout') // ❌ REMOVE {}
    }
    toast.success(`✅ logged out successfully!`)
  } catch (err) {
    const message = err?.response?.data?.message || err?.message || 'Logout failed'
    toast.error(message)
  } finally {
    clearAuth()
    router.push('/')
  }
}



// function clearAuth() {
//   token.value = null
//   user.value = null
//   localStorage.removeItem('access_token')
//   localStorage.removeItem('user')
// }
// async function logout() {
//   try {
//     await api.post('/logout')
//     toast.success('Logged out successfully!')
//   } catch (err) {
//     toast.error(err?.response?.data?.message || 'Logout failed')
//   } finally {
//     clearAuth()
//     router.push('/login')
//   }
// }

// 🚪 Logout and redirect to login
// async function logout() {
//   try {
//     if (token.value) {
//       await api.post('/logout', null, {
//         withCredentials: true // 🧁 Send cookies with the request
//       })
//     }
//     toast.success('Logged out successfully!')
//   } catch (err) {
//     const message = err?.response?.data?.message || err?.message || 'Logout failed'
//     toast.error(message)
//   } finally {
//     clearAuth()
//     router.push('/login')
//   }
// }

// function clearAuth() {
//   token.value = null
//   user.value = null
//   localStorage.removeItem('access_token')
//   localStorage.removeItem('user')
// }

// // 🚪 Logout and redirect to login
// async function logout() {
//   try {
//     if (token.value) {
//       await api.post('/logout')[
//         {
//           headers: { Authorization: `Bearer ${token.value}` }
//         }
//       ] // Send empty body to avoid 422)
//     }
//     toast.success('Logged out successfully!')
//   } catch (err) {
//     const message = err?.response?.data?.message || err?.message || 'Logout failed'
//     toast.error(message)
//   } finally {
//     clearAuth()
//     router.push('/login')
//   }
// }


  // function clearAuth() {
  //   token.value = null
  //   user.value = null
  //   localStorage.removeItem('access_token')
  //   localStorage.removeItem('user')
  // }
  // // 🚪 Logout and redirect to login
  // async function logout() {
  //   try {
  //     if (token.value) {
  //       await api.post('/logout', {}) // Send empty body to avoid 422
  //     }
  //     toast.success('Logged out successfully!')
  //   } catch (err) {
  //     const message = err?.response?.data?.message || err?.message || 'Logout failed'
  //     toast.error(message)
  //   } finally {
  //     clearAuth()
  //     router.push('/login')
  //   }
  // }
  function clearNotifications() {
    hasNotifications.value = false
    toast.success("Notifications cleared!")
  }

  function toggleTheme() {
    isDark.value = !isDark.value
    document.body.classList.toggle('dark-mode', isDark.value)
    localStorage.setItem('theme', isDark.value ? 'dark' : 'light')
  }

  function savePreferences(newPrefs) {
    preferences.value = newPrefs
    localStorage.setItem('preferences', JSON.stringify(newPrefs))
    toast.success('Preferences saved!')
  }


async function updateProfile(data) {
  try {
    await api.put('/update_profile', data, {
      headers: { Authorization: `Bearer ${token.value}` }
    })
    setAuth(token.value, {
      ...user.value,
      ...data
    })
    toast.success('Profile updated!')
    return true
  } catch (err) {
    console.error('Update Error:', err)
    console.error('Backend response:', err.response?.data)
    toast.error(err.response?.data?.message || 'Failed to update profile')
    return false
  }
}


  async function changePassword({ oldPassword, newPassword }) {
    try {
      await api.put('/change_password', {
        old_password: oldPassword,
        new_password: newPassword
      })
      toast.success('Password changed!')
      return true
    } catch (err) {
      toast.error(err.response?.data?.message || 'Password change failed')
      return false
    }
  }

  async function deleteAccount() {
    try {
      await api.delete('/delete_account', {
        headers: { Authorization: `Bearer ${token.value}` }
      })
      toast.success('Account deleted')
      await logout()
    } catch (err) {
      toast.error(err.response?.data?.message || 'Delete failed')
    }
  }
  
  
  return {
    token,
    user,
    isAuthenticated,
    role,
    setAuth,
    login,
    register,
    logout,
    clearNotifications,
    hasNotifications,
    toggleTheme,
    isDark,
    updateProfile,
    changePassword,
    deleteAccount,
    preferences,
    savePreferences,

  }
})
