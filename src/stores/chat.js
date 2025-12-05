import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useChatStore = defineStore('chat', () => {
    const messages = ref([
        { id: 1, text: 'Hello! I am your AI Medical Assistant. How can I help you today?', sender: 'ai', time: new Date().toLocaleTimeString() }
    ])

    const addMessage = (text, sender) => {
        messages.value.push({
            id: Date.now(),
            text,
            sender,
            time: new Date().toLocaleTimeString()
        })
    }

    return {
        messages,
        addMessage
    }
})
