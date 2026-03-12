<script setup lang="ts">
import { ref } from 'vue'

// 使用 defineProps 定义属性，但不需要显式导入 defineProps (Vue 3 宏)
defineProps<{
  title?: string
}>()

const isMobileMenuOpen = ref(false)

const toggleMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value
}
</script>

<template>
  <header class="w-full h-16 bg-gradient-to-r from-[#1a0a2e] to-[#0d1b2a] border-b border-[#d4af37]/30 flex items-center justify-between px-4 md:px-8 relative z-50 shadow-lg">
    <!-- Logo -->
    <div class="flex items-center space-x-3">
      <div class="logo-container w-8 h-8 rounded-full bg-[#d4af37] flex items-center justify-center shadow-[0_0_10px_rgba(212,175,55,0.5)]">
        <span class="text-[#1a0a2e] font-bold text-lg">T</span>
      </div>
      <h1 class="text-xl md:text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-[#d4af37] to-[#f4e4bc] tracking-wider">
        神秘塔罗
      </h1>
    </div>

    <!-- Navigation Desktop -->
    <nav class="hidden md:flex space-x-8">
      <a href="#" class="text-[#f4e4bc] hover:text-[#d4af37] transition-colors duration-300 font-medium">首页</a>
      <a href="#" class="text-[#f4e4bc] hover:text-[#d4af37] transition-colors duration-300 font-medium">牌阵选择</a>
      <a href="#" class="text-[#f4e4bc] hover:text-[#d4af37] transition-colors duration-300 font-medium">关于</a>
    </nav>

    <!-- Mobile Menu Button -->
    <button 
      class="md:hidden text-[#d4af37] hover:text-[#f4e4bc] focus:outline-none z-50 relative"
      @click="toggleMenu"
      aria-label="Toggle menu"
      :aria-expanded="isMobileMenuOpen"
      aria-controls="mobile-menu"
    >
      <svg v-if="!isMobileMenuOpen" xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
      </svg>
      <svg v-else xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
      </svg>
    </button>

    <!-- Mobile Menu Overlay & Panel -->
    <div 
      id="mobile-menu"
      class="fixed inset-0 z-40 md:hidden flex justify-end transition-opacity duration-300"
      :class="isMobileMenuOpen ? 'pointer-events-auto' : 'pointer-events-none opacity-0'"
    >
      <!-- Backdrop -->
      <div 
        class="absolute inset-0 bg-black/50 backdrop-blur-sm transition-opacity duration-300"
        :class="isMobileMenuOpen ? 'opacity-100' : 'opacity-0'"
        @click="isMobileMenuOpen = false"
      ></div>

      <!-- Sliding Panel -->
      <div 
        class="relative w-64 h-full bg-[#1a0a2e] border-l border-[#d4af37]/30 shadow-2xl transform transition-transform duration-300 ease-in-out pt-20 px-6"
        :class="isMobileMenuOpen ? 'translate-x-0' : 'translate-x-full'"
      >
        <nav class="flex flex-col space-y-6">
          <a href="#" class="text-lg text-[#f4e4bc] hover:text-[#d4af37] border-b border-[#d4af37]/10 pb-2 transition-colors">首页</a>
          <a href="#" class="text-lg text-[#f4e4bc] hover:text-[#d4af37] border-b border-[#d4af37]/10 pb-2 transition-colors">牌阵选择</a>
          <a href="#" class="text-lg text-[#f4e4bc] hover:text-[#d4af37] border-b border-[#d4af37]/10 pb-2 transition-colors">关于</a>
        </nav>
      </div>
    </div>
  </header>
</template>

<style scoped>
/* Logo 旋转脉冲效果 */
.logo-container {
  animation: logo-pulse 8s ease-in-out infinite;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.logo-container:hover {
  transform: rotate(15deg) scale(1.15);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.8);
}

@keyframes logo-pulse {
  0%, 100% {
    transform: rotate(0deg) scale(1);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
  }
  25% {
    transform: rotate(8deg) scale(1.05);
    box-shadow: 0 0 15px rgba(212, 175, 55, 0.7);
  }
  50% {
    transform: rotate(0deg) scale(1);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
  }
  75% {
    transform: rotate(-8deg) scale(1.05);
    box-shadow: 0 0 15px rgba(212, 175, 55, 0.7);
  }
}

/* 减弱动画偏好 */
@media (prefers-reduced-motion: reduce) {
  .logo-container {
    animation: none;
  }

  .logo-container:hover {
    transform: scale(1.1);
  }
}
</style>
