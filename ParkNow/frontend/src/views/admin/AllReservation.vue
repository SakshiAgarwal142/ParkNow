<template>
  <MDBContainer class="mt-4">
    <h2 class="text-center mb-4 glowing-title">📋 All Parking Reservations</h2>

    <!-- Loading Spinner -->
    <div v-if="loading" class="text-center my-5">
      <MDBSpinner color="primary" />
    </div>

    <!-- Error Message -->
    <div v-if="error" class="alert alert-danger text-center">
      {{ error }}
    </div>
    <div v-else>
    <!-- ✅ Export Button -->
      <div class="d-flex justify-content-end mb-3">
        <MDBBtn color="info" @click="exportCSV" :disabled="loading">
          📥 Export CSV
        </MDBBtn>
      </div>
    <!-- Reservation Table -->
      <MDBTable striped hover responsive>
        <thead class="table-dark">
          <tr>
            <th>#</th>
            <th>User</th>
            <th>Vehicle No.</th>
            <th>Lot Name</th>
            <th>Spot No.</th>
            <th>Start Time</th>
            <th>End Time</th>
            <th>Status</th>
            <th>Duration</th>
            <th>Payment</th>
            <th>Cost Breakdown</th>
          </tr>
        </thead>
      <tbody>
        <tr v-for="(res, index) in reservations" :key="res.id">
          <td>{{ index + 1 }}</td>
          <td>{{ res.username || 'N/A' }}</td>
          <td>{{ res.vehicle_number || 'N/A' }}</td>
          <td>{{ res.lot_name || 'N/A' }}</td>
          <td>{{ res.spot_number || 'N/A' }}</td>
          <td>{{ formatDate(res.parking_timestamp) }}</td>
          <td>
            {{ res.leaving_timestamp === "Not left yet" ? "Not left yet" : new Date(res.leaving_timestamp).toLocaleString() }}
          </td>

          <td>
            <MDBBadge :color="getStatusColor(res.status)">
              {{ res.status || 'unknown' }}
            </MDBBadge>
          </td>
          <td>{{ res.duration_minutes === "Ongoing" ? "Ongoing" : res.duration_minutes + ' min' }}</td>
          <td>
            <MDBBadge :color="res.payment_status === 'paid' ? 'success' : (res.payment_status === 'failed' ? 'danger' : 'warning')">
              {{ res.payment_status }}
            </MDBBadge>
          </td>

         <td>
          <MDBBadge color="info" pill>
            {{ res.cost_breakdown }}
          </MDBBadge>
        </td>
        </tr>
      </tbody>
    </MDBTable>
    </div>
  </MDBContainer>
</template>

<script setup>
import {
  MDBContainer,
  MDBTable,
  MDBBadge,
  MDBSpinner
} from 'mdb-vue-ui-kit'

import { ref, onMounted } from 'vue'
import api from '@/services/api'
import { useToast } from 'vue-toastification'

const toast = useToast()

// 📦 State
const reservations = ref([])
const loading = ref(true)
const error = ref(null)

// 📅 Format date for UI
const formatDate = (dateStr) => {
  return dateStr ? new Date(dateStr).toLocaleString() : '—'
}

// 🎨 Badge color based on status
const getStatusColor = (status) => {
  switch (status) {
    case 'active':
      return 'success'
    case 'completed':
      return 'info'
    case 'cancelled':
      return 'danger'
    default:
      return 'secondary'
  }
}

// 📥 Fetch all reservations
const fetchReservations = async () => {
  try {
    const token = localStorage.getItem('access_token')

    const res = await api.get('/all_reservations', {
      headers: { Authorization: `Bearer ${token}` }
    })
    console.log("✅ Reservations fetched:", res)

    reservations.value = res.data
    toast.success(`Loaded ${reservations.value.length} reservations`)
  } catch (err) {
    console.error('❌ Error fetching reservations:', err)

    if (err.response) {
      console.error('📩 Response:', err.response.data)
      error.value = err.response.data?.message || 'Failed to load reservation data.'
    } else {
      error.value = 'Network Error: Could not connect to server.'
    }

    toast.error(error.value)
  } finally {
    loading.value = false
  }
}
const exportCSV = async () => {
  try {
    const token = localStorage.getItem("access_token")
    const res = await api.get(`/all_reservations`, {
      headers: {
        Authorization: `Bearer ${token}`
      },
      responseType: 'blob'  // 👈 Required for file download
    })

    const blob = new Blob([res.data], { type: 'text/csv' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `all_reservations_export.csv`)
    document.body.appendChild(link)
    link.click()
    link.remove()
    toast.success("✅ CSV exported successfully")

  } catch (err) {
    console.error("❌ CSV Export failed:", err)
    toast.error("Failed to export CSV")
  }
}

// 🚀 Fetch on mount
onMounted(() => {
  fetchReservations()
})
</script>

<style scoped>
.glowing-title {
  font-family: 'Cinzel', serif;
  text-shadow: 0 0 6px #00bfff;
}
</style>
