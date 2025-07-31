<template>
  <section class="admin-dashboard py-5 px-4">
    <!-- Welcome Section -->
    <MDBRow class="mb-4">
      <MDBCol>
        <div class="welcome-box text-center p-4">
          <h2 class="text-glow">✨ Welcome, Admin!</h2>
          <p class="lead">Here's your quick magical overview of ParkNow system ✨</p>
          <hr />
          <p class="small text-muted">Navigate to manage users, lots, reservations, and monitor analytics at a glance.</p>
        </div>
      </MDBCol>
    </MDBRow>

    <!-- Quick Action Cards -->
    <MDBRow class="gy-4">
      <!-- User Info -->
      <MDBCol md="6" xl="3">
        <MDBCard class="gold-card h-100">
          <MDBCardBody>
            <MDBIcon icon="users" class="me-2 text-warning fs-3" />
            <h5 class="card-title text-glow">Manage Users</h5>
            <p class="card-text">View and manage all registered users of the platform.</p>
            <MDBBtn color="warning" @click="goTo('/user_info')" outline>Go</MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>

      <!-- Parking Lots -->
      <MDBCol md="6" xl="3">
        <MDBCard class="gold-card h-100">
          <MDBCardBody>
            <MDBIcon icon="warehouse" class="me-2 text-warning fs-3" />
            <h5 class="card-title text-glow">Parking Lots</h5>
            <p class="card-text">Add, edit, or remove parking lots and spaces.</p>
            <MDBBtn color="warning" @click="goTo('/parking_lot')" outline>Go</MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>

      <!-- Reservations -->
      <MDBCol md="6" xl="3">
        <MDBCard class="gold-card h-100">
          <MDBCardBody>
            <MDBIcon icon="calendar-check" class="me-2 text-warning fs-3" />
            <h5 class="card-title text-glow">All Reservations</h5>
            <p class="card-text">Monitor every reservation made in the system.</p>
            <MDBBtn color="warning" @click="goTo('/all_reservations')" outline>Go</MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>

      <!-- Analytics -->
      <MDBCol md="6" xl="3">
        <MDBCard class="gold-card h-100">
          <MDBCardBody>
            <MDBIcon icon="chart-bar" class="me-2 text-warning fs-3" />
            <h5 class="card-title text-glow">View Analytics</h5>
            <p class="card-text">Check system usage, trends and parking stats.</p>
            <MDBBtn color="warning" @click="goTo('/stat_page/admin')" outline>Go</MDBBtn>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

  <!-- CHART SECTION -->
  <MDBRow class="mt-5 gx-4 gy-4">
    <!-- System Overview Chart -->
    <MDBCol md="12" lg="4">
      <div class="chart-box p-3">
        <h5 class="text-glow mb-3 text-center"><MDBIcon icon="chart-pie" class="me-2" />System Overview</h5>
        <canvas id="chart-system-overview" height="200"></canvas>
      </div>
    </MDBCol>

    <!-- User Engagement Chart -->
    <MDBCol md="12" lg="4">
      <div class="chart-box p-3">
        <h5 class="text-glow mb-3 text-center"><MDBIcon icon="user" class="me-2" />User Engagement</h5>
        <canvas id="chart-user-engagement" height="200"></canvas>
      </div>
    </MDBCol>

    <!-- Reservation Trend Chart -->
    <MDBCol md="12" lg="4">
      <div class="chart-box p-3">
        <h5 class="text-glow mb-3 text-center"><MDBIcon icon="chart-line" class="me-2" />Reservations Trend</h5>
        <canvas id="chart-reservation-trend" height="200"></canvas>
      </div>
    </MDBCol>
  </MDBRow>
  </section>
</template>

<script setup>
import { onMounted } from 'vue'
import Chart from 'chart.js/auto'
import { useRouter } from 'vue-router'


const router = useRouter()

function goTo(path) {
  router.push(path)
}

onMounted(() => {
  // Doughnut Chart - System Overview
  const systemOverviewCtx = document.getElementById('chart-system-overview')
  if (systemOverviewCtx) {
    new Chart(systemOverviewCtx, {
      type: 'doughnut',
      data: {
        labels: ['Active Users', 'Reservations', 'Lots', 'Spots'],
        datasets: [{
          label: 'System Stats',
          data: [23, 58, 5, 100],
          backgroundColor: ['#f39c12', '#e67e22', '#f1c40f', '#d35400'],
          hoverOffset: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'bottom', labels: { color: '#fff' } }
        }
      }
    })
  }

  // Bar Chart - User Engagement
  const userEngagementCtx = document.getElementById('chart-user-engagement')
  if (userEngagementCtx) {
    new Chart(userEngagementCtx, {
      type: 'bar',
      data: {
        labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
        datasets: [{
          label: 'Daily Active Users',
          data: [12, 19, 3, 5, 2],
          backgroundColor: '#f39c12'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          y: {
            beginAtZero: true,
            ticks: { color: '#fff' }
          },
          x: {
            ticks: { color: '#fff' }
          }
        },
        plugins: {
          legend: { labels: { color: '#fff' } }
        }
      }
    })
  }

  // Line Chart - Reservation Trends
  const reservationTrendCtx = document.getElementById('chart-reservation-trend')
  if (reservationTrendCtx) {
    new Chart(reservationTrendCtx, {
      type: 'line',
      data: {
        labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
        datasets: [{
          label: 'Reservations',
          data: [10, 20, 15, 30],
          borderColor: '#f1c40f',
          backgroundColor: '#f1c40f44',
          tension: 0.3
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          y: {
            beginAtZero: true,
            ticks: { color: '#fff' }
          },
          x: {
            ticks: { color: '#fff' }
          }
        },
        plugins: {
          legend: { labels: { color: '#fff' } }
        }
      }
    })
  }
})
</script>


<style scoped>
@import "@/assets/admin/dashboard.css";
</style>

