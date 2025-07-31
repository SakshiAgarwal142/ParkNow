<template>
  <MDBContainer class="stat-dashboard mt-5">
    <!-- Header -->
    <div class="text-center mb-5">
      <h1 class="fw-bold display-5 text-glow">
        🚗 Your Parking Insights
      </h1>
      <p class="text-muted">A visual dashboard of your parking journey, habits, and smart decisions.</p>
    </div>

    <!-- Stat Cards -->
    <MDBRow class="g-4">
      <MDBCol md="4" v-for="card in statCards" :key="card.label">
        <MDBCard class="text-center stat-card shadow-sm">
          <MDBCardBody>
            <h6 class="text-uppercase text-muted small">
              <i :class="card.icon" class="me-2 text-glow" />{{ card.label }}
            </h6>
            <h3 class="stat-value">{{ card.value }}</h3>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

    <!-- Reservation Status Section -->
    <div class="mt-5">
      <h4 class="section-title">
        <i class="fas fa-chart-pie text-glow" /> Reservation Status
      </h4>
      <MDBRow class="mt-3">
        <MDBCol md="6"><canvas ref="pieChart" /></MDBCol>
        <MDBCol md="6"><canvas ref="lineChart" /></MDBCol>
      </MDBRow>
    </div>

    <!-- Duration & Payment Trends -->
    <div class="mt-5">
      <h4 class="section-title">
        <i class="fas fa-clock text-glow" /> Duration & <i class="fas fa-credit-card ms-2 text-glow" /> Payment Trends
      </h4>
      <MDBRow class="mt-3">
        <MDBCol md="6"><canvas ref="durationChart" /></MDBCol>
        <MDBCol md="6"><canvas ref="paymentTrendChart" /></MDBCol>
      </MDBRow>
    </div>

    <!-- Top Locations & Cost -->
    <div class="mt-5">
      <h4 class="section-title">
        <i class="fas fa-map-marker-alt text-glow" /> Top Locations & 
        <i class="fas fa-coins ms-2 text-glow" /> Cost Distribution
      </h4>
      <MDBRow class="mt-3">
        <MDBCol md="6"><canvas ref="topLocationsChart" /></MDBCol>
        <MDBCol md="6"><canvas ref="costDistributionChart" /></MDBCol>
      </MDBRow>
    </div>
  </MDBContainer>
</template>



<script setup>
import { ref, onMounted } from 'vue'
import { MDBContainer, MDBRow, MDBCol, MDBCard, MDBCardBody } from 'mdb-vue-ui-kit'
import { Chart, registerables } from 'chart.js'
import api from '@/services/api'

Chart.register(...registerables)

// Refs for all charts
const pieChart = ref(null)
const lineChart = ref(null)
const durationChart = ref(null)
const paymentTrendChart = ref(null)
const topLocationsChart = ref(null)
const costDistributionChart = ref(null)

// Stat Cards
const statCards = ref([
  { label: 'Your Total Reservations', value: '—' },
  { label: 'Total Amount Paid (₹)', value: '—' },
  { label: 'Active Spots Used', value: '—' }
])

// Fetch and draw data on mount
onMounted(async () => {
  const token = localStorage.getItem('access_token')
  const headers = { Authorization: `Bearer ${token}` }

  try {
    const res = await api.get('/stat_page/user', { headers })
    const {
      total_reservations,
      total_payment,
      active_spots_used,
      status_distribution,
      monthly_trend,
      duration_data,
      payment_trend,
      top_locations,
      cost_distribution
    } = res.data

    // Set stat cards
    statCards.value = [
      { label: 'Your Total Reservations', value: total_reservations },
      { label: 'Total Amount Paid (₹)', value: total_payment },
      { label: 'Active Spots Used', value: active_spots_used }
    ]

    // Draw all charts
    drawPieChart(status_distribution)
    if (monthly_trend.length > 0) drawLineChart(monthly_trend)
    if (duration_data.length > 0) drawDurationChart(duration_data)
    if (payment_trend.length > 0) drawPaymentTrendChart(payment_trend)
    if (top_locations.length > 0) drawTopLocationsChart(top_locations)
    if (cost_distribution.length > 0) drawCostDistributionChart(cost_distribution)


  } catch (err) {
    console.error('Failed to load user analytics:', err)
  }
})

// Chart Functions
function drawPieChart(data) {
  new Chart(pieChart.value, {
    type: 'pie',
    data: {
      labels: ['Active', 'Completed', 'Cancelled'],
      datasets: [{
        label: 'Reservation Status',
        data: [data.active, data.completed, data.cancelled],
        backgroundColor: ['#2196f3', '#4caf50', '#f44336']
      }]
    },
    options: { responsive: true }
  })
}

function drawLineChart(data) {
  new Chart(lineChart.value, {
    type: 'line',
    data: {
      labels: data.map(d => d.month),
      datasets: [{
        label: 'Reservations Over Time',
        data: data.map(d => d.count),
        borderColor: '#673ab7',
        fill: true,
        tension: 0.4
      }]
    },
    options: { responsive: true }
  })
}

function drawDurationChart(data) {
  new Chart(durationChart.value, {
    type: 'bar',
    data: {
      labels: data.map(d => d.date),
      datasets: [{
        label: 'Duration (min)',
        data: data.map(d => d.duration),
        backgroundColor: '#009688'
      }]
    },
    options: {
      responsive: true,
      scales: {
        y: { beginAtZero: true }
      }
    }
  })
}

function drawPaymentTrendChart(data) {
  new Chart(paymentTrendChart.value, {
    type: 'bar',
    data: {
      labels: data.map(d => d.month),
      datasets: [
        {
          label: 'Paid',
          data: data.map(d => d.paid),
          backgroundColor: '#4caf50'
        },
        {
          label: 'Unpaid',
          data: data.map(d => d.unpaid),
          backgroundColor: '#f44336'
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        title: { display: true, text: 'Monthly Payment Status' }
      },
      scales: {
        x: { stacked: true },
        y: { stacked: true, beginAtZero: true }
      }
    }
  })
}

function drawTopLocationsChart(data) {
  new Chart(topLocationsChart.value, {
    type: 'bar',
    data: {
      labels: data.map(d => d.location),
      datasets: [{
        label: 'Reservation Count',
        data: data.map(d => d.count),
        backgroundColor: '#3f51b5'
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true
    }
  })
}

function drawCostDistributionChart(data) {
  new Chart(costDistributionChart.value, {
    type: 'doughnut',
    data: {
      labels: data.map(d => d.lot),
      datasets: [{
        label: 'Cost (₹)',
        data: data.map(d => d.cost),
        backgroundColor: ['#ff9800', '#03a9f4', '#8bc34a']
      }]
    },
    options: {
      responsive: true,
      plugins: {
        title: { display: true, text: 'Cost Distribution by Lot' }
      }
    }
  })
}
</script>

<style scoped>
@import "@/assets/user/stats.css";

</style>

