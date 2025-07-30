<template>
  <MDBContainer class="mt-4">
    <h2 class="text-center mb-4 glowing-title">📜 Your Reservation History</h2>

    <!-- ⌛ Loading Spinner -->
    <div v-if="loading" class="text-center my-5">
      <MDBSpinner color="primary" />
    </div>

    <!-- 🛛 No Reservations -->
    <div v-else-if="reservations.length === 0" class="text-center text-muted mt-4">
      🚫 No reservations found.
    </div>

    <!-- 🔍 Search, Filter, Export -->
    <div v-else>
      <MDBRow class="mb-4 align-items-end">
        <!-- 🔽 Filter Dropdown -->
        <MDBCol md="4">
          <div class="form-group">
            <select v-model="searchField" class="form-select" id="searchField">
              <option disabled value="filterby">🔍 Filter by:</option>
              <option value="vehicle_number">Vehicle Number</option>
              <option value="lot_name">Lot Name</option>
              <option value="status">Status</option>
              <option value="spot_number">Spot Number</option>
            </select>
          </div>
        </MDBCol>

        <!-- 🔍 Search Input -->
        <MDBCol md="4">
          <MDBInput
            label="Search My Reservations"
            v-model="searchQuery"
            type="text"
            class="form-control glowing-input"
            placeholder="Start typing to filter..."
          />
        </MDBCol>

        <!-- 🔍 Search Button -->
        <MDBCol md="2">
          <MDBBtn color="primary" block @click="applySearch">
            🔍 Search
          </MDBBtn>
        </MDBCol>

        <!-- 📅 Export Button -->
        <MDBCol md="2">
          <MDBBtn color="info" block @click="exportCSV" :disabled="loading">
            📅 Export CSV
          </MDBBtn>
        </MDBCol>
      </MDBRow>

      <!-- ⛽ Reservation Cards -->
      <MDBRow>
        <MDBCol
          v-for="reservation in reservations"
          :key="reservation.reservation_id"
          v-show="matchesSearch(reservation)"
          md="6"
          lg="4"
          class="mb-4"
        >
          <MDBCard class="parchment-card shadow-4">
            <MDBCardBody>
              <h5 class="card-title">{{ reservation.lot_name || 'Unknown' }}</h5>
              <p><strong>ID:</strong> {{ reservation.reservation_id }}</p>
              <p><strong>Vehicle No:</strong> {{ reservation.vehicle_number }}</p>
              <p><strong>Parking Time:</strong> {{ reservation.parking_timestamp || 'N/A' }}</p>
              <p><strong>Leaving Time:</strong> {{ reservation.leaving_timestamp || 'Not left yet' }}</p>

              <p>
                <strong>Status:</strong>
                <span :class="statusClass(reservation.status)">
                  {{ reservation.status }}
                </span>
              </p>

              <p>
                <strong>Payment:</strong>
                <span :class="paymentClass(reservation.payment_status)">
                  {{ reservation.payment_status }}
                </span>
              </p>

              <MDBCardText class="mt-2">
                <MDBBadge color="info" class="me-2">⏳ Duration: {{ reservation.duration_minutes }} min</MDBBadge>
                <MDBBadge color="success">
                  💸 ₹ Total cost:
                  <span v-if="reservation.status === 'completed'">
                    {{ reservation.parking_cost }}
                  </span>
                  <span v-else>-</span>
                </MDBBadge>
                <br />
                <MDBBadge color="secondary">📊 Cost breakdown: {{ reservation.cost_breakdown }}</MDBBadge>
              </MDBCardText>

              <MDBTooltip tag="span" title="How cost was calculated">
                📊 Breakdown: <u>{{ reservation.cost_breakdown }}</u>
              </MDBTooltip>

              <MDBBtn
                v-if="reservation.status === 'active'"
                color="danger"
                size="sm"
                @click="openReleaseModal(reservation)"
              >
                Release
              </MDBBtn>
              <MDBBtn v-else color="success" size="sm" disabled>
                Parked Out
              </MDBBtn>
            </MDBCardBody>
          </MDBCard>
        </MDBCol>
      </MDBRow>
    </div>

    <!-- ⏹ Pagination -->
    <div v-if="totalPages > 1" class="d-flex justify-content-center mt-4">
      <MDBBtn color="dark" :disabled="page === 1" @click="changePage(page - 1)" class="me-2">⏮ Prev</MDBBtn>
      <MDBBtn color="dark" :disabled="page === totalPages" @click="changePage(page + 1)">Next ⏭</MDBBtn>
    </div>

    <!-- ⚠️ Error Message -->
    <div v-if="error" class="alert alert-danger mt-3 text-center">{{ error }}</div>

    <!-- 🚪 Release Modal -->
    <MDBModal v-model="showModal" staticBackdrop>
      <MDBModalHeader>
        <MDBModalTitle>Release the Parking Spot</MDBModalTitle>
      </MDBModalHeader>
      <MDBModalBody>
        <p><strong>Spot ID:</strong> {{ selected.spot_id }}</p>
        <p><strong>Vehicle Number:</strong> {{ selected.vehicle_number }}</p>
        <p><strong>Parking Time:</strong> {{ formatDate(selected.parking_timestamp) }}</p>
        <p><strong>Leaving Time:</strong> {{ selected.leaving_timestamp ? formatDate(selected.leaving_timestamp) : 'Not left yet' }}</p>
        <p><strong>Duration:</strong> {{ selected.duration_minutes || 'Ongoing' }} minutes</p>
        <p><strong>Cost per hour:</strong> ₹{{ selected.parking_cost }}</p>
        <p><strong>Cost Breakdown:</strong> {{ selected.cost_breakdown || 'Pending' }}</p>
      </MDBModalBody>
      <MDBModalFooter>
        <MDBBtn color="secondary" @click="showModal = false">Cancel</MDBBtn>
        <MDBBtn color="danger" @click="releaseSpot">Release</MDBBtn>
      </MDBModalFooter>
    </MDBModal>
  </MDBContainer>
</template>



<script setup>
import {
  MDBContainer, MDBRow, MDBCol, MDBCard, MDBCardBody,
  MDBBtn, MDBSpinner, MDBModal, MDBModalHeader, MDBModalBody,
  MDBModalFooter, MDBModalTitle
} from 'mdb-vue-ui-kit'

import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

const toast = useToast()
const user = JSON.parse(localStorage.getItem('user') || '{}')

const reservations = ref([])
const error = ref('')
const loading = ref(true)
const page = ref(1)
const perPage = 6
const totalPages = ref(1)

const showModal = ref(false)
const selected = ref({})

const fetchReservations = async () => {
  try {
    loading.value = true
    error.value = ''
    const token = localStorage.getItem('access_token')
    const res = await api.get(`/my_reservations/${user.id}`, {
      headers: {
        Authorization: `Bearer ${token}`
      },
      params: {
        page: page.value,
        per_page: perPage
      }
    })

    reservations.value = res.data.reservations || []
    totalPages.value = Math.ceil(res.data.total_count / perPage) || 1
  } catch (err) {
    error.value = 'Failed to load reservation history.'
    console.error(err)
  } finally {
    loading.value = false
  }
}

const changePage = (newPage) => {
  if (newPage >= 1 && newPage <= totalPages.value) {
    page.value = newPage
    fetchReservations()
  }
}

const statusClass = (status) => {
  switch (status) {
    case 'active': return 'text-success'
    case 'completed': return 'text-primary'
    case 'cancelled': return 'text-danger'
    case 'released': return 'text-warning'
    default: return 'text-muted'
  }
}

const paymentClass = (paymentStatus) => {
  switch (paymentStatus) {
    case 'paid': return 'text-success'
    case 'pending': return 'text-warning'
    case 'failed': return 'text-danger'
    default: return 'text-muted'
  }
}

const openReleaseModal = (reservation) => {
  const now = new Date()
  const formattedTime = now.toISOString().slice(0, 19).replace('T', ' ') // yyyy-mm-dd HH:MM:SS

  selected.value = {
    ...reservation,
    leaving_timestamp: formattedTime  // 🪄 auto-fill here
  }
  showModal.value = true
}


const formatDate = (datetimeString) => {
  const date = new Date(datetimeString)

  const dd = String(date.getDate()).padStart(2, '0')
  const mm = String(date.getMonth() + 1).padStart(2, '0')
  const yyyy = date.getFullYear()

  const hh = String(date.getHours()).padStart(2, '0')
  const min = String(date.getMinutes()).padStart(2, '0')
  const ss = String(date.getSeconds()).padStart(2, '0')

  return `${dd}-${mm}-${yyyy} ; ${hh}:${min}:${ss}`
}



const releaseSpot = async () => {
  const token = localStorage.getItem('access_token')
  console.log("📤 Attempting to release spot:", selected.value.spot_id)

  try {
    const res = await api.patch(`/release_spot/${selected.value.spot_id}`, null, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })

    console.log("✅ Spot released:", res.data)

if (res.data.updated_reservation) {
  selected.value.leaving_timestamp = res.data.updated_reservation.leaving_timestamp
  selected.value.status = res.data.updated_reservation.status
  selected.value.parking_cost = res.data.updated_reservation.parking_cost
  selected.value.duration_minutes = res.data.updated_reservation.duration_minutes
  selected.value.cost_breakdown = res.data.updated_reservation.cost_breakdown
}


    toast.success('✅ Spot released successfully')
    showModal.value = false
    fetchReservations()
  } catch (err) {
    console.error("❌ Error releasing spot:", err?.response || err)
    toast.error(err?.response?.data?.error || '❌ Failed to release spot')
  }
}

const exportCSV = async () => {
  try {
    const token = localStorage.getItem("access_token")
    const res = await api.get(`/my_reservations/${user.id}`, {
      headers: {
        Authorization: `Bearer ${token}`
      },
      responseType: 'blob'  // 👈 Required for file download
    })

    const blob = new Blob([res.data], { type: 'text/csv' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `reservation_export_user_${user.id}.csv`)
    document.body.appendChild(link)
    link.click()
    link.remove()
    toast.success("✅ CSV exported successfully")

  } catch (err) {
    console.error("❌ CSV Export failed:", err)
    toast.error("Failed to export CSV")
  }
}

const searchField = ref('filterby')  // Default selected filter field
const searchQuery = ref('')          // Search input value

function matchesSearch(res) {
  const field = searchField.value
  const value = res[field]?.toString().toLowerCase() || ''
  return value.includes(searchQuery.value.trim().toLowerCase())
}

function applySearch() {
  searchQuery.value = searchQuery.value.trim()
}



onMounted(fetchReservations)
</script>

<style scoped>
.parchment-card {
  background: #fffdf6;
  border: 2px dashed goldenrod;
  border-radius: 15px;
  transition: all 0.3s ease-in-out;
}
.parchment-card:hover {
  box-shadow: 0 0 15px gold;
  transform: scale(1.02);
}
.glowing-title {
  font-family: 'Cinzel', serif;
  text-shadow: 1px 1px 8px gold;
}
.glowing-input {
  border: 2px solid #ffd700;
  border-radius: 12px;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.3);
}
.glowing-input:focus {
  outline: none;
  box-shadow: 0 0 14px rgba(255, 215, 0, 0.6);
}

</style>


