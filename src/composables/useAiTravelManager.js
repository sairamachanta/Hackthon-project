import { ref } from 'vue'

export function useAiTravelManager() {
    const travelPlan = ref(null)
    const loading = ref(false)

    // Keep for backward compatibility if views use them
    const flightOptions = ref([])
    const hotelOptions = ref([])

    const searchTravelOptions = async (destination, date) => {
        loading.value = true
        try {
            const response = await fetch(`http://localhost:8000/api/v1/ai/plan-travel?destination=${encodeURIComponent(destination)}`, {
                method: 'POST'
            })
            travelPlan.value = await response.json()

            // Map for backward compatibility
            if (travelPlan.value.flightSuggestions) {
                flightOptions.value = [travelPlan.value.flightSuggestions]
            }
        } catch (e) {
            console.error("Failed to fetch travel plan", e)
        } finally {
            loading.value = false
        }
    }

    return {
        travelPlan,
        loading,
        flightOptions,
        hotelOptions,
        searchTravelOptions
    }
}
