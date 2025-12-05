<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-900">Recovery & Post-Op Care</h1>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
             <h2 class="text-xl font-bold mb-4 text-gray-800 flex items-center">
                <span class="mr-2">💊</span> Medication Reminder
             </h2>
             <div class="space-y-3">
                <div v-for="(med, i) in recoveryStore.recoveryPlan.medications" :key="i" class="flex items-center justify-between p-3 rounded-lg" :class="med.taken ? 'bg-green-50' : 'bg-red-50'">
                    <div class="flex items-center">
                         <div class="w-3 h-3 rounded-full mr-3" :class="med.taken ? 'bg-green-500' : 'bg-red-500'"></div>
                         <div>
                            <p class="font-bold text-gray-900">{{ med.name }}</p>
                            <p class="text-xs text-gray-500">{{ med.time }}</p>
                         </div>
                    </div>
                    <button 
                        v-if="!med.taken"
                        @click="recoveryStore.markMedicationTaken(i)"
                        class="text-xs bg-white border border-gray-200 shadow-sm px-3 py-1 rounded-full text-indigo-600 font-medium hover:bg-indigo-50"
                    >
                        Mark Taken
                    </button>
                    <span v-else class="text-green-600 text-sm font-bold">Done</span>
                </div>
             </div>
        </div>

        <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
             <h2 class="text-xl font-bold mb-4 text-gray-800 flex items-center">
                <span class="mr-2">🥗</span> Diet Recommendations
             </h2>
             <div class="p-4 bg-orange-50 text-orange-800 rounded-lg">
                {{ recoveryStore.recoveryPlan.diet }}
             </div>
             <div class="mt-4">
                 <h3 class="font-bold text-gray-700 mb-2">Today's Meals:</h3>
                 <ul class="list-disc list-inside text-gray-600 space-y-1">
                    <li>Breakfast: Oatmeal with fruits</li>
                    <li>Lunch: Grilled chicken breast with steamed veggies</li>
                    <li>Dinner: Vegetable soup</li>
                 </ul>
             </div>
        </div>

        <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
             <h2 class="text-xl font-bold mb-4 text-gray-800 flex items-center">
                <span class="mr-2">🧘</span> Exercise Plan
             </h2>
             <div class="space-y-3">
                  <div v-for="(ex, i) in recoveryStore.recoveryPlan.exercises" :key="i" class="flex justify-between items-center p-3 border rounded-lg">
                      <span class="font-medium text-gray-700">{{ ex.name }} ({{ ex.duration }})</span>
                      <input type="checkbox" :checked="ex.done" class="w-5 h-5 text-indigo-600 rounded">
                  </div>
             </div>
        </div>

         <div class="bg-indigo-600 text-white p-6 rounded-xl shadow-md flex flex-col justify-between">
             <div>
                <h2 class="text-xl font-bold mb-2">AI Recovery Coach</h2>
                <p class="text-indigo-100 italic mb-4">"{{ coach.dailyTip.value || 'Click below to get your daily motivation!' }}"</p>
             </div>
             <button @click="coach.getDailyTip" class="bg-white text-indigo-600 font-bold py-2 px-4 rounded-lg self-start">
                Get Daily Tip
             </button>
        </div>
    </div>
  </div>
</template>

<script setup>
import { useRecoveryStore } from '../stores/recovery'
import { useAiRecoveryCoach } from '../composables/useAiRecoveryCoach'

const recoveryStore = useRecoveryStore()
const coach = useAiRecoveryCoach()
</script>
