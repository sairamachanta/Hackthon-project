<template>
  <div v-if="hospital" class="space-y-6">
    <div class="relative h-64 rounded-xl overflow-hidden shadow-sm">
        <img :src="hospital.image" class="w-full h-full object-cover">
        <div class="absolute inset-0 bg-gradient-to-t from-black/70 to-transparent flex items-end">
            <div class="p-8 text-white">
                <h1 class="text-4xl font-bold mb-2">{{ hospital.name }}</h1>
                <p class="text-lg opacity-90">{{ hospital.city }} • {{ hospital.specialty }}</p>
            </div>
        </div>
    </div>
    
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="md:col-span-2 space-y-6">
             <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
                <h2 class="text-xl font-bold mb-4 text-gray-800">About the Hospital</h2>
                <p class="text-gray-600 leading-relaxed">{{ hospital.description }}</p>
                <div class="mt-6 flex flex-wrap gap-2">
                    <span class="bg-gray-100 text-gray-700 px-3 py-1 rounded-full text-sm">JCI Accredited</span>
                    <span class="bg-gray-100 text-gray-700 px-3 py-1 rounded-full text-sm">24/7 Emergency</span>
                    <span class="bg-gray-100 text-gray-700 px-3 py-1 rounded-full text-sm">International Patient Center</span>
                </div>
             </div>
             
             <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
                <h2 class="text-xl font-bold mb-4 text-gray-800">Top Doctors</h2>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div class="flex items-center p-3 border rounded-lg bg-gray-50">
                        <div class="w-12 h-12 rounded-full bg-gray-300 mr-3"></div>
                        <div>
                            <p class="font-bold text-gray-900">Dr. A. Smith</p>
                            <p class="text-xs text-gray-500">Chief Surgeon</p>
                        </div>
                    </div>
                     <div class="flex items-center p-3 border rounded-lg bg-gray-50">
                        <div class="w-12 h-12 rounded-full bg-gray-300 mr-3"></div>
                        <div>
                            <p class="font-bold text-gray-900">Dr. B. Jones</p>
                            <p class="text-xs text-gray-500">Senior Consultant</p>
                        </div>
                    </div>
                </div>
             </div>
        </div>
        
        <div class="space-y-6">
             <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100 sticky top-4">
                <div class="mb-6">
                    <span class="text-sm text-gray-500 block mb-1">Estimated Cost</span>
                    <span class="text-3xl font-bold text-indigo-600">{{ hospital.costEstimate }}</span>
                </div>
                
                <button class="w-full bg-indigo-600 text-white py-3 rounded-lg font-bold hover:bg-indigo-700 transition-colors mb-3">
                    Request Appointment
                </button>
                <button class="w-full border border-indigo-600 text-indigo-600 py-3 rounded-lg font-bold hover:bg-indigo-50 transition-colors">
                    Talk to Representative
                </button>
             </div>
        </div>
    </div>
  </div>
   <div v-else class="text-center py-20 text-gray-500">
        Loading hospital details...
   </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { useTreatmentStore } from '../stores/treatment'

const route = useRoute()
const treatmentStore = useTreatmentStore()
const hospital = ref(null)

onMounted(() => {
    const id = route.params.id
    hospital.value = treatmentStore.hospitals.find(h => h.id === parseInt(id))
})
</script>
