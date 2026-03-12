<template>
  <div class="relative min-h-screen flex flex-col items-center justify-center overflow-hidden">
    <!-- StarBackground moved to App.vue -->
    <Header />

    <main class="relative z-10 flex flex-col items-center text-center px-4 mt-16">
      <div class="mb-8 animate-fade-in-up">
        <h1 class="text-6xl md:text-8xl font-title text-gold-gradient bg-clip-text text-transparent mb-4 drop-shadow-lg title-breathe">
          塔罗牌 AI 占卜
        </h1>
        <p class="text-xl md:text-2xl text-text-secondary font-light tracking-widest uppercase">
          探索内心的指引
        </p>
      </div>

      <div class="mt-12 animate-fade-in-up delay-200">
        <button
          @click="$router.push('/select')"
          class="btn-shimmer group relative px-12 py-4 bg-transparent border-2 border-gold-primary text-gold-primary font-title text-xl tracking-wider rounded-sm overflow-hidden transition-all duration-300 hover:text-mystical-dark hover:scale-105 shadow-glow-gold"
        >
          <span class="btn-fill absolute inset-0 w-full h-full bg-gold-primary transform -translate-x-full group-hover:translate-x-0 transition-transform duration-300 ease-out"></span>
          <span class="relative z-10">开始占卜</span>
        </button>
      </div>

      <!-- Feature Cards -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mt-24 max-w-6xl w-full px-4 animate-fade-in-up delay-500">
        <div class="feature-card p-6 border border-white/10 rounded-xl bg-white/5 backdrop-blur-sm hover:bg-white/10 transition-all duration-300">
          <div class="feature-icon mb-4">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="w-10 h-10 text-gold-primary">
              <circle cx="12" cy="12" r="10"/>
              <circle cx="12" cy="12" r="4"/>
              <path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>
            </svg>
          </div>
          <h3 class="text-xl font-bold text-gold-light mb-2">AI 深度解读</h3>
          <p class="text-text-secondary text-sm">结合古老智慧与现代 AI 技术，提供精准、个性化的牌义解析。</p>
        </div>
        <div class="feature-card p-6 border border-white/10 rounded-xl bg-white/5 backdrop-blur-sm hover:bg-white/10 transition-all duration-300">
          <div class="feature-icon mb-4">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="w-10 h-10 text-gold-primary">
              <rect x="3" y="4" width="7" height="10" rx="1"/>
              <rect x="14" y="4" width="7" height="10" rx="1"/>
              <rect x="8.5" y="10" width="7" height="10" rx="1"/>
            </svg>
          </div>
          <h3 class="text-xl font-bold text-gold-light mb-2">多种经典牌阵</h3>
          <p class="text-text-secondary text-sm">包含单张牌、时间之流、凯尔特十字等经典牌阵，满足不同问题需求。</p>
        </div>
        <div class="feature-card p-6 border border-white/10 rounded-xl bg-white/5 backdrop-blur-sm hover:bg-white/10 transition-all duration-300">
          <div class="feature-icon mb-4">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="w-10 h-10 text-gold-primary">
              <circle cx="12" cy="12" r="2"/>
              <circle cx="12" cy="5" r="1"/>
              <circle cx="19" cy="12" r="1"/>
              <circle cx="12" cy="19" r="1"/>
              <circle cx="5" cy="12" r="1"/>
              <circle cx="17" cy="7" r="0.5"/>
              <circle cx="17" cy="17" r="0.5"/>
              <circle cx="7" cy="17" r="0.5"/>
              <circle cx="7" cy="7" r="0.5"/>
            </svg>
          </div>
          <h3 class="text-xl font-bold text-gold-light mb-2">沉浸式体验</h3>
          <p class="text-text-secondary text-sm">神秘唯美的视觉设计与流畅的交互动画，带你进入专注的冥想空间。</p>
        </div>
      </div>
    </main>

    <Footer />
  </div>
</template>

<script setup lang="ts">
import Header from '../components/layout/Header.vue';
import Footer from '../components/layout/Footer.vue';
</script>

<style scoped>
.text-gold-gradient {
  background: linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%);
  -webkit-background-clip: text;
  background-clip: text;
}

.delay-200 {
  animation-delay: 200ms;
}

.delay-500 {
  animation-delay: 500ms;
}

.animate-fade-in-up {
  animation: fadeInUp 1s ease-out forwards;
  opacity: 0;
  transform: translateY(20px);
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 标题呼吸效果 */
.title-breathe {
  animation: breathe 4s ease-in-out infinite, fadeInUp 1s ease-out forwards;
}

@keyframes breathe {
  0%, 100% {
    opacity: 0.9;
    text-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
    filter: brightness(1);
  }
  50% {
    opacity: 1;
    text-shadow: 0 0 30px rgba(212, 175, 55, 0.6),
                 0 0 50px rgba(212, 175, 55, 0.4);
    filter: brightness(1.1);
  }
}

/* 金色流光按钮效果 */
.btn-shimmer {
  position: relative;
}

.btn-shimmer::before {
  content: '';
  position: absolute;
  top: -2px;
  left: -2px;
  right: -2px;
  bottom: -2px;
  background: linear-gradient(
    90deg,
    transparent 0%,
    transparent 30%,
    rgba(255, 255, 255, 0.8) 50%,
    transparent 70%,
    transparent 100%
  );
  background-size: 200% 100%;
  border-radius: inherit;
  animation: shimmer 3s linear infinite;
  pointer-events: none;
  z-index: -1;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.btn-shimmer:hover::before {
  opacity: 1;
}

@keyframes shimmer {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}

/* 按钮边框发光动画 */
.btn-shimmer::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  padding: 2px;
  background: linear-gradient(
    135deg,
    #d4af37,
    #f4e4bc,
    #d4af37,
    #f4e4bc,
    #d4af37
  );
  background-size: 300% 300%;
  -webkit-mask:
    linear-gradient(#fff 0 0) content-box,
    linear-gradient(#fff 0 0);
  mask:
    linear-gradient(#fff 0 0) content-box,
    linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  animation: border-glow 4s ease infinite;
  pointer-events: none;
}

@keyframes border-glow {
  0%, 100% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
}
</style>