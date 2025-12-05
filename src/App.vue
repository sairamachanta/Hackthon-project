<template>
  <div class="flex h-screen bg-gray-50 font-sans">
    <!-- Sidebar -->
    <aside class="w-64 bg-slate-900 text-white flex flex-col shadow-xl">
      <div class="p-6 border-b border-gray-800">
        <h1 class="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-indigo-400">MedTravel AI</h1>
        <p class="text-xs text-gray-400 mt-1">Your Medical Concierge</p>
      </div>
      
      <nav class="flex-1 overflow-y-auto py-4">
        <ul class="space-y-1">
          <li v-for="item in navItems" :key="item.path">
            <router-link 
              :to="item.path" 
              class="flex items-center px-6 py-3 text-sm font-medium transition-colors hover:bg-white/10"
              active-class="bg-indigo-600 text-white border-r-4 border-indigo-400"
            >
              <span class="mr-3 text-lg">{{ item.icon }}</span>
              {{ item.name }}
            </router-link>
          </li>
        </ul>
      </nav>
      
      <div class="p-4 border-t border-gray-800">
        <div class="flex items-center p-2 rounded-lg bg-gray-800">
          <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-indigo-500 to-purple-500 flex items-center justify-center text-xs font-bold">SA</div>
          <div class="ml-3">
             <p class="text-sm font-medium">Sairam Achanta</p>
             <p class="text-xs text-gray-400">Premium Member</p>
          </div>
        </div>
      </div>
    </aside>

    <!-- Main Content -->
    <main class="flex-1 overflow-auto">
      <div class="container mx-auto p-8 max-w-7xl">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </div>
    </main>
  </div>
</template>

<script setup>
const navItems = [
  { name: 'Dashboard', path: '/dashboard', icon: '📊' },
  { name: 'Travel Planner', path: '/travel-planner', icon: '✈️' },
  { name: 'Services Directory', path: '/services', icon: '🩺' },
  { name: 'Find Hospital', path: '/hospitals', icon: '🏥' },
  { name: 'Recovery Care', path: '/recovery', icon: '❤️' },
  { name: 'AI Assistant', path: '/assistant', icon: '🤖' }
]
</script>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
