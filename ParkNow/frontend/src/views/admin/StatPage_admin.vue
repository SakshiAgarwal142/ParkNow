
<template>
  <MDBContainer class="mt-4">
    <h2 class="text-center mb-4">📊 Parking Analytics Dashboard</h2>

    <MDBRow class="g-4">
      <!-- Stat Cards -->
      <MDBCol md="4" v-for="card in statCards" :key="card.label">
        <MDBCard class="text-center shadow-3 hover-shadow" style="border-left: 6px solid #2196f3;">
          <MDBCardBody>
            <h5 class="text-muted">{{ card.label }}</h5>
            <h3 class="fw-bold">{{ card.value }}</h3>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

    <!-- Charts -->
    <MDBRow class="mt-5">
      <MDBCol md="6">
        <canvas ref="pieChart" />
      </MDBCol>
      <MDBCol md="6">
        <canvas ref="barChart" />
      </MDBCol>
    </MDBRow>

    <MDBRow class="mt-4">
      <MDBCol md="12">
        <canvas ref="lineChart" />
      </MDBCol>
    </MDBRow>
  </MDBContainer>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { MDBContainer, MDBRow, MDBCol, MDBCard, MDBCardBody } from 'mdb-vue-ui-kit'
import { Chart, registerables } from 'chart.js'
import api from '@/services/api'

Chart.register(...registerables)

const pieChart = ref(null)
const barChart = ref(null)
const lineChart = ref(null)

const statCards = ref([
  { label: 'Total Reservations', value: '—' },
  { label: 'Total Revenue (₹)', value: '—' },
  { label: 'Active Users', value: '—' }
])

onMounted(async () => {
  const token = localStorage.getItem('access_token')
  const headers = { Authorization: `Bearer ${token}` }

  try {
    const res = await api.get('/stat_page/admin', { headers })
    const { total_reservations, total_revenue, active_users } = res.data

    statCards.value = [
      { label: 'Total Reservations', value: total_reservations },
      { label: 'Total Revenue (₹)', value: total_revenue },
      { label: 'Active Users', value: active_users }
    ]

    drawPieChart(res.data.spot_status)
    drawBarChart(res.data.top_locations)
    drawLineChart(res.data.monthly_reservations)

  } catch (err) {
    console.error('Failed to load analytics:', err)
  }
})

function drawPieChart(data) {
  new Chart(pieChart.value, {
    type: 'doughnut',
    data: {
      labels: ['Occupied', 'Available'],
      datasets: [{
        label: 'Spot Status',
        data: [data.occupied, data.available],
        backgroundColor: ['#f44336', '#4caf50']
      }]
    },
    options: { responsive: true }
  })
}

function drawBarChart(data) {
  new Chart(barChart.value, {
    type: 'bar',
    data: {
      labels: data.map(d => d.location),
      datasets: [{
        label: 'Reservations',
        data: data.map(d => d.count),
        backgroundColor: '#2196f3'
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
        label: 'Monthly Reservations',
        data: data.map(d => d.count),
        borderColor: '#673ab7',
        fill: true,
        tension: 0.4
      }]
    },
    options: { responsive: true }
  })
}
</script>

<style scoped>
canvas {
  max-width: 100%;
  background: #fff;
  border-radius: 12px;
  padding: 12px;
}
</style>