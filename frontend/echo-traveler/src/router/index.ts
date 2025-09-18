import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router'

const HomeView = () => import('../views/HomeView.vue')
const LoginView = () => import('../views/LoginView.vue')
const SignupView = () => import('../views/SignupView.vue')
const ProfileView = () => import('../views/ProfileView.vue')
const ItineraryView = () => import('../views/ItineraryView.vue')
const MapView = () => import('../views/MapView.vue')
const LocationsView = () => import('../views/LocationsView.vue')
const StoriesView = () => import('../views/StoriesView.vue')

const routes: RouteRecordRaw[] = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/signup', name: 'signup', component: SignupView },
  { path: '/profile', name: 'profile', component: ProfileView },
  { path: '/itineraries', name: 'itineraries', component: ItineraryView },
  { path: '/map', name: 'map', component: MapView },
  { path: '/locations', name: 'locations', component: LocationsView },
  { path: '/stories', name: 'stories', component: StoriesView },
]

export const router = createRouter({
  history: createWebHistory(),
  routes,
})
export default router
