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

        <!-- File Upload Mode -->
        <div v-if="mode === 'upload'">
            <div 
            class="border-2 border-dashed border-blue-300 rounded-lg p-8 text-center bg-blue-50 hover:bg-blue-100 transition-colors cursor-pointer"
            @click="triggerFileInput"
            @drop.prevent="handleDrop"
            @dragover.prevent
            >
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
                <button @click="selectedFile = null" class="text-red-500 hover:text-red-700 text-sm">Remove</button>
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
            :disabled="uploading || (!selectedFile && !manualText && mode === 'text') || (!selectedFile && mode === 'upload')"
            :class="{'opacity-50 cursor-not-allowed': uploading || (!selectedFile && !manualText)}"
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
    <div v-if="summary" class="bg-white p-6 rounded-xl shadow-lg border border-indigo-100 animate-fade-in">
        <div class="flex justify-between items-start mb-4">
            <div>
                <h3 class="text-xl font-bold text-gray-900">AI Report Analysis</h3>
                <p class="text-sm text-gray-500">Analysis Confidence: <span class="font-bold text-green-600">{{ (summary.confidence_score * 100).toFixed(0) }}%</span></p>
            </div>
            <span class="bg-indigo-100 text-indigo-800 text-xs font-semibold px-2.5 py-0.5 rounded">AI Generated</span>
        </div>

        <div class="space-y-4">
            <div class="grid grid-cols-2 gap-4">
                <div class="bg-gray-50 p-3 rounded-lg">
                    <span class="text-xs text-gray-500 uppercase font-bold block mb-1">Problem</span>
                    <span class="font-bold text-red-600">{{ summary.problem }}</span>
                </div>
                <div class="bg-gray-50 p-3 rounded-lg">
                    <span class="text-xs text-gray-500 uppercase font-bold block mb-1">Severity</span>
                    <span class="font-bold" :class="{
                        'text-green-600': summary.key_metrics.severity === 'Mild',
                        'text-yellow-600': summary.key_metrics.severity === 'Moderate',
                        'text-red-600': summary.key_metrics.severity === 'Severe'
                    }">{{ summary.key_metrics.severity }}</span>
                </div>
                <div class="bg-gray-50 p-3 rounded-lg">
                    <span class="text-xs text-gray-500 uppercase font-bold block mb-1">Location</span>
                    <span class="font-medium text-gray-800">{{ summary.key_metrics.location }}</span>
                </div>
                <div class="bg-gray-50 p-3 rounded-lg">
                    <span class="text-xs text-gray-500 uppercase font-bold block mb-1">Size</span>
                    <span class="font-medium text-gray-800">{{ summary.key_metrics.size }}</span>
                </div>
            </div>

            <div class="bg-blue-50 border-l-4 border-blue-500 p-4 rounded-r-lg">
                <h4 class="text-sm font-bold text-blue-900 mb-1">Summary</h4>
                <p class="text-blue-800 text-sm leading-relaxed">{{ summary.summary }}</p>
            </div>
        </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const mode = ref('upload') // 'upload' or 'text'
const fileInput = ref(null)
const selectedFile = ref(null)
const manualText = ref('')
const uploading = ref(false)
const message = ref('')
const summary = ref(null)

const triggerFileInput = () => {
  fileInput.value.click()
}

const handleFileChange = (event) => {
  if (event.target.files.length > 0) {
      selectedFile.value = event.target.files[0]
      summary.value = null // Reset summary on new file
      message.value = ''
  }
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
      message.value = data.message
      
  } catch (error) {
      console.error(error)
      message.value = 'Error analyzing report. Please try again.'
  } finally {
      uploading.value = false
  }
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
