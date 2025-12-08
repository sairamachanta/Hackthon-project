<template>
  <div class="group bg-white rounded-2xl shadow-sm hover:shadow-xl transition-all duration-300 border border-gray-100 overflow-hidden flex flex-col h-full transform hover:-translate-y-1">
    <!-- Image Container with Overlay -->
    <div class="relative h-56 overflow-hidden">
      <div class="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent z-10"></div>
      <img :src="hospital.image" :alt="hospital.name" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
      
      <!-- Badges on Image -->
      <div class="absolute top-4 left-4 z-20">
         <span class="inline-block bg-white/90 backdrop-blur-sm text-indigo-700 text-xs font-bold px-3 py-1.5 rounded-full shadow-sm">
            {{ hospital.specialty }}
         </span>
      </div>
      
      <div class="absolute bottom-4 left-4 right-4 z-20 flex justify-between items-end">
         <div class="text-white">
            <h3 class="text-lg font-bold leading-tight mb-1 group-hover:text-indigo-200 transition-colors">{{ hospital.name }}</h3>
            <p class="text-xs text-gray-200 flex items-center">
                <svg class="w-3 h-3 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
                {{ hospital.city }}
            </p>
         </div>
         <div class="flex flex-col items-end">
            <div class="flex items-center bg-yellow-400 text-yellow-900 px-2 py-1 rounded text-xs font-bold shadow-sm mb-1">
                <span>★ {{ hospital.rating }}</span>
            </div>
         </div>
      </div>
    </div>

    <!-- Content -->
    <div class="p-6 flex-1 flex flex-col">
      <p class="text-gray-600 text-sm line-clamp-3 mb-6 flex-1 leading-relaxed">{{ hospital.description }}</p>
      
      <div class="mt-auto border-t border-gray-100 pt-5">
        <div class="flex justify-between items-end mb-5">
           <div>
               <span class="text-xs text-gray-400 font-medium uppercase tracking-wider block mb-1">Est. Cost</span>
               <span class="text-xl font-bold text-gray-900">{{ hospital.costEstimate }}</span>
           </div>
        </div>
        
        <router-link 
          :to="`/hospitals/${hospital.id}`"
          class="block w-full text-center bg-gray-900 hover:bg-gray-800 text-white font-bold py-3 px-4 rounded-xl transition-all shadow-md hover:shadow-lg flex items-center justify-center group-hover:bg-indigo-600"
        >
          <span>View Hospital Details</span>
          <svg class="w-4 h-4 ml-2 transition-transform group-hover:translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"></path></svg>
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
