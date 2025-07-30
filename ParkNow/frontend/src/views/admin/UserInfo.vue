<template>
  <MDBContainer class="mt-4">
    <h2 class="text-center mb-4 glowing-title">🧙‍♂️ All Registered Wizards</h2>

    <!-- 🔍 Search + Filter -->
    <MDBRow class="mb-3">
       <MDBCol md="4">
        <div class="form-group">
          <select v-model="searchField" class="form-select">
            <option disabled value="filterby">🔍Filter by:</option>
            <option value="username">Username</option>
            <option value="email">Email</option>
            <option value="full_name">Full Name</option>
            <option value="id">User ID</option>
          </select>
        </div>
      </MDBCol>
      <MDBCol md="4">
        <MDBInput
          v-model="searchQuery"
          label="Search UserInfo"
          placeholder="Search users..."
          class="form-control glowing-input"
          text="Search by username, email, or full name"
        />
      </MDBCol>
      <MDBCol md="4" class="d-flex align-items-end">
        <MDBBtn color="primary" @click="applySearch">🔍 Search</MDBBtn>
      </MDBCol>
    </MDBRow>

    <!-- 🧙‍♂️ User Cards -->
    <MDBRow>
      <MDBCol
        v-for="user in users"
        :key="user.id"
        md="6"
        lg="4"
        class="mb-4"
        v-show="!searchQuery || matchesSearch(user)"
      >
        <MDBCard class="parchment-card shadow-4">
          <MDBCardBody>
            <h5 class="card-title">🪪 {{ user.full_name }}</h5>
            <p><strong>ID:</strong> {{ user.id }}</p>
            <p><strong>Username:</strong> {{ user.username }}</p>
            <p><strong>Email:</strong> {{ user.email }}</p>
            <p><strong>Role:</strong>
              <MDBBadge :color="user.role === 'admin' ? 'danger' : 'primary'" class="text-uppercase">
                {{ user.role }}
              </MDBBadge>
            </p>
            <p><strong>Joined:</strong> {{ user.created_at }}</p>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

    <!-- Pagination -->
    <div class="d-flex justify-content-center mt-4">
      <MDBBtn
        color="dark"
        :disabled="page === 1"
        @click="changePage(page - 1)"
        class="me-2"
      >
        ⏮ Prev
      </MDBBtn>
      <MDBBtn
        color="dark"
        :disabled="page === totalPages"
        @click="changePage(page + 1)"
      >
        Next ⏭
      </MDBBtn>
    </div>
  </MDBContainer>
</template>



<script setup>
import {
  MDBContainer,
  MDBRow,
  MDBCol,
  MDBCard,
  MDBCardBody,
  MDBBadge,
  MDBBtn
} from 'mdb-vue-ui-kit'

import { ref, onMounted } from 'vue'
import api from '@/services/api'
import { useToast } from 'vue-toastification'

const toast = useToast()

const users = ref([])
const page = ref(1)
const perPage = 6
const totalPages = ref(1)

const fetchUsers = async () => {
  try {
    const token = localStorage.getItem('access_token')
    const res = await api.get('/user_info', {
      headers: {
        Authorization: `Bearer ${token}`
      },
      params: {
        page: page.value,
        per_page: perPage
      }
    })
    users.value = res.data.users
    totalPages.value = res.data.pages
    toast.success(`Loaded ${users.value.length} users`)
  } catch (err) {
    toast.error(err.response?.data?.message || 'Failed to load users')
  }
}

const changePage = (newPage) => {
  if (newPage >= 1 && newPage <= totalPages.value) {
    page.value = newPage
    fetchUsers()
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
onMounted(() => {
  fetchUsers()
})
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
