import { ref } from 'vue'

export function useAiRecoveryCoach() {
    const dailyTip = ref('')

    const getDailyTip = () => {
        dailyTip.value = "Remember to stay hydrated and take short walks every 2 hours."
    }

    return {
        dailyTip,
        getDailyTip
    }
}
