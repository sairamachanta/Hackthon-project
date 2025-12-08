<template>
  <div v-if="isOpen" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-50 backdrop-blur-sm" @click.self="close">
    <div class="bg-white w-full max-w-2xl h-[600px] rounded-2xl shadow-2xl flex flex-col overflow-hidden animate-scale-in">
        
        <!-- Header -->
        <div class="bg-indigo-600 p-4 flex justify-between items-center text-white">
            <div class="flex items-center">
                <span class="text-2xl mr-2">🤖</span>
                <div>
                    <h3 class="font-bold text-lg">AI Package Advisor</h3>
                    <p class="text-indigo-200 text-xs">Expert guidance for {{ department }}</p>
                </div>
            </div>
            <button @click="close" class="text-white hover:text-indigo-200 transition-colors">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                </svg>
            </button>
        </div>

        <!-- Chat Area -->
        <div class="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-50" ref="chatContainer">
            <div v-for="(msg, index) in messages" :key="index" 
                 class="flex" :class="msg.role === 'user' ? 'justify-end' : 'justify-start'">
                <div class="max-w-[80%] rounded-2xl px-4 py-3 shadow-sm text-sm"
                     :class="msg.role === 'user' ? 'bg-indigo-600 text-white' : 'bg-white text-gray-800 border border-gray-100'">
                    <div v-if="msg.role === 'ai'" class="markdown-body" v-html="renderMarkdown(msg.content)"></div>
                    <div v-else>{{ msg.content }}</div>
                </div>
            </div>
            
            <div v-if="loading" class="flex justify-start">
                 <div class="bg-white text-gray-400 border border-gray-100 rounded-2xl px-4 py-3 shadow-sm text-sm flex items-center">
                    <div class="typing-indicator flex space-x-1">
                        <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                        <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-75"></div>
                        <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-150"></div>
                    </div>
                 </div>
            </div>
        </div>

        <!-- Input Area -->
        <div class="p-4 bg-white border-t border-gray-200">
            <!-- Quick Prompts -->
            <div class="flex gap-2 overflow-x-auto mb-3 pb-1 no-scrollbar">
                <button @click="paramQuery('Show Premium Packages')" class="whitespace-nowrap px-3 py-1 bg-indigo-50 text-indigo-700 rounded-full text-xs font-medium hover:bg-indigo-100 border border-indigo-100 transition">
                    🏆 Premium Options
                </button>
                <button @click="paramQuery('Show Budget-Friendly Packages')" class="whitespace-nowrap px-3 py-1 bg-green-50 text-green-700 rounded-full text-xs font-medium hover:bg-green-100 border border-green-100 transition">
                    💰 Budget Options
                </button>
                <button @click="paramQuery('Top 5 Hospitals for ' + department)" class="whitespace-nowrap px-3 py-1 bg-blue-50 text-blue-700 rounded-full text-xs font-medium hover:bg-blue-100 border border-blue-100 transition">
                    🏥 Top 5 Hospitals
                </button>
            </div>

            <div class="flex gap-2">
                <input 
                    v-model="inputQuery" 
                    @keyup.enter="sendQuery"
                    type="text" 
                    placeholder="Ask about treatments, prices, or recovery..." 
                    class="flex-1 border border-gray-300 rounded-xl px-4 py-2 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition"
                />
                <button 
                    @click="sendQuery" 
                    :disabled="loading || !inputQuery.trim()"
                    class="bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl px-4 py-2 transition disabled:opacity-50 flex items-center"
                >
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 transform rotate-90" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19V5m0 0l-7 7m7-7l7 7" />
                    </svg>
                </button>
            </div>
        </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'

const props = defineProps({
    isOpen: Boolean,
    department: String
})

const emit = defineEmits(['close'])

const messages = ref([])
const inputQuery = ref('')
const loading = ref(false)
const chatContainer = ref(null)

// Initialize chat when opened
watch(() => props.isOpen, async (newVal) => {
    if (newVal && messages.value.length === 0) {
        // Initial Greeting / Package Load
        await paramQuery(`Hello`)
    }
})

const scrollToBottom = async () => {
    await nextTick()
    if (chatContainer.value) {
        chatContainer.value.scrollTop = chatContainer.value.scrollHeight
    }
}

const close = () => {
    emit('close')
}

const paramQuery = async (txt) => {
    inputQuery.value = txt
    await sendQuery()
}

const sendQuery = async () => {
    if (!inputQuery.value.trim() && !loading.value) return
    
    const text = inputQuery.value
    inputQuery.value = ''
    
    messages.value.push({ role: 'user', content: text })
    scrollToBottom()
    
    loading.value = true
    
    try {
        // Build history for API (convert local format to API format)
        const apiHistory = messages.value.slice(0, -1).map(m => ({
            role: m.role === 'user' ? 'user' : 'model',
            parts: [m.content]
        }))

        const res = await fetch('http://localhost:8000/api/chat/package-advisor', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: text,
                department: props.department,
                history: apiHistory
            })
        })
        
        const data = await res.json()
        if (data.response) {
            messages.value.push({ role: 'ai', content: data.response })
        } else {
            messages.value.push({ role: 'ai', content: `DEBUG ERROR: Backend returned invalid data: ${JSON.stringify(data)}` })
        }
        
    } catch (e) {
        messages.value.push({ role: 'ai', content: "Sorry, I encountered an error connecting to the advisor." })
    } finally {
        loading.value = false
        scrollToBottom()
    }
}

const renderMarkdown = (text) => {
    // Simple basic formatting if marked isn't available, or use marked if installed
    // For now, let's assume simple replacements or try to verify marked installation
    // We will just do newline replacement for safety if marked is missing, but let's try to grab marked from CDN in index.html or assume user environment.
    // Actually, I should check if marked is installed. For now I'll do basic formatting manually to be safe.
    
    if (!text) return ''
    let html = text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>') // Bold
        .replace(/\n/g, '<br>') // Newlines
        .replace(/- /g, '• ') // Bullets
    
    return html
}
</script>

<style scoped>
.animate-scale-in {
    animation: scaleIn 0.2s ease-out;
}
@keyframes scaleIn {
    from { transform: scale(0.95); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
}
.no-scrollbar::-webkit-scrollbar {
    display: none;
}
.no-scrollbar {
    -ms-overflow-style: none;
    scrollbar-width: none;
}
</style>
