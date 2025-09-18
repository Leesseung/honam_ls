<template>
  <section style="padding:16px;">
    <h2>장소</h2>
    <ul>
      <li v-for="loc in locations" :key="loc.id">{{ loc.name }} ({{ loc.category }})</li>
    </ul>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import api from '../services/api'

interface LocationItem { id: number; name: string; category: string }
const locations = ref<LocationItem[]>([])

onMounted(async () => {
  const { data } = await api.get('/api/locations/')
  locations.value = data
})
</script> 