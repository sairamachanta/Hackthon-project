import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useTravelStore = defineStore('travel', () => {
    const tripDetails = ref({
        destination: '',
        dates: { start: null, end: null },
        flights: [],
        hotel: null
    })

    const setDestination = (dest) => {
        tripDetails.value.destination = dest
    }

    return {
        tripDetails,
        setDestination
    }
})
