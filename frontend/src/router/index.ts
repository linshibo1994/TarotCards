import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import SpreadSelect from '../views/SpreadSelect.vue'
import Reading from '../views/Reading.vue'
import Result from '../views/Result.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: Home
    },
    {
      path: '/select',
      name: 'select',
      component: SpreadSelect
    },
    {
      path: '/reading',
      name: 'reading',
      component: Reading
    },
    {
      path: '/result',
      name: 'result',
      component: Result
    }
  ]
})

export default router