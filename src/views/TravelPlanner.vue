<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
        <h1 class="text-3xl font-bold text-gray-900">Travel & Treatment Planner</h1>
        <div class="bg-indigo-50 text-indigo-700 px-4 py-2 rounded-lg text-sm font-medium">
            Status: <span class="font-bold">Draft Itinerary</span>
        </div>
    </div>
    
    <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <!-- Search Input -->
        <div class="flex gap-4 mb-8">
            <div class="flex-1">
                <label class="block text-xs font-bold text-gray-500 uppercase mb-1">Destination</label>
                <input type="text" placeholder="e.g. Bangkok, Thailand" class="w-full border border-gray-200 p-3 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none" v-model="destination">
            </div>
            <div class="w-48">
                 <label class="block text-xs font-bold text-gray-500 uppercase mb-1">Start Date</label>
                <input type="date" class="w-full border border-gray-200 p-3 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none">
            </div>
            <div class="flex items-end">
                <button @click="search" class="bg-indigo-600 text-white rounded-lg font-bold px-6 py-3 hover:bg-indigo-700 transition-colors h-[50px] flex items-center gap-2">
                    <span>✨ Generate Plan</span>
                </button>
            </div>
        </div>

        <div v-if="loading" class="text-center py-12">
            <div class="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-600 mx-auto mb-4"></div>
            <h3 class="text-lg font-medium text-gray-900">Generating Comprehensive Itinerary...</h3>
            <p class="text-gray-500">AI is coordinating flights, hospital dates, and recovery accommodation.</p>
        </div>

        <div v-else-if="travelPlan" class="space-y-8">
            
            <!-- Flight & Accommodation Overview -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <!-- Flights -->
                <div class="border border-gray-200 rounded-xl p-5 hover:shadow-md transition-shadow">
                    <div class="flex justify-between items-start mb-4">
                        <div class="flex items-center gap-2">
                             <span class="text-2xl">✈️</span>
                             <h3 class="font-bold text-gray-900">Flight Suggestions</h3>
                        </div>
                        <span class="bg-indigo-50 text-indigo-700 text-xs font-bold px-2 py-1 rounded">{{ travelPlan.flightSuggestions.estimatedCost }}</span>
                    </div>
                     <div class="space-y-2 text-sm">
                        <div class="flex justify-between">
                            <span class="text-gray-500">Route</span>
                            <span class="font-medium">{{ travelPlan.flightSuggestions.departure }} ➝ {{ travelPlan.flightSuggestions.arrival }}</span>
                        </div>
                         <div class="flex justify-between">
                            <span class="text-gray-500">Dates</span>
                            <span class="font-medium">{{ travelPlan.flightSuggestions.recommendedDates }}</span>
                        </div>
                         <div class="bg-gray-50 p-2 rounded text-gray-600 mt-2 text-xs">
                            "{{ travelPlan.flightSuggestions.notes }}"
                        </div>
                    </div>
                </div>

                <!-- Accommodation -->
                <div class="border border-gray-200 rounded-xl p-5 hover:shadow-md transition-shadow">
                    <div class="flex justify-between items-start mb-4">
                        <div class="flex items-center gap-2">
                             <span class="text-2xl">🏨</span>
                             <h3 class="font-bold text-gray-900">Accommodation</h3>
                        </div>
                         <span class="bg-green-50 text-green-700 text-xs font-bold px-2 py-1 rounded">{{ travelPlan.accommodation.estimatedCost }}</span>
                    </div>
                     <div class="space-y-2 text-sm">
                        <h4 class="font-bold text-gray-800">{{ travelPlan.accommodation.type }}</h4>
                        <div class="flex flex-wrap gap-2 mt-2">
                            <span v-for="(amenity, i) in travelPlan.accommodation.amenities" :key="i" class="text-xs bg-gray-100 text-gray-600 px-2 py-1 rounded">
                                {{ amenity }}
                            </span>
                        </div>
                         <div class="text-xs text-gray-500 mt-2">
                            Distance to Hospital: {{ travelPlan.accommodation.distanceToHospital }}
                        </div>
                    </div>
                </div>
            </div>

            <!-- Detailed Timeline -->
            <div>
                <h3 class="text-xl font-bold text-gray-900 mb-6">📅 Day-by-Day Itinerary</h3>
                <div class="relative pl-8 space-y-8 before:absolute before:left-3 before:top-2 before:bottom-2 before:w-0.5 before:bg-indigo-100">
                    <div v-for="item in travelPlan.timeline" :key="item.day" class="relative group">
                        <!-- Dot -->
                        <div class="absolute -left-[29px] w-6 h-6 bg-indigo-500 rounded-full border-4 border-white shadow-sm flex items-center justify-center text-xs text-white font-bold">
                            {{ item.day }}
                        </div>
                        
                        <div class="bg-gray-50 rounded-lg p-4 border border-gray-100 group-hover:bg-indigo-50 group-hover:border-indigo-100 transition-colors">
                            <div class="flex flex-col md:flex-row md:justify-between md:items-center mb-2">
                                <h4 class="font-bold text-gray-900 text-lg">{{ item.activity }}</h4>
                                <span class="text-sm font-medium text-indigo-600">{{ item.date }}</span>
                            </div>
                            
                            <div v-if="item.location" class="flex items-center text-sm text-gray-600 mb-1">
                                <span class="mr-2">📍</span> {{ item.location }}
                            </div>
                            
                            <p v-if="item.notes" class="text-sm text-gray-500 italic border-l-2 border-indigo-300 pl-3 mt-2">
                                {{ item.notes }}
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Footer Info -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <!-- Packing List -->
                <div class="bg-orange-50 rounded-xl p-6">
                    <h3 class="font-bold text-orange-900 mb-4 flex items-center">
                        <span class="mr-2">🎒</span> Medical Packing List
                    </h3>
                    <ul class="space-y-2">
                        <li v-for="(item, i) in travelPlan.packingList" :key="i" class="flex items-start text-sm text-orange-800">
                            <input type="checkbox" class="mt-1 mr-2 text-orange-600 rounded">
                            <span>{{ item }}</span>
                        </li>
                    </ul>
                </div>

                <!-- Local Info -->
                <div class="bg-blue-50 rounded-xl p-6">
                    <h3 class="font-bold text-blue-900 mb-4 flex items-center">
                        <span class="mr-2">ℹ️</span> Local Information
                    </h3>
                    <div class="space-y-3 text-sm">
                        <div class="flex justify-between border-b border-blue-100 pb-2">
                            <span class="text-blue-700">Visa</span>
                            <span class="font-medium text-blue-900 text-right">{{ travelPlan.localInfo.visa }}</span>
                        </div>
                        <div class="flex justify-between border-b border-blue-100 pb-2">
                            <span class="text-blue-700">Currency</span>
                            <span class="font-medium text-blue-900 text-right">{{ travelPlan.localInfo.currency }}</span>
                        </div>
                         <div>
                            <span class="block text-blue-700 mb-1">Emergency Numbers</span>
                            <span class="block font-bold text-red-600 tracking-wider">{{ travelPlan.localInfo.emergencyNumbers }}</span>
                        </div>
                    </div>
                </div>
            </div>

        </div>
        
         <div v-else class="text-center py-12 text-gray-400">
             <div class="text-6xl mb-4">🌏</div>
            <p>Enter a destination to generate your personalized medical travel itinerary.</p>
        </div>

    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAiTravelManager } from '../composables/useAiTravelManager'

const destination = ref('')
const { travelPlan, loading, searchTravelOptions } = useAiTravelManager()

const search = () => {
    if(!destination.value) return 
    searchTravelOptions(destination.value)
}
</script>
