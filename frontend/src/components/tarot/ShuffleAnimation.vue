<template>
  <div ref="shuffleContainer" class="shuffle-container">
    <!-- 3D牌组容器 -->
    <div class="deck-3d-wrapper">
      <div
        v-for="i in displayCardCount"
        :key="i"
        :ref="(el: any) => setCardRef(i, el)"
        class="shuffle-card"
        :style="{ '--card-index': i }"
      >
        <div class="shuffle-card-back">
          <!-- 卡背图案 -->
          <div class="card-back-pattern">
            <div class="card-back-border"></div>
            <div class="card-back-inner">
              <svg viewBox="0 0 100 100" class="card-back-symbol">
                <circle cx="50" cy="50" r="30" fill="none" stroke="currentColor" stroke-width="1.5"/>
                <path d="M50 20 L50 80 M20 50 L80 50" stroke="currentColor" stroke-width="1"/>
                <circle cx="50" cy="50" r="15" fill="none" stroke="currentColor" stroke-width="1"/>
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 魔法粒子效果 -->
    <div class="magic-particles">
      <div v-for="n in 20" :key="`particle-${n}`"
           class="particle"
           :style="{ '--delay': `${n * 0.15}s`, '--x': `${Math.random() * 100}%` }">
      </div>
    </div>

    <!-- 洗牌提示文字 -->
    <div class="shuffle-text">
      <span class="shuffle-text-main">{{ shuffleText }}</span>
      <span class="shuffle-text-sub">请默念你的问题</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount, computed } from 'vue'
import gsap from 'gsap'
import { audioManager } from '@/utils/audio'

// 动画配置常量
const ANIMATION_CONFIG = {
  COMPLETE_DELAY: 300,
  MOUNT_DELAY: 200,
  MAX_VISIBLE_CARDS: 30,
  PARTICLE_COUNT: 20,
  SPREAD_RANGE_DESKTOP: 300, // 文档要求 300px
  SPREAD_RANGE_MOBILE: 180,
} as const

const props = withDefaults(defineProps<{
  cardCount?: number
  autoPlay?: boolean
}>(), {
  cardCount: 78,
  autoPlay: true
})

const emit = defineEmits<{
  complete: []
}>()

// 显示的卡牌数量（为了性能，只显示部分）
const displayCardCount = computed(() => Math.min(props.cardCount, ANIMATION_CONFIG.MAX_VISIBLE_CARDS))

const shuffleContainer = ref<HTMLElement>()
const cardRefs = ref<(HTMLElement | null)[]>([])
const shuffleText = ref('洗牌中...')
let timeline: gsap.core.Timeline | null = null

// 检查用户是否偏好减少动画
const prefersReducedMotion = typeof window !== 'undefined'
  ? window.matchMedia('(prefers-reduced-motion: reduce)').matches
  : false

const setCardRef = (index: number, el: Element | null) => {
  if (el) {
    cardRefs.value[index - 1] = el as HTMLElement
  }
}

const getSpreadRange = () => {
  const isMobile = window.innerWidth < 768
  return isMobile ? ANIMATION_CONFIG.SPREAD_RANGE_MOBILE : ANIMATION_CONFIG.SPREAD_RANGE_DESKTOP
}

const startShuffle = () => {
  if (!shuffleContainer.value) return

  // 如果用户偏好减少动画，简化处理
  if (prefersReducedMotion) {
    shuffleText.value = '完成!'
    setTimeout(() => emit('complete'), ANIMATION_CONFIG.COMPLETE_DELAY)
    return
  }

  // 清理之前的动画
  if (timeline) {
    timeline.kill()
  }

  const cards = cardRefs.value.filter((el): el is HTMLElement => el !== null)
  const spreadRange = getSpreadRange()

  const tl = gsap.timeline({
    onStart: () => {
      audioManager.playSfx('shuffle')
    },
    onComplete: () => {
      shuffleText.value = '完成!'
      setTimeout(() => {
        emit('complete')
      }, ANIMATION_CONFIG.COMPLETE_DELAY)
    }
  })

  timeline = tl

  // 初始化卡牌堆叠状态
  gsap.set(cards, {
    x: 0,
    y: (i) => i * 0.3,
    z: (i) => -i * 2,
    rotationX: 0,
    rotationY: 0,
    rotationZ: 0,
    force3D: true
  })

  // 1. 牌组整体抬起并旋转
  tl.to(shuffleContainer.value.querySelector('.deck-3d-wrapper'), {
    rotateY: 360,
    rotateX: 15,
    duration: 1.2,
    ease: 'power2.inOut'
  })

  // 1.5 螺旋洗牌 (Spiral Shuffle)
  tl.to(cards, {
    x: (i) => Math.cos(i * 0.5) * spreadRange * 0.8,
    y: (i) => Math.sin(i * 0.5) * spreadRange * 0.8,
    z: (i) => i * 5,
    rotationZ: (i) => i * 20,
    duration: 1.5,
    stagger: {
      each: 0.01,
      from: 'center'
    },
    ease: 'power2.inOut'
  }, '-=0.5')

  // 2. 卡牌向四周散开（Scatter）- 爆炸效果
  tl.to(cards, {
    x: () => gsap.utils.random(-spreadRange * 1.2, spreadRange * 1.2),
    y: () => gsap.utils.random(-spreadRange * 0.8, spreadRange * 0.8),
    z: () => gsap.utils.random(-200, 200),
    rotationX: () => gsap.utils.random(-180, 180),
    rotationY: () => gsap.utils.random(-180, 180),
    rotationZ: () => gsap.utils.random(-180, 180),
    scale: 0.8,
    duration: 0.8,
    ease: 'power3.out'
  })

  // 3. 短暂悬停
  tl.to({}, { duration: 0.3 })

  // 4. 更新文字状态
  tl.call(() => { shuffleText.value = '聚合中...' })

  // 5. 卡牌聚合回中心
  tl.to(cards, {
    x: 0,
    y: (i) => i * 0.5,
    z: (i) => -i * 3,
    rotationX: 0,
    rotationY: 0,
    rotationZ: 0,
    duration: 0.7,
    stagger: {
      each: 0.015,
      from: 'edges'
    },
    ease: 'power3.in'
  })

  // 6. 最终整理动画
  tl.to(shuffleContainer.value.querySelector('.deck-3d-wrapper'), {
    rotateY: 0,
    rotateX: 0,
    duration: 0.4,
    ease: 'power2.out'
  }, '-=0.3')
}

// 在组件挂载时自动播放动画
onMounted(() => {
  if (props.autoPlay) {
    setTimeout(() => {
      startShuffle()
    }, ANIMATION_CONFIG.MOUNT_DELAY)
  }
})

// 组件卸载时清理动画
onBeforeUnmount(() => {
  if (timeline) {
    timeline.kill()
    timeline = null
  }
})

// 暴露方法给父组件
defineExpose({ startShuffle })
</script>

<style scoped>
.shuffle-container {
  position: relative;
  width: 100%;
  height: 600px;
  display: flex;
  align-items: center;
  justify-content: center;
  perspective: 1500px;
  overflow: hidden;
}

/* 3D牌组容器 */
.deck-3d-wrapper {
  position: relative;
  width: 160px;
  height: 260px;
  transform-style: preserve-3d;
}

.shuffle-card {
  position: absolute;
  width: 160px;
  height: 260px;
  top: 50%;
  left: 50%;
  margin-left: -80px;
  margin-top: -130px;
  transform-style: preserve-3d;
  backface-visibility: hidden;
}

.shuffle-card-back {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%);
  border: 2px solid #d4af37;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow:
    0 4px 8px rgba(0, 0, 0, 0.4),
    0 0 20px rgba(212, 175, 55, 0.1),
    inset 0 0 30px rgba(0, 0, 0, 0.3);
  overflow: hidden;
}

/* 卡背图案 */
.card-back-pattern {
  width: 90%;
  height: 94%;
  position: relative;
}

.card-back-border {
  position: absolute;
  inset: 0;
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 8px;
}

.card-back-inner {
  position: absolute;
  inset: 8px;
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(ellipse at center, rgba(45, 27, 78, 0.5) 0%, transparent 70%);
}

.card-back-symbol {
  width: 60%;
  height: 60%;
  color: rgba(212, 175, 55, 0.4);
}

/* 魔法粒子 */
.magic-particles {
  position: absolute;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
}

.particle {
  position: absolute;
  width: 4px;
  height: 4px;
  background: #d4af37;
  border-radius: 50%;
  left: var(--x);
  bottom: -10px;
  opacity: 0;
  animation: float-up 3s ease-in-out infinite;
  animation-delay: var(--delay);
  box-shadow: 0 0 6px #d4af37;
}

@keyframes float-up {
  0% {
    opacity: 0;
    transform: translateY(0) scale(0);
  }
  10% {
    opacity: 1;
    transform: translateY(-20px) scale(1);
  }
  90% {
    opacity: 0.5;
    transform: translateY(-500px) scale(0.5);
  }
  100% {
    opacity: 0;
    transform: translateY(-600px) scale(0);
  }
}

/* 洗牌文字 */
.shuffle-text {
  position: absolute;
  bottom: 40px;
  left: 50%;
  transform: translateX(-50%);
  text-align: center;
  z-index: 10;
}

.shuffle-text-main {
  display: block;
  color: #d4af37;
  font-size: 1.75rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  animation: pulse 2s ease-in-out infinite;
  text-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.shuffle-text-sub {
  display: block;
  color: rgba(244, 228, 188, 0.7);
  font-size: 1rem;
  margin-top: 8px;
  letter-spacing: 0.2em;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.6; }
}

/* 响应式 - 平板 */
@media (max-width: 1024px) {
  .shuffle-container {
    height: 550px;
  }

  .deck-3d-wrapper {
    width: 140px;
    height: 228px;
  }

  .shuffle-card {
    width: 140px;
    height: 228px;
    margin-left: -70px;
    margin-top: -114px;
  }
}

/* 响应式 - 移动端 */
@media (max-width: 768px) {
  .shuffle-container {
    height: 480px;
    perspective: 1000px;
  }

  .deck-3d-wrapper {
    width: 120px;
    height: 195px;
  }

  .shuffle-card {
    width: 120px;
    height: 195px;
    margin-left: -60px;
    margin-top: -97px;
  }

  .shuffle-text-main {
    font-size: 1.4rem;
  }

  .shuffle-text-sub {
    font-size: 0.875rem;
  }

  .shuffle-text {
    bottom: 50px;
  }
}

/* 响应式 - 小屏手机 */
@media (max-width: 480px) {
  .shuffle-container {
    height: 420px;
  }

  .deck-3d-wrapper {
    width: 100px;
    height: 163px;
  }

  .shuffle-card {
    width: 100px;
    height: 163px;
    margin-left: -50px;
    margin-top: -81px;
  }

  .shuffle-text-main {
    font-size: 1.2rem;
  }
}
</style>
