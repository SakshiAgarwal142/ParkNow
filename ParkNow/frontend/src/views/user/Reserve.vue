<template>
  <MDBContainer class="mt-4">
    <h2 class="text-center mb-5 glowing-title">
      ✨ Ready to Reserve Parking Spot? ✨
    </h2>

    <!-- 🔍 Glowing Live Search Filter -->
    <MDBRow class="align-items-center mb-5 bg-dark py-3 rounded search-glow">
      <MDBCol md="4">
        <select v-model="searchField" class="form-select glowing-select">
          <option disabled value="filterby">🔍 Filter by:</option>
          <option value="prime_location_name">📍 Location</option>
          <option value="address">🗺 Address</option>
          <option value="pin_code">📮 Pin Code</option>
          <option value="id">🆔 Lot ID</option>
          <option value="price">💸 Price</option>
          <option value="available_spots">🅿️ Availability</option>
        </select>
      </MDBCol>
      <MDBCol md="4">
        <MDBInput
          v-model="searchQuery"
          label="Type to search Available Parking..."
          type="text"
          class="text-glow"
          placeholder="✨ Start typing a keyword..."
        />
      </MDBCol>
      <MDBCol md="4" class="d-flex justify-content-end">
        <MDBBtn color="warning" class="text-dark fw-bold sparkle-btn" @click="applySearch">
          🔍 Search
        </MDBBtn>
      </MDBCol>
    </MDBRow>

    <!-- 🚫 No Match Message -->
    <div
      v-if="searchQuery && !lots.some(lot => matchesSearch(lot))"
      class="text-center text-muted mb-4 glowing-title"
    >
      🚫 No matching magical lots found.
    </div>

    <!-- ✨ Parking Lot Cards -->
    <MDBRow>
      <MDBCol
        v-for="lot in lots"
        :key="lot.id"
        v-show="!searchQuery || matchesSearch(lot)"
        md="6"
        lg="4"
        class="mb-4"
      >
        <MDBCard class="parchment-card shadow-5 hover-elevate">
          <MDBCardBody>
            <h5 class="card-title text-warning text-glow">
              <i class="fas fa-map-marker-alt me-2"></i>{{ lot.prime_location_name }}
            </h5>
            <p><i class="fas fa-id-card me-2 text-light"></i><strong>ID:</strong> {{ lot.id }}</p>
            <p><i class="fas fa-map me-2 text-light"></i><strong>Address:</strong> {{ lot.address }}</p>
            <p><i class="fas fa-thumbtack me-2 text-light"></i><strong>Pin Code:</strong> {{ lot.pin_code }}</p>
            <p><i class="fas fa-tag me-2 text-light"></i><strong>Price:</strong> ₹{{ lot.price }}</p>
            <p><i class="fas fa-parking me-2 text-light"></i><strong>Total Spots:</strong> {{ lot.number_of_spots }}</p>
            <p>
              <strong>Available Spots:</strong>
              <span :class="lot.available_spots > 0 ? 'text-success' : 'text-danger'">
                {{ lot.available_spots }}
              </span>
            </p>
            <MDBBtn
              color="warning"
              class="w-100 sparkle-btn"
              :disabled="lot.available_spots === 0"
              @click="openReservationForm(lot)"
            >
              🪄 Reserve Spot
            </MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

    <!-- Pagination -->
    <div class="d-flex justify-content-center mt-4">
      <MDBBtn color="dark" :disabled="page === 1" @click="changePage(page - 1)" class="me-2">
        ⏮ Prev
      </MDBBtn>
      <MDBBtn color="dark" :disabled="page === totalPages" @click="changePage(page + 1)">
        Next ⏭
      </MDBBtn>
    </div>

    <!-- 🧙 Reservation Modal -->
    <div
      v-if="selectedLot"
      class="modal d-block parchment-blur"
      tabindex="-1"
    >
      <div class="modal-dialog">
        <div class="modal-content border-warning shadow-5 rounded parchment-border">
          <form @submit.prevent="handleReservation">
            <div class="modal-header bg-dark text-warning">
              <h5 class="modal-title">
                ✨ Reserve at {{ selectedLot.prime_location_name }}
              </h5>
              <button type="button" class="btn-close" @click="selectedLot = null; selectedSpot = null"></button>
            </div>
            <div class="modal-body">
              <div class="mb-3">
                <label class="form-label">Lot ID</label>
                <input type="text" class="form-control" :value="selectedLot.id" readonly />
              </div>
              <div class="mb-3">
                <label class="form-label">User ID</label>
                <input type="text" class="form-control" :value="user.id" readonly />
              </div>
              <div class="mb-3">
                <label class="form-label">Parking Cost (₹)</label>
                <input v-model="parkingCost" type="number" class="form-control" required />
              </div>
              <div class="mb-3">
                <label class="form-label">Vehicle Number</label>
                <input v-model="vehicleNumber" type="text" class="form-control" required />
              </div>
            </div>
            <div class="modal-footer">
              <MDBBtn color="secondary" @click="selectedLot = null; selectedSpot = null">Cancel</MDBBtn>
              <MDBBtn type="submit" color="warning" class="fw-bold">🧙 Reserve</MDBBtn>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- Alerts -->
    <div v-if="error" class="alert alert-danger mt-3 text-center">{{ error }}</div>
    <div v-if="successMessage" class="alert alert-success mt-3 text-center">{{ successMessage }}</div>
  </MDBContainer>
</template>



<script setup>
import {
  MDBContainer,
  MDBRow,
  MDBCol,
  MDBCard,
  MDBCardBody,
  MDBBtn
} from 'mdb-vue-ui-kit'

import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

const toast = useToast()

const user = JSON.parse(localStorage.getItem('user') || '{}')
const lots = ref([])
const page = ref(1)
const perPage = 6
const totalPages = ref(1)

const selectedLot = ref(null)
const selectedSpot = ref(null)
const vehicleNumber = ref('')
const parkingCost = ref('')
const error = ref('')
const successMessage = ref('')

const fetchLots = async () => {
  try {
    const token = localStorage.getItem('access_token')
    const res = await api.get('/reserve_spot', {
      headers: {
        Authorization: `Bearer ${token}`,
        Accept: 'application/json'
      },
      params: {
        page: page.value,
        per_page: perPage
      }
    })

    lots.value = res.data.lots
    totalPages.value = res.data.pages
    toast.success(`🚗 Loaded ${lots.value.length} parking lots`)
  } catch (err) {
    console.error("❌ Error fetching lots:", err.response?.data || err.message)
    error.value = 'Failed to load parking lots'
  }
}

const openReservationForm = (lot) => {
  selectedLot.value = lot
  vehicleNumber.value = ''
  parkingCost.value = lot.price
  error.value = ''
  successMessage.value = ''
}

const handleReservation = async () => {
  try {
    const token = localStorage.getItem('access_token')
    const res = await api.post('/reservations/auto', {
      lot_id: selectedLot.value.id,
      vehicle_number: vehicleNumber.value,
      parking_cost: parkingCost.value
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        Accept: 'application/json'
      }
    })

    // ✅ Save spot ID
    selectedSpot.value = { id: res.data.spot_id }

    // ✅ Show success message with spot ID
    toast.success(`🎉 Spot #${res.data.spot_id} reserved successfully!`, {
      timeout: 4000,
      closeOnClick: true,
      pauseOnHover: true,
    })

    // successMessage.value = `✅ Spot ${res.data.spot_id} reserved successfully!`
    selectedLot.value = null
    await fetchLots()

  } catch (err) {
    console.error("❌ Reservation failed:", err.response?.data || err.message)
    error.value = err.response?.data?.message || 'Reservation failed'
  }
}

const changePage = (newPage) => {
  if (newPage >= 1 && newPage <= totalPages.value) {
    page.value = newPage
    fetchLots()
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

onMounted(fetchLots)
</script>

<style scoped>
@import "@/assets/user/reserve_spot.css";
</style>
