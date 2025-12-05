import { defineStore } from 'pinia'
import { ref } from 'vue'

export const usePatientStore = defineStore('patient', () => {
    const patientProfile = ref({
        name: 'Sairam Achanta',
        age: 30,
        medicalHistory: [],
        uploadedReports: []
    })

    const loading = ref(false)

    const uploadReport = async (file) => {
        loading.value = true
        // Simulate upload
        await new Promise(resolve => setTimeout(resolve, 1000))
        patientProfile.value.uploadedReports.push({
            name: file.name,
            date: new Date().toLocaleDateString(),
            status: 'Analyzed'
        })
        loading.value = false
    }

    return {
        patientProfile,
        loading,
        uploadReport
    }
})
