import './assets/main.css'

// import 'bootstrap/dist/css/bootstrap.min.css'
// import 'bootstrap/dist/js/bootstrap.bundle.min.js'

import 'mdb-vue-ui-kit/css/mdb.min.css'
import * as mdb from 'mdb-vue-ui-kit'
import '@fortawesome/fontawesome-free/css/all.min.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router/index'
import Toast, { POSITION } from 'vue-toastification'

import 'vue-toastification/dist/index.css'

const app = createApp(App)
const pinia = createPinia()


app.use(pinia)
app.use(router) 
app.use(Toast, {
  position: POSITION.TOP_RIGHT,
  timeout: 2000,
  closeOnClick: true,
  pauseOnHover: true,
})

for (const [key, component] of Object.entries(mdb)) {
  app.component(key, component)
}
app.mount('#app')

