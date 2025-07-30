<template>
  <footer class="footer-wrapper d-flex flex-column text-center text-lg-start text-white">
    <div class="footer-top d-flex flex-column flex-md-row justify-content-between align-items-center px-4 py-3">
      
      <!-- Left: Branding -->
      <div class="footer-brand mb-2 mb-md-0">
        <i class="fas fa-hat-wizard me-2 glow-icon"></i>
        <strong class="footer-title">ParkNow</strong>
        <span class="footer-sub">— A Magical Parking Experience</span>
      </div>

      <!-- Center: Version -->
      <div class="footer-version text-gold mb-2 mb-md-0">
        🪄 ParkNow © {{ new Date().getFullYear() }} | Built with 💖 by Sakshi 
      </div>

      <!-- Right: Social / Help -->
      <div class="footer-links d-flex gap-3">
        <a href="https://github.com/your-repo" target="_blank" class="glow-hover">
          <i class="fab fa-github"></i>
        </a>
        <a href="mailto:support@parknow.com" class="glow-hover">
          <i class="fas fa-envelope"></i>
        </a>
        <a href="#" class="glow-hover">
          <i class="fab fa-twitter"></i>
        </a>
        <a href="#" class="glow-hover">
          <i class="fab fa-instagram"></i>
        </a>
         <a href="#" class="glow-hover">
          <i class="fab fa-linkedin"></i>
        </a>
      </div>
    </div>
  </footer>
</template>

<script setup>
</script>

<style scoped>
.footer-wrapper {
  width: 100%;
  background-color: #1f1f1f;
  color: white;
  border-top: 1px solid gold;
  box-shadow: 0 -2px 5px rgba(255, 215, 0, 0.3);
  padding: 1rem 2rem;
}


.footer-top {
  width: 100%;
  max-width: 100vw;
  padding-left: 2rem;
  padding-right: 2rem;
}

.footer-title {
  font-size: 1.3rem;
  color: gold;
  text-shadow: 0 0 4px rgba(255, 215, 0, 0.7);
}

.footer-sub {
  font-size: 0.9rem;
  color: #ccc;
}

.footer-version {
  font-size: 0.9rem;
  color: gold;
}

.footer-links i {
  font-size: 1.3rem;
  color: #ccc;
  transition: 0.3s ease;
}

.glow-hover i:hover {
  color: gold;
  text-shadow: 0 0 6px rgba(255, 215, 0, 1);
}

@media (max-width: 768px) {
  .footer-top {
    flex-direction: column;
    text-align: center;
    gap: 10px;
  }
}
</style>
