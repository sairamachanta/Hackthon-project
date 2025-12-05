<template>
  <div class="h-[calc(100vh-140px)] flex flex-col">
    <div class="text-center mb-6">
         <h1 class="text-3xl font-bold text-gray-900">Global AI Assistant</h1>
         <p class="text-gray-500">24/7 Support for all your medical tourism needs</p>
    </div>
    
    <div class="flex-1 max-w-4xl mx-auto w-full">
        <ChatWidget class="h-full" />
    </div>
  </div>
</template>

<script setup>
import ChatWidget from '../components/ChatWidget.vue'
</script>
