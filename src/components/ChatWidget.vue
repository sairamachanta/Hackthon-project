<template>
  <div class="flex flex-col h-[500px] bg-white rounded-xl shadow-lg border border-gray-200 overflow-hidden">
    <div class="bg-indigo-600 p-4 text-white flex justify-between items-center">
      <div class="flex items-center space-x-2">
        <div class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></div>
        <h3 class="font-bold">MediJourney Assistant</h3>
      </div>
      <span class="text-xs bg-indigo-500 px-2 py-1 rounded">Online</span>
    </div>
    
    <div class="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-50" ref="chatContainer">
      <div 
        v-for="msg in chatStore.messages" 
        :key="msg.id" 
        class="flex flex-col"
        :class="msg.sender === 'user' ? 'items-end' : 'items-start'"
      >
        <div 
            class="max-w-[80%] rounded-2xl px-4 py-2 text-sm shadow-sm"
            :class="msg.sender === 'user' ? 'bg-indigo-600 text-white rounded-tr-none' : 'bg-white text-gray-800 border border-gray-200 rounded-tl-none'"
        >
            {{ msg.text }}
        </div>
        <span class="text-[10px] text-gray-400 mt-1 px-1">{{ msg.time }}</span>
      </div>
    </div>
    
    <div class="p-4 bg-white border-t border-gray-100">
      <div class="flex space-x-2">
        <input 
          v-model="newMessage" 
          @keyup.enter="sendMessage"
          type="text" 
          placeholder="Type your message..." 
          class="flex-1 border border-gray-300 rounded-full px-4 py-2 text-sm focus:outline-none focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500"
        />
        <button 
            @click="sendMessage"
            class="bg-indigo-600 hover:bg-indigo-700 text-white rounded-full p-2 transition-colors flex items-center justify-center w-10 h-10"
        >
          <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 transform rotate-90" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onUpdated, nextTick } from 'vue'
import { useChatStore } from '../stores/chat'
import { useAiCommunicationAssistant } from '../composables/useAiCommunicationAssistant'

const chatStore = useChatStore()
const { generateResponse } = useAiCommunicationAssistant()
const newMessage = ref('')
const chatContainer = ref(null)

const scrollToBottom = () => {
    if (chatContainer.value) {
        chatContainer.value.scrollTop = chatContainer.value.scrollHeight
    }
}

onUpdated(() => {
    scrollToBottom()
})

const sendMessage = async () => {
  if (!newMessage.value.trim()) return
  
  const userText = newMessage.value
  chatStore.addMessage(userText, 'user')
  newMessage.value = ''
  
  await nextTick()
  scrollToBottom()

  // Simulate AI typing delay
  setTimeout(async () => {
    const response = await generateResponse(userText)
    chatStore.addMessage(response, 'ai')
    await nextTick()
    scrollToBottom()
  }, 1000)
}
</script>
