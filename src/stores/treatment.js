import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useTreatmentStore = defineStore('treatment', () => {
    const selectedHospital = ref(null)
    const hospitals = ref([
        {
            id: 1,
            name: 'Apollo Hospital',
            city: 'Chennai, India',
            specialty: 'Cardiology',
            rating: 4.8,
            costEstimate: '$5,000 - $7,000',
            description: 'World-class cardiology department with state-of-the-art facilities.',
            image: 'https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 2,
            name: 'Bumrungrad International',
            city: 'Bangkok, Thailand',
            specialty: 'Orthopedics',
            rating: 4.9,
            costEstimate: '$8,000 - $12,000',
            description: 'Leading international hospital known for orthopedic surgery.',
            image: 'https://images.unsplash.com/photo-1666214280557-f1b5022eb634?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 3,
            name: 'Singapore General Hospital',
            city: 'Singapore',
            specialty: 'Oncology',
            rating: 4.7,
            costEstimate: '$15,000 - $20,000',
            description: 'Comprehensive cancer care center with multidisciplinary teams.',
            image: 'https://images.unsplash.com/photo-1512678080530-7760d81faba6?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 4,
            name: 'Cleveland Clinic',
            city: 'Cleveland, USA',
            specialty: 'Cardiology',
            rating: 4.95,
            costEstimate: '$25,000 - $40,000',
            description: 'Top-ranked heart center globally, pioneering many cardiac procedures.',
            image: 'https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 5,
            name: 'Asan Medical Center',
            city: 'Seoul, South Korea',
            specialty: 'Transplants',
            rating: 4.85,
            costEstimate: '$18,000 - $25,000',
            description: 'Leading organ transplant center with high success rates.',
            image: 'https://images.unsplash.com/photo-1538108149393-fbbd81895907?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 6,
            name: 'Charité - Universitätsmedizin',
            city: 'Berlin, Germany',
            specialty: 'Neurology',
            rating: 4.8,
            costEstimate: '$12,000 - $18,000',
            description: 'Europe\'s largest university clinic, famous for neurosurgery.',
            image: 'https://images.unsplash.com/photo-1632833239869-a37e3a5806d2?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 7,
            name: 'Fortis Memorial Research',
            city: 'Gurgaon, India',
            specialty: 'Oncology',
            rating: 4.6,
            costEstimate: '$6,000 - $9,000',
            description: 'Advanced cancer care with modern radiation therapy units.',
            image: 'https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 8,
            name: 'Gleneagles Hospital',
            city: 'Singapore',
            specialty: 'Gastroenterology',
            rating: 4.75,
            costEstimate: '$10,000 - $15,000',
            description: 'Premier facility for digestive and liver diseases.',
            image: 'https://images.unsplash.com/photo-1596541223130-5d31a73fb6c6?auto=format&fit=crop&q=80&w=600'
        },
        {
            id: 9,
            name: 'Medanta - The Medicity',
            city: 'Gurgaon, India',
            specialty: 'Liver Transplant',
            rating: 4.7,
            costEstimate: '$24,000 - $30,000',
            description: 'Renowned institute for liver transplantation and regenerative medicine.',
            image: 'https://images.unsplash.com/photo-1586773860418-d37222d8fce3?auto=format&fit=crop&q=80&w=600'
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
