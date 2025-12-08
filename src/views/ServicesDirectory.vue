
<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const tabs = ['Medical', 'Aesthetic', 'Wellness']
const activeTab = ref('Medical')

const medicalTreatments = ref([
  { title: 'Bariatric Surgery', icon: '⚖️', rating: 95, price: '$6,500' },
  { title: 'Cardiac Sciences', icon: '🫀', rating: 98, price: '$8,000' },
  { title: 'ENT', icon: '👂', rating: 92, price: '$2,500' },
  { title: 'Oncology', icon: '🎗️', rating: 96, price: '$12,000' },
  { title: 'Orthopedics', icon: '🦴', rating: 94, price: '$7,500' },
  { title: 'Neurology', icon: '🧠', rating: 97, price: '$9,000' },
  { title: 'Gastroenterology', icon: ' stomach', rating: 93, price: '$4,000' }, 
  { title: 'Transplants', icon: '🏥', rating: 99, price: '$45,000' },
])

const aestheticTreatments = [
  { title: 'Dental Procedures', icon: '🦷', rating: 96, price: '$1,200' },
  { title: 'Hair Transplant', icon: '💇', rating: 94, price: '$2,500' },
  { title: 'Plastic Surgery', icon: '✨', rating: 97, price: '$5,000' },
  { title: 'Skin Rejuvenation', icon: '🧖', rating: 92, price: '$800' },
  { title: 'Vision Correction', icon: '👁️', rating: 98, price: '$1,500' },
  { title: 'Weight Loss', icon: '🏃', rating: 93, price: '$3,000' },
]

onMounted(() => {
    if (route.query.category) {
        activeTab.value = route.query.category
    }
    
    // Check for AI Filtering
    if (route.query.highlight) {
        // If 'filter' query is present, we modify the lists to ONLY show the highlighted one
        // (User request: "open the page only for Orthopedics")
        const targetTitle = route.query.highlight
        
        // Filter Medical
        const matchMedical = medicalTreatments.value.find(t => t.title === targetTitle)
        if (matchMedical) {
            medicalTreatments.value = [matchMedical]// Replace array with the single match
            
            // Inject dynamic AI reason if present
            if (route.query.reason) {
                // We must use the item in the NEW array, which is index 0
                medicalTreatments.value[0].aiReason = route.query.reason
            }
        }
    }
})

// Chat Modal Logic
import PackageChatModal from '../components/PackageChatModal.vue'
const isChatOpen = ref(false)
const selectedDept = ref('')

const openPackageAdvisor = (deptTitle) => {
    selectedDept.value = deptTitle
    isChatOpen.value = true
}
</script>

<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col md:flex-row justify-between items-center gap-4">
      <div>
        <h1 class="text-3xl font-bold text-gray-900">Service Directory</h1>
        <p class="text-gray-500">Explore our comprehensive medical and wellness packages.</p>
      </div>
      
      <!-- Tabs -->
      <div class="bg-gray-100 p-1 rounded-lg inline-flex">
        <button 
          v-for="tab in tabs" 
          :key="tab"
          @click="activeTab = tab"
          class="px-6 py-2 rounded-md text-sm font-medium transition-all duration-200"
          :class="activeTab === tab ? 'bg-white text-indigo-700 shadow-sm' : 'text-gray-500 hover:text-gray-700'"
        >
          {{ tab }}
        </button>
      </div>
    </div>

    <!-- Content Grid -->
    <div v-if="activeTab === 'Medical'" class="space-y-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div v-for="treatment in medicalTreatments" :key="treatment.title" :id="'card-' + treatment.title" class="group bg-white rounded-xl border border-gray-200 p-6 hover:shadow-md transition-all duration-300 flex flex-col items-center text-center cursor-pointer h-full">
          <div class="w-16 h-16 rounded-full bg-indigo-50 flex items-center justify-center mb-4 group-hover:bg-indigo-100 transition-colors">
            <span class="text-3xl">{{ treatment.icon }}</span>
          </div>
          <h3 class="font-bold text-gray-900 mb-2">{{ treatment.title }}</h3>
          
          <!-- AI Reason Injection -->
          <div v-if="treatment.aiReason" class="mb-4 bg-indigo-50 border border-indigo-100 p-2 rounded-lg w-full">
            <p class="text-xs text-gray-500 font-bold uppercase tracking-wider mb-1">We Identified</p>
            <p class="text-sm font-bold text-indigo-700 leading-tight">{{ treatment.aiReason }}</p>
          </div>
          
          <div class="mt-auto w-full space-y-3">
             <div class="flex items-center justify-center text-xs text-gray-500 font-medium bg-gray-50 py-1 px-3 rounded-full">
               <span class="text-yellow-500 mr-1">★</span>
               <span>{{ treatment.rating }}% Satisfaction</span>
            </div>
            
            <div class="border-t pt-3">
                <p class="text-xs text-gray-400 mb-1">Starting from</p>
                <p class="text-lg font-bold text-indigo-600">{{ treatment.price }}</p>
            </div>

            <button 
                @click="openPackageAdvisor(treatment.title)"
                class="w-full text-sm border border-indigo-600 text-indigo-600 py-2 rounded-lg font-medium hover:bg-indigo-50 transition-colors flex items-center justify-center"
            >
                <span class="mr-2">💬</span> View Packages
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="activeTab === 'Aesthetic'" class="space-y-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div v-for="treatment in aestheticTreatments" :key="treatment.title" class="group bg-white rounded-xl border border-gray-200 p-6 hover:shadow-md transition-all duration-300 flex flex-col items-center text-center cursor-pointer h-full">
           <div class="w-16 h-16 rounded-full bg-pink-50 flex items-center justify-center mb-4 group-hover:bg-pink-100 transition-colors">
            <span class="text-3xl">{{ treatment.icon }}</span>
          </div>
          <h3 class="font-bold text-gray-900 mb-2">{{ treatment.title }}</h3>
          
          <div class="mt-auto w-full space-y-3">
             <div class="flex items-center justify-center text-xs text-gray-500 font-medium bg-gray-50 py-1 px-3 rounded-full">
               <span class="text-yellow-500 mr-1">★</span>
               <span>{{ treatment.rating }}% Satisfaction</span>
            </div>
            
            <div class="border-t pt-3">
                <p class="text-xs text-gray-400 mb-1">Starting from</p>
                <p class="text-lg font-bold text-pink-600">{{ treatment.price }}</p>
            </div>

            <button class="w-full text-sm border border-pink-500 text-pink-600 py-2 rounded-lg font-medium hover:bg-pink-50 transition-colors">
                View Packages
            </button>
          </div>
        </div>
      </div>
    </div>
    
     <div v-if="activeTab === 'Wellness'" class="bg-white rounded-xl border border-gray-200 p-12 text-center text-gray-400">
        <div class="w-20 h-20 bg-green-50 rounded-full flex items-center justify-center mx-auto mb-4">
            <span class="text-4xl">🌿</span>
        </div>
        <h3 class="text-xl font-bold text-gray-800 mb-2">Wellness Packages Coming Soon</h3>
        <p>We are curating the best spa and detox retreats for you.</p>
    </div>
    
    <!-- Modal -->
    <PackageChatModal 
        :isOpen="isChatOpen" 
        :department="selectedDept"
        @close="isChatOpen = false"
    />

  </div>
</template>
