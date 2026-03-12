<template>
  <div class="app-container" @click.once="initAudio">
    <!-- 全局背景组件，常驻不销毁 -->
    <StarBackground />
    
    <!-- 音频控制按钮 -->
    <button 
      class="fixed top-4 right-4 z-50 p-3 rounded-full bg-mystical-purple/50 border border-gold-primary/30 text-gold-light hover:bg-gold-primary/20 hover:scale-105 transition-all duration-300 backdrop-blur-sm"
      @click.stop="toggleSound"
    >
      <Volume2Icon v-if="!isMuted" :size="20" />
      <VolumeXIcon v-else :size="20" />
    </button>
    
    <!-- 路由视图 -->
    <router-view v-slot="{ Component }">
      <transition name="fade" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>
  </div>
</template>

<script setup lang="ts">
import StarBackground from './components/common/StarBackground.vue';
import { audioManager } from './utils/audio';
import { Volume2Icon, VolumeXIcon } from 'lucide-vue-next';

const isMuted = audioManager.isMutedState;

const initAudio = () => {
  audioManager.playBgm();
};

const toggleSound = () => {
  audioManager.toggleMute();
};
</script>

<style>
/* Global Styles */
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;600&family=Noto+Serif+SC:wght@400;700&family=Noto+Sans+SC:wght@300;400;500&display=swap');

html, body {
  margin: 0;
  padding: 0;
  background-color: #1a0a2e;
  color: #f4e4bc;
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  overflow-x: hidden;
  height: 100%;
}

#app {
  height: 100%;
}

.app-container {
  position: relative;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

h1, h2, h3, h4, h5, h6 {
  font-family: 'Playfair Display', 'Noto Serif SC', serif;
}

/* 页面切换动画 */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.5s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* 美化全局滚动条 */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: rgba(26, 10, 46, 0.5); 
}
 
::-webkit-scrollbar-thumb {
  background: rgba(45, 27, 78, 0.8); 
  border-radius: 4px;
  border: 1px solid rgba(212, 175, 55, 0.3);
}

::-webkit-scrollbar-thumb:hover {
  background: rgba(212, 175, 55, 0.6); 
}

/* 针对 Firefox 的滚动条样式 */
* {
  scrollbar-width: thin;
  scrollbar-color: rgba(212, 175, 55, 0.3) rgba(26, 10, 46, 0.5);
}
</style>