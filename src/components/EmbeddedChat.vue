<template>
  <div class="flex flex-col h-full bg-white">
    <!-- Chat Messages Area -->
    <div class="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-50" ref="chatContainer">
      <div v-for="(msg, index) in messages" :key="index" 
           class="flex" :class="msg.role === 'user' ? 'justify-end' : 'justify-start'">
        
        <div 
          class="max-w-[85%] rounded-2xl p-3 text-sm shadow-sm"
          :class="msg.role === 'user' 
            ? 'bg-indigo-600 text-white rounded-br-none' 
            : 'bg-white border border-gray-200 text-gray-800 rounded-bl-none prose prose-sm'"
        >
          <div v-if="msg.role === 'ai'" v-html="renderMarkdown(msg.content)"></div>
          <div v-else>{{ msg.content }}</div>
        </div>
      </div>
      
      <div v-if="isLoading" class="flex justify-start">
        <div class="bg-white border border-gray-200 rounded-2xl rounded-bl-none p-3 shadow-sm">
          <div class="flex space-x-2">
            <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
            <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-100"></div>
            <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-200"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Quick Prompts (Horizontal Scroll) -->
    <div v-if="messages.length === 1" class="px-4 py-2 bg-white border-t border-gray-100 overflow-x-auto whitespace-nowrap">
        <button @click="sendQuery('Show Premium Packages')" class="inline-block px-3 py-1 bg-indigo-50 text-indigo-700 text-xs font-semibold rounded-full border border-indigo-200 hover:bg-indigo-100 mr-2 transition-colors">
            🏆 Premium Packages
        </button>
        <button @click="sendQuery('Show Budget Packages')" class="inline-block px-3 py-1 bg-green-50 text-green-700 text-xs font-semibold rounded-full border border-green-200 hover:bg-green-100 mr-2 transition-colors">
            💰 Budget Options
        </button>
        <button @click="sendQuery('Top 5 Hospitals')" class="inline-block px-3 py-1 bg-blue-50 text-blue-700 text-xs font-semibold rounded-full border border-blue-200 hover:bg-blue-100 transition-colors">
            🏥 Top Hospitals
        </button>
    </div>

    <!-- Input Area -->
    <div class="p-4 bg-white border-t border-gray-200">
      <div class="flex space-x-2">
        <input 
          v-model="input" 
          @keyup.enter="handleSend"
          type="text" 
          placeholder="Ask about packages, prices..." 
          class="flex-1 border border-gray-300 rounded-lg px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
        >
        <button 
          @click="handleSend"
          :disabled="isLoading || !input.trim()"
          class="bg-indigo-600 text-white p-2 rounded-lg hover:bg-indigo-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"></path></svg>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted, nextTick } from 'vue'

const props = defineProps({
  department: { type: String, required: true }
})

const messages = ref([])
const input = ref('')
const isLoading = ref(false)
const chatContainer = ref(null)

const scrollToBottom = async () => {
    await nextTick()
    if (chatContainer.value) {
        chatContainer.value.scrollTop = chatContainer.value.scrollHeight
    }
}

// Initial Greeting
onMounted(() => {
    messages.value.push({ 
        role: 'ai', 
        content: `Hello! I am your AI Advisor for **${props.department}**.\n\nI can help you with:\n- **🏆 Premium Packages**\n- **💰 Budget-Friendly Options**\n- **🏥 Top Hospitals**` 
    })
})

const handleSend = () => {
    if (!input.value.trim()) return
    sendQuery(input.value)
    input.value = ''
}

const sendQuery = async (text) => {
    messages.value.push({ role: 'user', content: text })
    isLoading.value = true
    await scrollToBottom()

    try {
        // Construct history for API (ignoring the mock initial greeting if needed, or including it)
        const historyForApi = messages.value.map(m => ({
            role: m.role,
            parts: [m.content] // Important: List of strings
        }))
        
        const res = await fetch('http://localhost:8000/api/chat/package-advisor', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: text,
                department: props.department,
                history: historyForApi
            })
        })
        
        const data = await res.json()
        if (data.response) {
            messages.value.push({ role: 'ai', content: data.response })
        } else {
             messages.value.push({ role: 'ai', content: "I'm not sure how to answer that with the current data. Try asking about 'Packages' or 'Hospitals'." })
        }
        
    } catch (e) {
        messages.value.push({ role: 'ai', content: "Sorry, I encountered an error connecting to the advisor." })
        console.error(e)
    } finally {
        isLoading.value = false
        await scrollToBottom()
    }
}

// Simple Markdown Renderer (Bold, Lists)
const renderMarkdown = (text) => {
    if (!text) return ''
    let html = text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>') // Bold
        .replace(/\*(.*?)\*/g, '<em>$1</em>') // Italic
        .replace(/\n\n/g, '<br><br>') // Paragraphs
        .replace(/\n/g, '<br>') // Line breaks
        .replace(/^- (.*)/gm, '<li class="ml-4 list-disc">$1</li>') // Lists
    
    return html
}
</script>
