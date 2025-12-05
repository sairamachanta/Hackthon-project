import { ref } from 'vue'

export function useAiMedicalPlanner() {
    const recommendations = ref(null)
    const loading = ref(false)

    const analyzeReport = async (reportData) => {
        loading.value = true
        try {
            // Real API Call
            const formData = new FormData()
            formData.append('file', reportData) // reportData is the file object

            const response = await fetch('http://localhost:8000/api/v1/ai/analyze-report', {
                method: 'POST',
                body: formData
            })
            recommendations.value = await response.json()
        } catch (e) {
            console.error("Failed to fetch analysis", e)
        } finally {
            loading.value = false
        }
    }

    return {
        recommendations,
        loading,
        analyzeReport
    }
}
