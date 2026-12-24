import { defineStore } from 'pinia'
import api from '@/services/api'
import { ref } from 'vue'

export const useParkingStore = defineStore('parking', () => {
  const lots = ref([])
  const filteredLots = ref([])

  async function fetchLots() {
    try {
      const res = await api.get('/parking_lot')
      lots.value = res.data
      filteredLots.value = [...res.data]
    } catch (err) {
      console.error('Failed to fetch lots', err)
    }
  }

  return { lots, filteredLots, fetchLots, reservation }
})
