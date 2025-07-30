import { defineStore } from 'pinia'
import api from '@/services/api'
import { ref } from 'vue'

export const useReservationStore = defineStore('reservation', () => {
  const reservations = ref([])

  async function fetchReservations() {
    try {
      const res = await api.get('/reserve_spot')
      reservations.value = res.data
      console.log('✅ Reservations fetched:', res.data)  // <== This will now log in terminal
    } catch (err) {
      console.error('❌ Failed to fetch reservations:', err)
    }
  }

  return { reservations, fetchReservations }
})
