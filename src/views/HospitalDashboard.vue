<template>
  <div class="space-y-6">
    <div class="flex flex-col md:flex-row justify-between items-center gap-4">
        <h1 class="text-3xl font-bold text-gray-900">Find a Hospital</h1>
        
        <div class="flex gap-2 w-full md:w-auto overflow-x-auto pb-2 md:pb-0">
            <select class="border p-2 rounded-lg bg-white">
                <option>All Specialties</option>
                <option>Cardiology</option>
                <option>Orthopedics</option>
                <option>Oncology</option>
            </select>
             <select class="border p-2 rounded-lg bg-white">
                <option>All Countries</option>
                <option>India</option>
                <option>Thailand</option>
                <option>Singapore</option>
            </select>
            <select class="border p-2 rounded-lg bg-white">
                <option>Budget</option>
                <option>Low</option>
                <option>Medium</option>
                <option>High</option>
            </select>
        </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <HospitalCard 
        v-for="hospital in treatmentStore.hospitals" 
        :key="hospital.id" 
        :hospital="hospital" 
      />
    </div>
  </div>
</template>

<script setup>
import { useTreatmentStore } from '../stores/treatment'
import HospitalCard from '../components/HospitalCard.vue'

const treatmentStore = useTreatmentStore()
</script>
