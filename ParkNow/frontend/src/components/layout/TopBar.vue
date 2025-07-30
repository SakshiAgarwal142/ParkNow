<template>
  <MDBNavbar class="navbar-glow" expand="lg" dark bg="black">
    <MDBContainer fluid class="justify-content-between">
      
      <!-- Left: Logo -->
      <a class="navbar-brand d-flex align-items-center text-glow" href="#">
        <i class="fas fa-hat-wizard me-2 magic-logo"></i>
        <span class="fw-bold">ParkNow</span>
      </a>

      <!-- Center: Page Title -->
      <div class="text-center flex-grow-1">
        <h3 class="navbar-title glow-text mb-0">{{ pageTitle }}</h3>
      </div>

      <!-- Right: Actions -->
      <div class="d-flex align-items-center gap-3 ms-auto">
        
        <!-- 🔄 Refresh -->
        <MDBBtn size="sm" color="light" class="btn-icon" @click="refreshPage">
          <i class="fas fa-sync-alt"></i>
        </MDBBtn>

        <!-- 🌙 Theme Toggle -->
        <MDBBtn size="sm" color="light" class="btn-icon" aria-label="Toggle Theme">
          <i class="fas" :class="auth.isDark ? 'fa-sun' : 'fa-moon'"></i>
        </MDBBtn>

        <!-- 🔔 Notifications -->
        <div class="position-relative">
          <MDBBtn size="sm" color="light" class="notif-btn" @click="auth.clearNotifications">
            <i class="fas fa-bell"></i>
          </MDBBtn>
          <span v-if="auth.hasNotifications" class="badge-dot bg-danger"></span>
        </div>

        <!-- 👤 User Dropdown -->
        <div class="position-relative">
          <MDBBtn size="sm" color="light" class="btn-icon" @click="toggleDropdown">
            <i class="fas fa-user-circle me-1"></i>
            {{ displayName }} [{{ auth.role?.toUpperCase() }}]
          </MDBBtn>

          <!-- Floating Dropdown -->
          <div v-if="showDropdown" class="custom-dropdown">
            <div class="dropdown-item" @click="openProfileModal">
              <i class="fas fa-user text-purple me-2"></i> Profile
            </div>
            <div class="dropdown-item" @click="openSettingsModal">
              <i class="fas fa-cog text-muted me-2"></i> Preferences
            </div>
            <div class="dropdown-item" @click="handleLogout">
              <i class="fas fa-door-open text-warning me-2"></i> Logout
            </div>
          </div>
        </div>

      </div>
    </MDBContainer>

    <!-- Profile Modal -->
    <MDBModal v-model="profileOpen" centered>
      <MDBModalHeader>
        <MDBModalTitle>👤 Your Profile</MDBModalTitle>
      </MDBModalHeader>
      <MDBModalBody>
        <MDBCard class="text-center p-3 shadow-sm border-0">
          <MDBCardBody>
            <i class="fas fa-user-circle fa-3x text-primary mb-3"></i>

            <h5 class="mb-1">{{ auth.user?.full_name }}</h5>
            <p class="text-muted mb-1">@{{ auth.user?.username }}</p>
            <p class="text-muted mb-1">📧 {{ auth.user?.email }}</p>
            <!-- <p class="text-muted mb-1">📞 {{ auth.user?.phone || 'N/A' }}</p>
            <p class="text-muted mb-3">🚗 {{ auth.user?.vehicle_number || 'N/A' }}</p> -->

            <span class="badge bg-dark">{{ auth.role?.toUpperCase() }}</span>

            <hr class="my-4" />

            <MDBBtn color="info" block class="mb-2" @click="openUpdateProfileModal">
              <i class="fas fa-edit me-2"></i> Update Profile
            </MDBBtn>

            <MDBBtn color="warning" block class="mb-2" @click="openChangePasswordModal">
              <i class="fas fa-key me-2"></i> Change Password
            </MDBBtn>

            <MDBBtn color="danger" block @click="openDeleteModal">
              <i class="fas fa-trash-alt me-2"></i> Delete Account
            </MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBModalBody>
    </MDBModal>
  
    
    <MDBModal v-model="updateOpen" centered>
      <MDBModalHeader><MDBModalTitle>✏️ Update Profile</MDBModalTitle></MDBModalHeader>
      <MDBModalBody>
        <MDBInput v-model="form.full_name" label="Name" class="mb-3" />
        <MDBInput v-model="form.username" label="Username" class="mb-3" />
        <MDBInput v-model="form.email" label="Email" class="mb-3" />
        <!-- <MDBInput v-model="form.phone_number" label="Contact number" class="mb-3" />
        <MDBInput v-model="form.vehicle_number" label="Vehicle number" class="mb-3" /> -->
        <MDBBtn block color="primary" @click="updateProfile">Save Changes</MDBBtn>
      </MDBModalBody>
    </MDBModal>

    <MDBModal v-model="passwordOpen" centered>
      <MDBModalHeader><MDBModalTitle>🔐 Change Password</MDBModalTitle></MDBModalHeader>
      <MDBModalBody>
        <MDBInput type="password" v-model="form.oldPassword" label="Current Password" class="mb-3" />
        <MDBInput type="password" v-model="form.newPassword" label="New Password" class="mb-3" />
        <MDBBtn block color="dark" @click="changePassword">Change Password</MDBBtn>
      </MDBModalBody>
    </MDBModal>

    <MDBModal v-model="deleteOpen" centered>
      <MDBModalHeader><MDBModalTitle>⚠️ Confirm Deletion</MDBModalTitle></MDBModalHeader>
      <MDBModalBody>
        <p>Are you sure you want to delete your account?</p>
        <MDBBtn color="danger" @click="deleteAccount">Yes, Delete</MDBBtn>
        <MDBBtn color="secondary" @click="deleteOpen = false">Cancel</MDBBtn>
      </MDBModalBody>
    </MDBModal>

    <!-- Preferences Modal -->
    <MDBModal v-model="settingsOpen" centered>
      <MDBModalHeader>
        <MDBModalTitle>⚙️ Preferences</MDBModalTitle>
      </MDBModalHeader>
      <MDBModalBody>
        <!-- Theme -->
        <h6 class="mb-2">🎨 Theme</h6>
        <p>🌙 Dark Mode: <strong>{{ auth.isDark ? 'Enabled' : 'Disabled' }}</strong></p>
        <MDBBtn size="sm" color="dark" @click="auth.toggleTheme">Toggle Theme</MDBBtn>
        <!-- Notifications -->
        <h6 class="mt-4 mb-2">🔔 Notifications</h6>
        <MDBCheckbox v-model="prefs.notifications.enabled" label="Enable Notifications" />
        <MDBCheckbox v-model="prefs.notifications.onUpdates" label="Reservation Update Alerts" />
        <MDBInput v-model="prefs.notifications.dailyTime" label="Daily Summary Time (24h)" class="mt-2" />

        <!-- Time & Date -->
        <h6 class="mt-4 mb-2">⏰ Time & Date Format</h6>
        <select v-model="prefs.timeFormat" class="form-select mb-2">
          <option value="12">12-hour</option>
          <option value="24">24-hour</option>
        </select>
        <select v-model="prefs.dateFormat" class="form-select mb-2">
          <option value="DD-MM-YYYY">DD-MM-YYYY</option>
          <option value="MM-DD-YYYY">MM-DD-YYYY</option>
        </select>
       

       
        <!-- Session -->
        <h6 class="mt-4 mb-2">🔒 Session Settings</h6>
        <select v-model="prefs.session.autoLogout" class="form-select mb-2">
          <option value="15">15 minutes</option>
          <option value="30">30 minutes</option>
          <option value="60">1 hour</option>
        </select>
        <MDBCheckbox v-model="prefs.session.rememberMe" label="Stay Signed In" />

        <MDBBtn color="primary" block class="mt-4" @click="savePreferences">
          💾 Save Preferences
        </MDBBtn>
      </MDBModalBody>
    </MDBModal>
  </MDBNavbar>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useToast } from 'vue-toastification'
import { useRouter } from 'vue-router'


const route = useRoute()
const auth = useAuthStore()
const toast = useToast()
const router = useRouter()
// State
const showDropdown = ref(false)
const profileOpen = ref(false)
const updateOpen = ref(false)
const passwordOpen = ref(false)
const deleteOpen = ref(false)
const settingsOpen = ref(false)

// Profile form
const form = ref({
  full_name: '',
  username: '',
  email: '',
  oldPassword: '',
  newPassword: ''
})
const prefs = ref(JSON.parse(JSON.stringify(auth.preferences)))
// const form = ref({ full_name: '', username: '', email: '', phone_number: '', vehicle_number: '', oldPassword: '', newPassword: '' })

// 🔁 Utility
const refreshPage = () => window.location.reload()
const openSettingsModal = () => (settingsOpen.value = true)

// 🎯 Dropdown toggle
const toggleDropdown = () => (showDropdown.value = !showDropdown.value)
function handleClickOutside(event) {
  const dropdownEl = document.querySelector('.custom-dropdown')
  if (dropdownEl && !dropdownEl.contains(event.target) && !event.target.closest('.btn-icon')) {
    showDropdown.value = false
  }
}
// 📛 Display name formatter
const displayName = computed(() => {
  const name = auth.user?.full_name || ''
  const first = name.split(' ')[0]
  return first.charAt(0).toUpperCase() + first.slice(1).toLowerCase()
})

// 🧙‍♂️ Page title based on route
const pageTitle = computed(() => {
  const map = {
    '/admin': '🧙 Admin Dashboard',
    '/user': '🧙‍♀️ User Dashboard',
    '/user_info': '🧑‍💼 User Information',
    '/parking_lot': '🏟️ Parking Lot Management',
    '/reservations': '📅 Reservation Management',
    '/stat_page': '📊 Analytics',
    '/my_reservations': '📖 My Reservations',
    '/settings': '⚙️ Settings'
  }
  return map[route.path] || '✨ ParkNow'
})

// Modal Triggers
const openProfileModal = () => (profileOpen.value = true)

const openUpdateProfileModal = () => {
  form.value.full_name = auth.user?.full_name || ''
  form.value.username = auth.user?.username || ''
  form.value.email = auth.user?.email || ''
  // form.value.vehicle_number = auth.user?.vehicle_number || ''
  // form.value.phone_number = auth.user?.phone_number || ''
  updateOpen.value = true
}

const openChangePasswordModal = () => {
  form.value.oldPassword = ''
  form.value.newPassword = ''
  passwordOpen.value = true
}
const openDeleteModal = () => (deleteOpen.value = true)

// Save Profile Changes
const updateProfile = async () => {
  const payload = {
    full_name: form.value.full_name,
    username: form.value.username,
    email: form.value.email
  }

  const success = await auth.updateProfile(payload)
  console.log('Update result:', success)
  if (success) updateOpen.value = false
}

// const updateProfile = async () => {
//   console.log('Form data →', form.value)
//   const success = await auth.updateProfile({
//     full_name: form.value.full_name,
//     username: form.value.username,
//     email: form.value.email,
//     phone_number: form.value.phone_number,
//     vehicle_number: form.value.vehicle_number  
//   })
//   console.log('Update result:', success)
//   if (success) updateOpen.value = false
// }


// Save New Password
const changePassword = async () => {
  const success = await auth.changePassword({
    oldPassword: form.value.oldPassword,
    newPassword: form.value.newPassword
  })
  if (success) passwordOpen.value = false
}

// Delete Account
const deleteAccount = async () => {
  await auth.deleteAccount()
}
function handleLogout() {
  auth.logout()
  // toast.success('You have been logged out.')
  router.push('/') // redirect to login or landing
}
// function handleLogoutWrapper(event) {
//   event.stopPropagation()
//   if (!auth.isAuthenticated) return // ⛔ Don’t call logout if already logged out
//   handleLogout()
// }


// 💾 Save Preferences
function savePreferences() {
  auth.savePreferences(prefs.value)
  settingsOpen.value = false
}

// 🎨 Apply Preferences on Mount
onMounted(() => {
  document.addEventListener('click', handleClickOutside)

  const savedPrefs = auth.preferences
   // 🧠 Restore user from localStorage (if needed)
  if (!auth.user && localStorage.getItem('user')) {
    try {
      auth.user = JSON.parse(localStorage.getItem('user'))
    } catch (e) {
      console.error('Failed to parse user from localStorage')
    }
  }
  // 🌙 Apply dark mode
  if (auth.isDark) {
    document.body.classList.add('dark-mode')
  } else {
    document.body.classList.remove('dark-mode')
  }

  if (savedPrefs.accessibility?.highContrast) {
    document.body.classList.add('high-contrast')
  }

  document.documentElement.style.setProperty(
    '--font-size',
    savedPrefs.fontSize === 'small' ? '14px' :
    savedPrefs.fontSize === 'large' ? '18px' : '16px'
  )
})

// Cleanup
onBeforeUnmount(() => {
  document.removeEventListener('click', handleClickOutside)
})


</script>

<style scoped>
@import "@/assets/base/layout.css";
@import "@/assets/base/topbar.css";
@import "@/assets/base/magic.css";

.badge-dot {
  position: absolute;
  top: 3px;
  right: 3px;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  z-index: 10;
}

.navbar-title {
  font-size: 1.25rem;
}

.btn-icon {
  padding: 5px 10px;
}

.custom-dropdown {
  position: absolute;
  top: 100%;
  right: 0;
  min-width: 180px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
  padding: 5px 0;
  z-index: 999;
  animation: fadeIn 0.2s ease;
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.dropdown-item {
  padding: 10px 16px;
  font-size: 0.9rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  color: #333;
  cursor: pointer;
  transition: background 0.2s;
}

.dropdown-item:hover {
  background: #f2f2f2;
  color: #000;
}

.text-purple {
  color: #6f42c1;
}

.MDBCard {
  border-radius: 16px;
  background: linear-gradient(to bottom right, #fdfbfb, #ebedee);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.MDBCardBody i {
  color: #6f42c1;
}

body.high-contrast {
  background: #000 !important;
  color: #fff !important;
}

:root {
  --font-size: medium;
}
body {
  font-size: var(--font-size);
}

body.dark-mode {
  background-color: #121212;
  color: #f5f5f5;
}

body.dark-mode .navbar,
body.dark-mode .sidebar,
body.dark-mode .footer {
  background-color: #1f1f1f !important;
  color: #f5f5f5 !important;
}

body.dark-mode .card,
body.dark-mode .modal-content {
  background-color: #222 !important;
  color: #fff !important;
  border-color: #444;
}

body.dark-mode .btn,
body.dark-mode .form-control,
body.dark-mode .form-select {
  background-color: #333 !important;
  color: #f5f5f5 !important;
  border-color: #444 !important;
}

body.dark-mode .glow-text {
  color: #9efeff;
}


@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
