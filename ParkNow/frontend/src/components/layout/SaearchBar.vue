<template>
  <div class="searchbar-wrapper parchment-glow magic-float">
    <MDBInput
      v-model="query"
      label="🔍 Search..."
      class="search-input"
      @input="handleSearch"
    >
      <template #append>
        <MDBDropdown>
          <MDBDropdownToggle color="light" size="sm" class="filter-btn">
            <i class="fas fa-filter me-2"></i> Filter
          </MDBDropdownToggle>
          <MDBDropdownMenu>
            <MDBDropdownItem
              v-for="filter in filterOptions"
              :key="filter.value"
              @click="selectedFilter = filter.value"
            >
              <i :class="['fas', filter.icon, 'me-2']" />
              {{ filter.label }}
            </MDBDropdownItem>
          </MDBDropdownMenu>
        </MDBDropdown>
      </template>
    </MDBInput>

    <div v-if="query" class="suggestions parchment-suggestions">
      <div
        class="suggestion"
        v-for="item in suggestions"
        :key="item"
        @click="selectSuggestion(item)"
      >
        <i class="fas fa-magic me-2 text-gold"></i> {{ item }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { MDBInput, MDBDropdown, MDBDropdownToggle, MDBDropdownMenu, MDBDropdownItem } from 'mdb-vue-ui-kit'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const query = ref('')
const selectedFilter = ref('')
const suggestions = ref([])

const filterOptions = computed(() => {
  return auth.role === 'admin'
    ? [
        { label: 'Lot Name', value: 'lot_name', icon: 'fa-warehouse' },
        { label: 'Spot ID', value: 'spot_id', icon: 'fa-parking' },
        { label: 'User', value: 'user', icon: 'fa-user' },
        { label: 'Vehicle No.', value: 'vehicle', icon: 'fa-car' }
      ]
    : [
        { label: 'Location', value: 'location', icon: 'fa-map-marker-alt' },
        { label: 'Booking Date', value: 'date', icon: 'fa-calendar' },
        { label: 'Status', value: 'status', icon: 'fa-clipboard-check' }
      ]
})

const handleSearch = () => {
  // ✨ Replace with live suggestions logic (API / fuzzy match)
  suggestions.value = ['Magical Lot 1', 'Chamber of Parkers', 'Platform 9¾'].filter(item =>
    item.toLowerCase().includes(query.value.toLowerCase())
  )
}

const selectSuggestion = (item) => {
  query.value = item
  suggestions.value = []
}
</script>

<style scoped>
.searchbar-wrapper {
  width: 60%;
  margin: 16px auto;
  position: relative;
  z-index: 999;
}

.search-input {
  background-color: #fff8dc;
  border-radius: 8px;
  padding-right: 50px;
  box-shadow: 0 2px 12px rgba(218, 165, 32, 0.4);
  font-family: 'Cinzel Decorative', cursive;
}

.parchment-glow {
  background-image: url('@/assets/parchment.jpg');
  background-size: cover;
  background-repeat: no-repeat;
  border: 2px solid gold;
  box-shadow: 0 0 12px rgba(255, 215, 0, 0.7);
}

.filter-btn {
  border-radius: 6px;
  font-size: 0.8rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.suggestions {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: #fdf3d0;
  border: 1px solid gold;
  border-top: none;
  z-index: 1000;
  max-height: 200px;
  overflow-y: auto;
  font-family: 'Poppins', sans-serif;
}

.suggestion {
  padding: 10px;
  cursor: pointer;
  transition: background 0.2s;
}

.suggestion:hover {
  background: #ffe98a;
  color: #000;
}

.text-gold {
  color: gold;
}

.magic-float {
  animation: float-pulse 4s ease-in-out infinite;
}

@keyframes float-pulse {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-3px); }
}
</style>
