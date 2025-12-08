<template>
  <div class="space-y-6">
    <!-- Upload Card -->
    <div class="p-6 bg-white rounded-xl shadow-md border border-gray-100">
        <h3 class="text-lg font-semibold mb-4 text-gray-800">Medical Report Analysis</h3>
        
        <!-- Tabs -->
        <div class="flex space-x-4 mb-6 border-b border-gray-200">
            <button 
                @click="mode = 'upload'"
                class="pb-2 text-sm font-medium transition-colors relative"
                :class="mode === 'upload' ? 'text-indigo-600 border-b-2 border-indigo-600' : 'text-gray-500 hover:text-gray-700'"
            >
                Upload File
            </button>
            <button 
                @click="mode = 'text'"
                class="pb-2 text-sm font-medium transition-colors relative"
                :class="mode === 'text' ? 'text-indigo-600 border-b-2 border-indigo-600' : 'text-gray-500 hover:text-gray-700'"
            >
                Paste Text
            </button>
        </div>

        <!-- Consent Section -->
        <div class="bg-gray-50 p-4 rounded-lg border border-gray-200 mb-6">
            <p class="text-lg text-gray-800 italic mb-4 leading-relaxed" style="font-family: 'Times New Roman', Times, serif;">
                By continuing, you acknowledge that the information you upload may include sensitive medical data. Your information will be protected under HIPAA guidelines and securely processed. We will only use your data for purposes you authorize.
            </p>
            
            <div class="space-y-3">
                <label class="flex items-start cursor-pointer">
                    <input type="checkbox" v-model="hipaaConsent" class="mt-1 mr-3 h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded">
                    <span class="text-sm text-gray-800">
                        <strong>Mandatory HIPAA Compliance Consent:</strong> I acknowledge and consent that my uploaded medical documents may contain Protected Health Information (PHI). My data will be stored and processed securely and in full compliance with HIPAA standards. This consent is required in order to upload files.
                    </span>
                </label>
                
                <label class="flex items-start cursor-pointer">
                    <input type="checkbox" v-model="aiTrainingConsent" class="mt-1 mr-3 h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded">
                    <span class="text-sm text-gray-800">
                        <strong>Optional AI Training Consent:</strong> I consent to allow my anonymized data to be used for improving and training AI models. Participation is optional and will not affect my services.
                    </span>
                </label>
            </div>
        </div>

        <!-- File Upload Mode -->
        <div v-if="mode === 'upload'">
            <div 
            class="border-2 border-dashed rounded-lg p-8 text-center transition-colors relative"
            :class="hipaaConsent ? 'border-blue-300 bg-blue-50 hover:bg-blue-100 cursor-pointer' : 'border-gray-200 bg-gray-50 opacity-60 cursor-not-allowed'"
            @click="hipaaConsent ? triggerFileInput() : null"
            @drop.prevent="hipaaConsent ? handleDrop($event) : null"
            @dragover.prevent
            >
            <div v-if="!hipaaConsent" class="absolute inset-0 flex items-center justify-center z-10 bg-white/50 backdrop-blur-[1px]">
               <span class="bg-white px-3 py-1 rounded-full shadow-sm text-sm font-bold text-red-500 border border-red-100">Please provide HIPAA consent first</span>
            </div>
            <input 
                type="file" 
                ref="fileInput" 
                class="hidden" 
                accept=".pdf,.jpg,.jpeg,.png"
                @change="handleFileChange" 
            />
            <div class="text-blue-500 mb-2">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-10 w-10 mx-auto" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
                </svg>
            </div>
            <p class="text-gray-600 font-medium">Click to upload or drag & drop</p>
            <p class="text-sm text-gray-400 mt-1">PDF, JPG, PNG (Max 10MB)</p>
            </div>

            <div v-if="selectedFile" class="mt-4 flex items-center justify-between bg-gray-50 p-3 rounded-lg">
                <span class="text-sm font-medium text-gray-700">{{ selectedFile.name }}</span>
                <button 
                  @click="selectedFile = null" 
                  class="text-gray-400 hover:text-red-500 transition-colors p-1 rounded-md hover:bg-red-50"
                  title="Remove File"
                >
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                    </svg>
                </button>
            </div>
        </div>

        <!-- Text Input Mode -->
        <div v-else>
            <textarea
                v-model="manualText"
                rows="8"
                class="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 text-sm"
                placeholder="Paste the content of your medical report here..."
            ></textarea>
        </div>
        
        <button 
            @click="analyzeReport"
            class="w-full mt-4 bg-indigo-600 hover:bg-indigo-700 text-white font-medium py-2 px-4 rounded-lg transition-colors flex justify-center items-center"
            :disabled="uploading || !hipaaConsent || (!selectedFile && !manualText && mode === 'text') || (!selectedFile && mode === 'upload')"
            :class="{'opacity-50 cursor-not-allowed': uploading || !hipaaConsent || (!selectedFile && !manualText)}"
        >
            <svg v-if="uploading" class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            {{ uploading ? 'Analyzing Report...' : 'Analyze with AI' }}
        </button>

        <p v-if="message" class="mt-2 text-sm text-center text-green-600 font-medium">{{ message }}</p>
    </div>

    <!-- AI Summary Result Card -->
    <div v-if="summary" class="bg-white p-6 rounded-xl shadow-lg border border-indigo-100 animate-fade-in space-y-8 relative">
        <!-- AI Suggestion Prompt (Top Right) -->
        <button 
            @click="askAiForSuggestion"
            class="absolute top-4 right-4 bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white text-sm font-bold py-2 px-4 rounded-full shadow-lg transform transition hover:scale-105 flex items-center z-10"
        >
            <span class="mr-2">✨</span> Plan with AI
        </button>
        
        <!-- Header -->
        <div class="flex justify-between items-start border-b border-gray-100 pb-4">
            <div>
                <h3 class="text-2xl font-bold text-gray-900">AI Report Analysis</h3>
                <p class="text-sm text-gray-500 mt-1">Confidence Score: <span class="font-bold text-green-600">{{ (summary.confidence_score * 100).toFixed(0) }}%</span></p>
            </div>
            <div class="flex items-center space-x-3">
                <button 
                    @click="deleteReport"
                    title="Delete Analysis"
                    class="text-gray-400 hover:text-red-500 transition-colors p-1 rounded-md hover:bg-red-50"
                >
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                    </svg>
                </button>
            </div>
        </div>

        <!-- 1. Key Metrics Grid -->
        <div class="bg-gray-50 p-4 rounded-xl border border-gray-200">
             <h4 class="text-xs font-bold text-gray-500 uppercase tracking-widest mb-3">Structure Data Extraction</h4>
             <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div>
                    <span class="text-xs text-gray-400 block mb-1">Primary Finding</span>
                    <span class="font-bold text-gray-800 text-sm md:text-base">{{ summary.problem }}</span>
                </div>
                <div>
                    <span class="text-xs text-gray-400 block mb-1">Severity</span>
                    <span class="font-bold text-sm md:text-base px-2 py-0.5 rounded-full inline-block" :class="{
                        'bg-green-100 text-green-700': summary.key_metrics.severity === 'Mild',
                        'bg-yellow-100 text-yellow-700': summary.key_metrics.severity === 'Moderate',
                        'bg-red-100 text-red-700': summary.key_metrics.severity === 'Severe' || summary.key_metrics.severity === 'Acute'
                    }">{{ summary.key_metrics.severity }}</span>
                </div>
                <div>
                    <span class="text-xs text-gray-400 block mb-1">Location</span>
                    <span class="font-bold text-gray-800 text-sm md:text-base">{{ summary.key_metrics.location }}</span>
                </div>
                <div>
                    <span class="text-xs text-gray-400 block mb-1">Size</span>
                    <span class="font-bold text-gray-800 text-sm md:text-base">{{ summary.key_metrics.size }}</span>
                </div>
            </div>
        </div>

        <!-- 2. Executive Summary -->
        <div v-if="summary.analysis && summary.analysis.executive_summary">
            <h4 class="text-lg font-bold text-indigo-900 mb-2 flex items-center">
                <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                Executive Summary
            </h4>
            <p class="text-gray-700 leading-relaxed bg-white p-4 border-l-4 border-indigo-500 rounded-r-lg shadow-sm">
                {{ summary.analysis.executive_summary }}
            </p>
        </div>
        <!-- Fallback for old API response -->
        <div v-else-if="summary.summary">
             <h4 class="text-lg font-bold text-indigo-900 mb-2">Summary</h4>
             <p class="text-gray-700 leading-relaxed">{{ summary.summary }}</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <!-- 3. Key Insights -->
            <div v-if="summary.analysis && summary.analysis.insights">
                <h4 class="text-lg font-bold text-gray-800 mb-3 flex items-center">
                    <svg class="w-5 h-5 mr-2 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                    Key Insights & Observations
                </h4>
                <ul class="space-y-2">
                    <li v-for="(insight, index) in summary.analysis.insights" :key="index" class="flex items-start">
                        <span class="text-blue-500 mr-2 mt-1.5 text-xs">●</span>
                        <span class="text-gray-600 text-sm">{{ insight }}</span>
                    </li>
                </ul>
            </div>

            <!-- 4. Recommendations -->
            <div v-if="summary.analysis && summary.analysis.recommendations">
                <h4 class="text-lg font-bold text-gray-800 mb-3 flex items-center">
                    <svg class="w-5 h-5 mr-2 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path></svg>
                    Clinical Recommendations
                </h4>
                <ul class="space-y-3">
                    <li v-for="(rec, index) in summary.analysis.recommendations" :key="index" class="flex items-start bg-green-50 p-2 rounded-lg">
                        <svg class="w-4 h-4 text-green-600 mr-2 mt-0.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
                        <span class="text-gray-700 text-sm font-medium">{{ rec }}</span>
                    </li>
                </ul>
            </div>
        </div>
    </div>

    <!-- AI Suggestion Modal -->
    <div v-if="showSuggestionModal" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-md animate-fade-in">
        <div class="bg-white rounded-2xl shadow-2xl max-w-md w-full overflow-hidden transform transition-all scale-100">
            <!-- Modal Header -->
            <div class="bg-gradient-to-r from-indigo-600 to-purple-600 p-6 text-white text-center">
                <div class="w-16 h-16 bg-white/20 rounded-full flex items-center justify-center mx-auto mb-4 backdrop-blur-sm">
                    <span class="text-3xl">✨</span>
                </div>
                <h3 class="text-xl font-bold">AI Recommendation</h3>
                <p class="text-indigo-100 text-sm mt-1">Based on your report analysis</p>
            </div>
            
            <!-- Modal Body -->
            <div class="p-8 text-center">
                <p class="text-gray-500 text-sm mb-2">We identified:</p>
                <div class="bg-indigo-50 text-indigo-800 font-bold py-2 px-4 rounded-lg inline-block mb-6">
                    {{ suggestionResult?.reason }}
                </div>
                
                <p class="text-gray-600 mb-6">
                    Our AI suggests consulting the <br>
                    <span class="text-2xl font-bold text-gray-900 block mt-2">{{ suggestionResult?.department }}</span>
                </p>
                
                <div class="space-y-3">
                    <button 
                        @click="navigateToServices"
                        class="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3 px-6 rounded-xl shadow-lg hover:shadow-xl transition-all flex items-center justify-center"
                    >
                        <span>View Recommended Services</span>
                        <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7l5 5m0 0l-5 5m5-5H6"></path></svg>
                    </button>
                    
                    <button 
                        @click="showSuggestionModal = false"
                        class="w-full bg-white hover:bg-gray-50 text-gray-500 font-medium py-3 px-6 rounded-xl border border-gray-200 transition-colors"
                    >
                        Close
                    </button>
                </div>
            </div>
        </div>
    </div>

    <!-- Delete Confirmation Modal -->
    <div v-if="showDeleteModal" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm animate-fade-in">
        <div class="bg-white rounded-xl shadow-xl max-w-sm w-full p-6 text-center transform transition-all scale-100">
            <div class="w-12 h-12 rounded-full bg-red-100 mx-auto flex items-center justify-center mb-4">
                <svg class="w-6 h-6 text-red-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path></svg>
            </div>
            <h3 class="text-lg font-bold text-gray-900 mb-2">Delete Analysis?</h3>
            <p class="text-gray-500 text-sm mb-6">This action cannot be undone. All analysis data will be permanently removed.</p>
            <div class="flex space-x-3">
                <button 
                    @click="showDeleteModal = false"
                    class="flex-1 bg-white hover:bg-gray-50 text-gray-700 font-medium py-2 px-4 border border-gray-300 rounded-lg transition-colors"
                >
                    Cancel
                </button>
                <button 
                    @click="confirmDelete"
                    class="flex-1 bg-red-600 hover:bg-red-700 text-white font-bold py-2 px-4 rounded-lg shadow-md transition-colors"
                >
                    Delete
                </button>
            </div>
        </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const mode = ref('upload') // 'upload' or 'text'
const fileInput = ref(null)
const selectedFile = ref(null)
const manualText = ref('')
const hipaaConsent = ref(false)
const aiTrainingConsent = ref(false)
const showDeleteModal = ref(false)
const uploading = ref(false)
const message = ref('')
const summary = ref(null)

const triggerFileInput = () => {
  fileInput.value.click()
}

const handleFileChange = (event) => {
  if (event.target.files.length > 0) {
      selectedFile.value = event.target.files[0]
      // summary.value = null // Do NOT auto-clear if we want to keep previous until new one is ready, but user expects upload to replace.
      // Actually standard behavior is to verify. 
      // For now, let's keep it resetting summary on new file selection to avoid confusion.
      summary.value = null 
      message.value = ''
  }
}

onMounted(() => {
    const saved = localStorage.getItem('reportSummary')
    if (saved) {
        summary.value = JSON.parse(saved)
    }
})

const deleteReport = () => {
    showDeleteModal.value = true
}

const confirmDelete = () => {
    summary.value = null
    selectedFile.value = null
    manualText.value = ''
    message.value = ''
    fileInput.value.value = '' // Clear input
    localStorage.removeItem('reportSummary')
    showDeleteModal.value = false
}

const handleDrop = (event) => {
  if (event.dataTransfer.files.length > 0) {
      selectedFile.value = event.dataTransfer.files[0]
      summary.value = null
      message.value = ''
  }
}

const analyzeReport = async () => {
  if (mode.value === 'upload' && !selectedFile.value) return
  if (mode.value === 'text' && !manualText.value) return
  
  uploading.value = true
  message.value = ''
  
  const formData = new FormData()
  if (mode.value === 'upload' && selectedFile.value) {
      formData.append('file', selectedFile.value)
  }
  if (manualText.value) {
      formData.append('manual_text', manualText.value)
  }

  try {
      const response = await fetch('http://localhost:8000/api/reports/upload', {
          method: 'POST',
          body: formData
      })
      
      if (!response.ok) throw new Error('Analysis failed')
      
      const data = await response.json()
      summary.value = data.summary
      localStorage.setItem('reportSummary', JSON.stringify(data.summary))
      message.value = data.message
      
  } catch (error) {
      console.error(error)
      message.value = 'Error analyzing report. Please try again.'
  } finally {
      uploading.value = false
  }
}

const showSuggestionModal = ref(false)
const suggestionResult = ref(null)

const askAiForSuggestion = async () => {
    if (!summary.value) return
    
    // Prepare diagnosis text for AI
    const diagnosis = `Problem: ${summary.value.problem}. Findings: ${summary.value.summary || summary.value.analysis?.executive_summary}`
    
    try {
        const response = await fetch('http://localhost:8000/api/reports/suggest', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ diagnosis })
        })
        
        const data = await response.json()
        
        if (data.action === 'redirect_to_service_directory_medical_tab') {
            // Instead of redirecting immediately, show the modal
            suggestionResult.value = {
                department: data.highlight_card,
                reason: summary.value.problem
            }
            showSuggestionModal.value = true
        }
        
    } catch (e) {
        console.error("Suggestion Error", e)
        alert("Could not get suggestion. Please try again.")
    }
}

const navigateToServices = () => {
    if (!suggestionResult.value) return
    
    router.push({
        name: 'TreatmentDetail',
        params: { name: suggestionResult.value.department },
        query: { 
            reason: suggestionResult.value.reason
        }
    })
    showSuggestionModal.value = false
}
</script>



<style scoped>
.animate-fade-in {
    animation: fadeIn 0.5s ease-in;
}
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>
