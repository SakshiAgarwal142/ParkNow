<template>
  <footer class="footer-wrapper text-white">
    <div class="footer-top d-flex flex-column flex-md-row justify-content-between align-items-center px-4 py-3">

      <!-- Left: Branding -->
      <div class="footer-brand mb-2 mb-md-0 d-flex align-items-center gap-2">
        <i class="fas fa-hat-wizard footer-icon spell-icon"></i>
        <div>
          <div class="footer-title">ParkNow</div>
          <div class="footer-sub">A Magical Parking Experience</div>
        </div>
      </div>

      <!-- Center: Version -->
      <div class="footer-version mb-2 mb-md-0 text-center text-gold">
        🪄 {{ new Date().getFullYear() }} | Built with 💖 by Sakshi
      </div>

      <!-- Right: Social Icons -->
      <div class="footer-links d-flex gap-4 justify-content-center align-items-center">
        <a href="https://github.com/your-repo" target="_blank" class="footer-icon-link" aria-label="GitHub">
          <i class="fab fa-github motion-icon"></i>
        </a>
        <a href="mailto:support@parknow.com" class="footer-icon-link" aria-label="Email">
          <i class="fas fa-envelope motion-icon"></i>
        </a>
        <a href="#" class="footer-icon-link" aria-label="Twitter">
          <i class="fab fa-twitter motion-icon"></i>
        </a>
        <a href="#" class="footer-icon-link" aria-label="Instagram">
          <i class="fab fa-instagram motion-icon"></i>
        </a>
        <a href="#" class="footer-icon-link" aria-label="LinkedIn">
          <i class="fab fa-linkedin motion-icon"></i>
        </a>
      </div>

    </div>
  </footer>
</template>

<script setup>
</script>

<style scoped>
@import "@/assets/base/footer.css";
</style>
