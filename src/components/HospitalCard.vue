<template>
  <div class="bg-white rounded-xl shadow-sm hover:shadow-md transition-shadow border border-gray-200 overflow-hidden flex flex-col h-full">
    <div class="h-48 overflow-hidden">
      <img :src="hospital.image" :alt="hospital.name" class="w-full h-full object-cover">
    </div>
    <div class="p-5 flex-1 flex flex-col">
      <div class="flex justify-between items-start mb-2">
        <div>
          <h3 class="text-xl font-bold text-gray-900">{{ hospital.name }}</h3>
          <p class="text-sm text-gray-500">{{ hospital.city }}</p>
        </div>
        <div class="flex items-center bg-yellow-100 px-2 py-1 rounded text-yellow-700 text-xs font-bold">
          <span>★ {{ hospital.rating }}</span>
        </div>
      </div>
      
      <div class="mb-4">
        <span class="inline-block bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded-full mr-2">{{ hospital.specialty }}</span>
      </div>
      
      <p class="text-gray-600 text-sm line-clamp-3 mb-4 flex-1">{{ hospital.description }}</p>
      
      <div class="mt-auto border-t pt-4">
        <div class="flex justify-between items-center mb-4">
           <span class="text-xs text-gray-500">Est. Cost</span>
           <span class="text-lg font-bold text-gray-900">{{ hospital.costEstimate }}</span>
        </div>
        
        <router-link 
          :to="`/hospitals/${hospital.id}`"
          class="block w-full text-center bg-slate-900 hover:bg-slate-800 text-white font-medium py-2 px-4 rounded-lg transition-colors"
        >
          View Details
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  hospital: {
    type: Object,
    required: true
  }
})
</script>
