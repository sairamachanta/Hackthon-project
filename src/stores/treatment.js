import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useTreatmentStore = defineStore('treatment', () => {
    const selectedHospital = ref(null)
    const hospitals = ref([
        {
            id: 1,
            name: 'Apollo Hospital',
            city: 'Chennai',
            specialty: 'Cardiology',
            rating: 4.8,
            costEstimate: '$5,000 - $7,000',
            description: 'World-class cardiology department with state-of-the-art facilities.',
            image: 'https://placehold.co/600x400?text=Apollo+Hospital'
        },
        {
            id: 2,
            name: 'Bumrungrad International',
            city: 'Bangkok',
            specialty: 'Orthopedics',
            rating: 4.9,
            costEstimate: '$8,000 - $12,000',
            description: 'Leading international hospital known for orthopedic surgery.',
            image: 'https://placehold.co/600x400?text=Bumrungrad'
        },
        {
            id: 3,
            name: 'Singapore General Hospital',
            city: 'Singapore',
            specialty: 'Oncology',
            rating: 4.7,
            costEstimate: '$15,000 - $20,000',
            description: 'Comprehensive cancer care center.',
            image: 'https://placehold.co/600x400?text=SGH'
        }
    ])

    const selectHospital = (id) => {
        selectedHospital.value = hospitals.value.find(h => h.id === parseInt(id))
    }

    return {
        hospitals,
        selectedHospital,
        selectHospital
    }
})
