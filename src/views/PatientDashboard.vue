<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <div>
        <h1 class="text-3xl font-bold text-gray-900">Patient Report Analysis</h1>
        <p class="text-gray-500">Welcome back, {{ patientStore.patientProfile.name }}</p>
      </div>
      <div class="bg-indigo-50 text-indigo-700 px-4 py-2 rounded-lg font-medium border border-indigo-100">
        Current Stage: <span class="font-bold">Analysis & Planning</span>
      </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="md:col-span-2 space-y-6">
        <UploadReport />
        
        <!-- AI Analysis Section -->
        <!-- AI Analysis is now handled within UploadReport component -->
      </div>
      
      <div class="space-y-6">
        <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
            <h2 class="text-xl font-bold mb-4 text-gray-800">Your Journey</h2>
            <TimelineJourney />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { usePatientStore } from '../stores/patient'

import UploadReport from '../components/UploadReport.vue'
import TimelineJourney from '../components/TimelineJourney.vue'

const patientStore = usePatientStore()
</script>
