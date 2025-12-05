import { ref } from 'vue'

export function useAiCommunicationAssistant() {
    const translatedText = ref('')

    const translateMessage = async (text, targetLang) => {
        // Mock for now, or connect to translation endpoint if added
        translatedText.value = `[Translated]: ${text}`
    }

    const generateResponse = async (query) => {
        try {
            const response = await fetch('http://localhost:8000/api/v1/chat/message', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: query })
            })
            const data = await response.json()
            return data.response
        } catch (e) {
            console.error("Failed to get chat response", e)
            return "I'm sorry, I'm having trouble connecting to the server right now."
        }
    }

    return {
        translatedText,
        translateMessage,
        generateResponse
    }
}
