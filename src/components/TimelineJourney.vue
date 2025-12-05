<template>
  <div class="relative">
    <div class="absolute left-4 top-0 bottom-0 w-0.5 bg-gray-200"></div>
    <div class="space-y-8">
      <div v-for="(step, index) in steps" :key="index" class="relative flex items-start pl-10 group">
        <div 
            class="absolute left-0 w-8 h-8 rounded-full border-2 flex items-center justify-center bg-white z-10 transition-colors"
            :class="step.completed ? 'border-green-500 text-green-500' : 'border-gray-300 text-gray-400'"
        >
            <span v-if="step.completed">✓</span>
            <span v-else>{{ index + 1 }}</span>
        </div>
        
        <div class="flex-1 bg-white p-4 rounded-lg border border-gray-100 shadow-sm hover:shadow-md transition-shadow cursor-pointer">
          <div class="flex justify-between items-center mb-1">
             <h4 class="font-bold text-gray-900">{{ step.title }}</h4>
             <span class="text-xs text-gray-400">{{ step.date }}</span>
          </div>
          <p class="text-sm text-gray-600">{{ step.description }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const steps = ref([
  { title: 'Upload Medical Records', description: 'Records analyzed by AI', date: 'Oct 24', completed: true },
  { title: 'Consultation', description: 'Video call with Dr. Strange', date: 'Oct 26', completed: true },
  { title: 'Travel Booking', description: 'Flight and Hotel confirmed', date: 'Nov 01', completed: false },
  { title: 'Treatment', description: 'Scheduled surgery at Apollo Hospital', date: 'Nov 15', completed: false },
  { title: 'Recovery', description: 'Post-op care and follow-up', date: 'Nov 20', completed: false }
])
</script>
