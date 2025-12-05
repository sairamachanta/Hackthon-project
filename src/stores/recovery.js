import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useRecoveryStore = defineStore('recovery', () => {
    const recoveryPlan = ref({
        medications: [
            { name: 'Painkiller A', time: '08:00 AM', taken: false },
            { name: 'Antibiotic B', time: '01:00 PM', taken: false },
            { name: 'Vitamin C', time: '08:00 PM', taken: false }
        ],
        exercises: [
            { name: 'Morning Walk', duration: '15 mins', done: true },
            { name: 'Stretching', duration: '10 mins', done: false }
        ],
        diet: 'Low sodium, High protein'
    })

    const markMedicationTaken = (index) => {
        recoveryPlan.value.medications[index].taken = true
    }

    return {
        recoveryPlan,
        markMedicationTaken
    }
})
