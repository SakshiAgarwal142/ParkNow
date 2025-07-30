<template>
  <MDBCard class="search-card mx-5 my-3 p-3 parchment-border shadow-3">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
      
      <!-- 🔍 Filter Dropdown -->
      <select v-model="selectedFilter" class="form-select me-2">
        <option disabled value="">🔍 Filter By</option>
        <option v-for="opt in filterOptions" :key="opt.value" :value="opt.value">
          {{ opt.text }}
        </option>
      </select>

      <!-- 🔎 Search Input -->
      <MDBInput
        v-model="searchQuery"
        label="Enter search text"
        class="flex-grow-1 me-2"
      />

      <!-- 🔍 Search Button -->
      <MDBBtn color="dark" @click="submitSearch">
        <i class="fas fa-search me-1"></i> Search
      </MDBBtn>
    </div>
  </MDBCard>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

import { MDBCard, MDBInput, MDBBtn } from 'mdb-vue-ui-kit'

const auth = useAuthStore()
const route = useRoute()
const toast = useToast()

const selectedFilter = ref('')
const searchQuery = ref('')

// 🔍 Role + route-aware filter options
const FILTER_MAP = {
  admin: {
    '/parking_lot': ['Lot Name', 'Address', 'Pin Code'],
    '/admin': ['Username', 'Email', 'Full Name'],
    '/stat_page': ['Date', 'Status'],
  },
  user: {
    '/user': ['Location', 'Status'],
    '/my_reservations': ['Vehicle No.', 'Status', 'Booking Date'],
  },
}

// ⏬ Dropdown options for current route + role
const filterOptions = computed(() => {
  const options = FILTER_MAP[auth.role]?.[route.path] || []
  return options.map(option => ({ text: option, value: option }))
})

// 🔍 API call to backend search endpoint
async function submitSearch() {
  if (!selectedFilter.value || !searchQuery.value) {
    toast.warning('Please select a filter and enter a search term.')
    return
  }

  try {
    const res = await api.get('/search', {
      params: {
        page: route.path,
        filter: selectedFilter.value,
        query: searchQuery.value,
      },
    })
    toast.success(`Found ${res.data.length} result(s)!`)
    console.log('Search Results:', res.data)
    // TODO: Emit or store in Pinia if needed
  } catch (err) {
    toast.error('Search failed. Please try again.')
  }
}
</script>

<style scoped>
.search-card {
  background-color: #fff9e6;
  border: 2px dashed goldenrod;
  border-radius: 12px;
  box-shadow: 0 0 10px rgba(218, 165, 32, 0.4);
}

.parchment-border {
  box-shadow: 0 0 8px goldenrod;
}

.form-select {
  min-width: 180px;
}

::placeholder {
  font-style: italic;
}
</style>
