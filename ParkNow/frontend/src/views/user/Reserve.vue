<template>
  <MDBContainer class="mt-4">
    <h2 class="text-center mb-4 glowing-title">🅿️ Reserve a Parking Spot</h2>

    <MDBRow>
      <MDBCol
        v-for="lot in lots"
        :key="lot.id"
        md="6"
        lg="4"
        class="mb-4"
      >
        <MDBCard class="parchment-card shadow-4">
          <MDBCardBody>
            <h5 class="card-title">{{ lot.prime_location_name }}</h5>
            <p><strong>ID:</strong> {{ lot.id }}</p>
            <p><strong>Address:</strong> {{ lot.address }}</p>
            <p><strong>Pin Code:</strong> {{ lot.pin_code }}</p>
            <p><strong>Price:</strong> ₹{{ lot.price }}</p>
            <p><strong>Total Spots:</strong> {{ lot.number_of_spots }}</p>
            <p>
              <strong>Available Spots:</strong>
              <span :class="lot.available_spots > 0 ? 'text-success' : 'text-danger'">
                {{ lot.available_spots }}
              </span>
            </p>
            <MDBBtn
              color="primary"
              block
              :disabled="lot.available_spots === 0"
              @click="openReservationForm(lot)"
            >
              Reserve Spot
            </MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

    <!-- Pagination Controls -->
    <div class="d-flex justify-content-center mt-4">
      <MDBBtn color="dark" :disabled="page === 1" @click="changePage(page - 1)" class="me-2">
        ⏮ Prev
      </MDBBtn>
      <MDBBtn color="dark" :disabled="page === totalPages" @click="changePage(page + 1)">
        Next ⏭
      </MDBBtn>
    </div>

        <!-- Reservation Modal -->
    <div v-if="selectedLot" class="modal d-block" tabindex="-1" style="background-color: rgba(0,0,0,0.5)">
    <div class="modal-dialog">
        <div class="modal-content">
        <form @submit.prevent="handleReservation">
            <div class="modal-header">
            <h5 class="modal-title">Book the Parking Spot @{{ selectedLot.prime_location_name }}</h5>
            <button type="button" class="btn-close" @click="selectedLot = null; selectedSpot = null"></button>
            </div>
            <div class="modal-body">

            <!-- Lot ID (prefilled) -->
            <div class="mb-3">
                <label class="form-label">Lot ID</label>
                <input type="text" class="form-control" :value="selectedLot.id" readonly />
            </div>

            <!-- User ID (prefilled) -->
            <div class="mb-3">
                <label class="form-label">User ID</label>
                <input type="text" class="form-control" :value="user.id" readonly />
            </div>               
             <!-- Parking Cost (optional/editable or calculated) -->
            <div class="mb-3">
                <label class="form-label">Parking Cost (₹)</label>
                <input v-model="parkingCost" type="number" class="form-control" required />
            </div>
    

            <!-- Vehicle Number (editable) -->
            <div class="mb-3">
                <label class="form-label">Vehicle Number</label>
                <input v-model="vehicleNumber" type="text" class="form-control" required />
            </div>
            </div>

            <div class="modal-footer">
            <MDBBtn color="secondary" @click="selectedLot = null; selectedSpot = null">Cancel</MDBBtn>
            <MDBBtn type="submit" color="primary">Reserve</MDBBtn>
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
    successMessage.value = `✅ Spot ${res.data.spot_id} reserved successfully!`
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

onMounted(fetchLots)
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
</style>
