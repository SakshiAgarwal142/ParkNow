// src/utils/api.js
import axios from 'axios'
const api = axios.create({
  baseURL: 'http://127.0.0.1:5000/api',
  headers: {
    'Content-Type': 'application/json',
  },
  withCredentials: false// 🍪 Send cookies
})
// ✅ Request Interceptor: Attach token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// ✅ Response Interceptor: Handle token errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      const { status } = error.response

      if ([401, 403].includes(status)) {
        // 🔒 Token expired or invalid
        localStorage.removeItem('access_token')
        localStorage.removeItem('user')
        window.location.href = '/login'
      }

      if (status === 422) {
        // 🔧 Usually form validation error — allow error through
        return Promise.reject(error)
      }
    }

    return Promise.reject(error)
  }
)

export default api

// api.getParkingLots()

// api.reserveSpot(id)

// api.releaseSpot(id)