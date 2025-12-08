import { createRouter, createWebHistory } from 'vue-router'

import PatientDashboard from '../views/PatientDashboard.vue'
import TravelPlanner from '../views/TravelPlanner.vue'
import HospitalDashboard from '../views/HospitalDashboard.vue'
import HospitalDetail from '../views/HospitalDetail.vue'
import RecoveryDashboard from '../views/RecoveryDashboard.vue'
import GlobalAssistant from '../views/GlobalAssistant.vue'
import ServicesDirectory from '../views/ServicesDirectory.vue'

const routes = [
    { path: '/', redirect: '/dashboard' },
    { path: '/dashboard', component: PatientDashboard, name: 'Dashboard' },
    { path: '/travel-planner', component: TravelPlanner, name: 'TravelPlanner' },
    { path: '/hospitals', component: HospitalDashboard, name: 'Hospitals' },
    { path: '/hospitals/:id', component: HospitalDetail, name: 'HospitalDetail' },
    { path: '/recovery', component: RecoveryDashboard, name: 'Recovery' },
    { path: '/assistant', component: GlobalAssistant, name: 'Assistant' },
    { path: '/services', component: ServicesDirectory, name: 'Services' },
    { path: '/treatment/:name', component: () => import('../views/TreatmentDetail.vue'), name: 'TreatmentDetail' }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router
