<template>
  <div class="draw-animation-container" ref="containerRef">
    <!-- Canvas 粒子层 -->
    <canvas
      ref="particleCanvas"
      class="particle-canvas"
    ></canvas>

    <!-- 飞行中的卡牌 -->
    <div
      v-for="(_, index) in animatingCards"
      :key="`animating-${index}`"
      :ref="(el) => setCardRef(el, index)"
      class="flying-card"
      :style="getCardStyle(index)"
    >
      <!-- 始终显示卡背，避免加载卡面图片导致的闪烁 -->
      <div class="tarot-card-back">
        <div class="card-back-pattern"></div>
      </div>

      <!-- 金色拖尾粒子效果（CSS备用） -->
      <div
        v-if="showTrail && !canvasSupported"
        class="card-trail"
        :style="getTrailStyle(index)"
      ></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount, nextTick } from 'vue'
import { gsap } from 'gsap'
import type { DrawAnimationCard, AnimationTarget } from '@/types'

// 粒子系统配置 (优化性能：减少数量)
const PARTICLE_CONFIG = {
  COUNT: 20, // 降至20
  COLORS: ['#d4af37', '#c77dff', '#70c1b3'],
  MIN_SIZE: 2,
  MAX_SIZE: 5,
  TRAIL_LENGTH: 8, // 缩短拖尾
  SPAWN_RATE: 1, // 每帧生成1个
} as const

// 粒子接口
interface Particle {
  x: number
  y: number
  vx: number
  vy: number
  size: number
  color: string
  alpha: number
  decay: number
  trail: { x: number; y: number }[]
}

interface Props {
  cards: DrawAnimationCard[]
  targets: AnimationTarget[]
  startPositions?: AnimationTarget[]
  duration?: number
  staggerDelay?: number
  showTrail?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  duration: 0.8,
  staggerDelay: 0.2,
  showTrail: true
})

const emit = defineEmits<{
  cardArrived: [index: number]
  complete: []
}>()

const containerRef = ref<HTMLElement | null>(null)
const particleCanvas = ref<HTMLCanvasElement | null>(null)
const cardRefs = ref<(HTMLElement | null)[]>([])
const animatingCards = ref<DrawAnimationCard[]>([])
// 使用普通变量存储 GSAP timeline，避免 Vue Proxy 干扰 GSAP 内部回调
let timeline: gsap.core.Timeline | null = null
const canvasSupported = ref(true)

// 性能优化状态
const prefersReducedMotion = ref(false)
let containerRectCache: DOMRect | null = null

// 粒子系统状态
let particles: Particle[] = []
let animationFrameId: number | null = null
let ctx: CanvasRenderingContext2D | null = null
// 使用 Map 优化稀疏数组访问，或者直接用定长数组
let cardPositions: { x: number; y: number }[] = []

// 检查 Canvas 支持和减弱动画偏好
const checkCapabilities = (): boolean => {
  // 检查减弱动画偏好
  const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)')
  prefersReducedMotion.value = mediaQuery.matches
  
  if (prefersReducedMotion.value) {
    canvasSupported.value = false
    return false
  }

  const canvas = document.createElement('canvas')
  const supported = !!(canvas.getContext && canvas.getContext('2d'))
  canvasSupported.value = supported
  return supported
}

// 初始化粒子 Canvas
const initParticleCanvas = () => {
  if (!particleCanvas.value || !containerRef.value) return

  const canvas = particleCanvas.value
  const container = containerRef.value
  // 缓存容器尺寸
  containerRectCache = container.getBoundingClientRect()
  const rect = containerRectCache

  canvas.width = rect.width
  canvas.height = rect.height

  ctx = canvas.getContext('2d')
  if (!ctx) {
    canvasSupported.value = false
    return
  }
  
  // 优化：设置 globalCompositeOperation 可能提高混合性能
  // ctx.globalCompositeOperation = 'lighter' // 可选，视效果而定

  particles = []
}

const createParticle = (x: number, y: number): Particle => {
  const angle = Math.random() * Math.PI * 2
  const speed = 1 + Math.random() * 2 // 稍微降低速度
  const colorIndex = Math.floor(Math.random() * PARTICLE_CONFIG.COLORS.length)

  return {
    x,
    y,
    vx: Math.cos(angle) * speed,
    vy: Math.sin(angle) * speed,
    size: PARTICLE_CONFIG.MIN_SIZE + Math.random() * (PARTICLE_CONFIG.MAX_SIZE - PARTICLE_CONFIG.MIN_SIZE),
    color: PARTICLE_CONFIG.COLORS[colorIndex],
    alpha: 0.8 + Math.random() * 0.2,
    decay: 0.02 + Math.random() * 0.02, // 加快衰减
    trail: []
  }
}

const updateParticles = () => {
  // 优化：倒序遍历以便安全移除
  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i]
    
    // 保存轨迹
    p.trail.unshift({ x: p.x, y: p.y })
    if (p.trail.length > PARTICLE_CONFIG.TRAIL_LENGTH) {
      p.trail.pop()
    }

    p.x += p.vx
    p.y += p.vy
    p.vy += 0.05
    p.vx *= 0.99
    p.vy *= 0.99
    p.alpha -= p.decay

    if (p.alpha <= 0) {
      particles.splice(i, 1)
    }
  }
}

const renderParticles = () => {
  if (!ctx || !particleCanvas.value) return

  // 优化：只使用 clearRect，不使用 fillRect 覆盖半透明层（虽然那样有拖尾效果，但性能开销大）
  // 如果想要拖尾效果，可以用 globalAlpha 配合 drawImage 或保留 fillRect 但控制频率
  // 这里为了性能，完全清除
  ctx.clearRect(0, 0, particleCanvas.value.width, particleCanvas.value.height)

  // 批量绘制优化：按颜色分组绘制可以减少状态切换，但这里粒子少，直接绘制即可
  // 或者使用 Path2D
  
  particles.forEach(p => {
    // 绘制轨迹
    if (p.trail.length > 1) {
      ctx!.beginPath()
      ctx!.moveTo(p.trail[0].x, p.trail[0].y)
      for (let i = 1; i < p.trail.length; i++) {
        ctx!.lineTo(p.trail[i].x, p.trail[i].y)
      }
      ctx!.strokeStyle = p.color
      ctx!.lineWidth = p.size * 0.5
      ctx!.globalAlpha = p.alpha * 0.3
      ctx!.stroke()
    }

    // 绘制粒子
    ctx!.beginPath()
    ctx!.arc(p.x, p.y, p.size, 0, Math.PI * 2)
    ctx!.fillStyle = p.color
    ctx!.globalAlpha = p.alpha
    ctx!.fill()
  })
}

const particleAnimationLoop = () => {
  if (prefersReducedMotion.value) return

  // 在卡牌位置生成新粒子
  // 优化：限制总粒子数，避免无限增长
  if (particles.length < PARTICLE_CONFIG.COUNT) {
    cardPositions.forEach(pos => {
      // 检查 pos 是否有效
      if (pos) { 
        for (let i = 0; i < PARTICLE_CONFIG.SPAWN_RATE; i++) {
            const offsetX = (Math.random() - 0.5) * 40 // 减小范围
            const offsetY = (Math.random() - 0.5) * 60
            particles.push(createParticle(pos.x + offsetX, pos.y + offsetY))
        }
      }
    })
  }

  updateParticles()
  renderParticles()

  animationFrameId = requestAnimationFrame(particleAnimationLoop)
}

const startParticleAnimation = () => {
  if (!canvasSupported.value || prefersReducedMotion.value) return

  initParticleCanvas()
  cardPositions = []
  particleAnimationLoop()
}

const stopParticleAnimation = () => {
  if (animationFrameId !== null) {
    cancelAnimationFrame(animationFrameId)
    animationFrameId = null
  }
  particles = []
  cardPositions = []
  containerRectCache = null

  if (ctx && particleCanvas.value) {
    ctx.clearRect(0, 0, particleCanvas.value.width, particleCanvas.value.height)
  }
}

const updateCardPosition = (index: number, x: number, y: number) => {
  // 使用缓存的 dimensions
  if (!containerRectCache && containerRef.value) {
    containerRectCache = containerRef.value.getBoundingClientRect()
  }
  
  if (!containerRectCache) return

  const canvasX = containerRectCache.width / 2 + x
  const canvasY = containerRectCache.height / 2 + y

  if (!cardPositions[index]) {
    cardPositions[index] = { x: canvasX, y: canvasY }
  } else {
    cardPositions[index].x = canvasX
    cardPositions[index].y = canvasY
  }
}

const setCardRef = (el: any, index: number) => {
  if (el) {
    cardRefs.value[index] = el as HTMLElement
  }
}

const getCardStyle = (index: number): Record<string, string | number> => {
  return {
    width: '128px',
    height: '208px',
    position: 'absolute' as const,
    top: '0',
    left: '0',
    zIndex: 1000 + index,
    // 初始隐藏，由 GSAP 控制显示
    visibility: 'visible'
  }
}

const getTrailStyle = (index: number) => {
  return {
    animationDelay: `${index * props.staggerDelay}s`
  }
}

const startAnimation = () => {
  if (!validateProps()) return

  if (!containerRef.value) {
    console.warn('DrawAnimation: 容器未挂载')
    emit('complete')
    return
  }

  // 缓存容器尺寸
  containerRectCache = containerRef.value.getBoundingClientRect()

  console.log('DrawAnimation.startAnimation called', {
    cardsLen: props.cards.length,
    targetsLen: props.targets.length
  })

  if (props.cards.length === 0 || props.targets.length === 0) {
    console.log('DrawAnimation: No cards or targets, emitting complete')
    emit('complete')
    return
  }

  stopAnimation()
  // 重置 cardRefs 确保干净状态
  cardRefs.value = []
  animatingCards.value = [...props.cards]

  if (props.showTrail && canvasSupported.value && !prefersReducedMotion.value) {
    startParticleAnimation()
  }

  // 等待 refs 就绪的轮询函数
  const waitForRefs = (retries: number = 50) => {
    // 确保元素存在且已连接到DOM
    const validCount = cardRefs.value.filter(el => el && el.isConnected).length
    const expectedCount = animatingCards.value.length

    console.log(`DrawAnimation.waitForRefs: ${validCount}/${expectedCount}, retries=${retries}`)

    if (validCount >= expectedCount && validCount > 0) {
      // refs 已就绪，创建时间线
      console.log('DrawAnimation: refs ready, creating timeline')
      createTimeline()
    } else if (retries > 0) {
      // 继续等待，每 ~16ms 检查一次
      requestAnimationFrame(() => waitForRefs(retries - 1))
    } else {
      // 超时，直接完成
      console.warn(`DrawAnimation: 等待 refs 超时 (found ${validCount}/${expectedCount})，直接完成`)
      emit('complete')
    }
  }

  // 使用 setTimeout 而不是 nextTick，确保足够的渲染时间
  setTimeout(() => {
    waitForRefs()
  }, 20)
}

const createTimeline = () => {
  const count = Math.min(props.cards.length, props.targets.length)

  // 检查是否有有效的卡牌元素
  // 注意: cardRefs 是稀疏数组，需要检查实际元素数量
  const validCardCount = cardRefs.value.filter(el => el !== null && el !== undefined).length

  console.log('DrawAnimation.createTimeline', { count, validCardCount })

  if (validCardCount === 0 || count === 0) {
    console.log('DrawAnimation: No valid cards, emitting complete')
    emit('complete')
    return
  }

  let addedAnimations = 0

  timeline = gsap.timeline({
    onStart: () => {
      console.log('DrawAnimation: timeline started')
    },
    onComplete: () => {
      console.log('DrawAnimation: timeline onComplete fired')
      emit('complete')
      cleanupAnimation()
    }
  })
  // 是否启用粒子位置追踪
  const trackParticles = props.showTrail && canvasSupported.value && !prefersReducedMotion.value

  for (let index = 0; index < count; index++) {
    const cardElement = cardRefs.value[index]
    const target = props.targets[index]

    if (!cardElement || !target) continue

    const cardTimeline = gsap.timeline({
      onComplete: () => emit('cardArrived', index)
    })

    let startX = 0
    let startY = 0
    
    if (props.startPositions && props.startPositions[index]) {
      startX = props.startPositions[index].x
      startY = props.startPositions[index].y
    } else {
      if (containerRectCache) {
         startX = containerRectCache.width / 2 - 64
         startY = containerRectCache.height / 2 - 104
      }
    }

    const endX = target.x
    const endY = target.y

    gsap.set(cardElement, {
      x: startX,
      y: startY,
      rotateX: 0,
      rotateY: 0,
      rotateZ: 0,
      scale: 1,
      opacity: 1,
      force3D: true
    })

    // 减少 GSAP 属性更新频率，或将旋转改为关键帧
    // 这里我们将 onUpdate 简化
    cardTimeline.to(cardElement, {
      x: endX,
      y: endY,
      duration: props.duration,
      ease: 'cubic-bezier(0.175, 0.885, 0.32, 1.275)',
      // 只有在需要粒子时才追踪位置
      onUpdate: trackParticles ? function() {
        // @ts-ignore
        const currentX = this.targets()[0]._gsap.x
        // @ts-ignore
        const currentY = this.targets()[0]._gsap.y
        updateCardPosition(index, currentX as number, currentY as number)
      } : undefined
    })

    // 旋转动画独立出来，不放在 onUpdate 中计算
    // 简化旋转效果，确保动画能正常完成
    if (!prefersReducedMotion.value) {
      // 将旋转动画添加到 cardTimeline 而不是独立创建
      cardTimeline.to(cardElement, {
        rotateZ: 720,
        duration: props.duration,
        ease: 'none'
      }, 0) // 从 0 开始，与位移动画同时播放
    }

    cardTimeline.to(cardElement, {
      scale: 1.1,
      duration: 0.1,
      ease: 'power2.out'
    }, props.duration - 0.2) // 在位移动画结束前 0.2 秒开始

    cardTimeline.to(cardElement, {
      scale: 1,
      rotateX: 0,
      rotateY: 0,
      rotateZ: 0, // 归位
      duration: 0.15,
      ease: 'elastic.out(1, 0.5)',
      force3D: true
    })

    timeline?.add(cardTimeline, index * props.staggerDelay)
    addedAnimations++
  }

  // 如果没有添加任何动画，立即触发 complete
  if (addedAnimations === 0) {
    emit('complete')
    cleanupAnimation()
  } else {
    // 确保 timeline 开始播放
    timeline?.play()
  }
}

const cleanupAnimation = () => {
  stopParticleAnimation()
  setTimeout(() => {
    animatingCards.value = []
  }, 100)
}

const stopAnimation = () => {
  if (timeline) {
    timeline.kill()
    timeline = null
  }
  stopParticleAnimation()
}

const resetAnimation = () => {
  stopAnimation()
  cardRefs.value = []
  animatingCards.value = []
}

const validateProps = (): boolean => {
  if (props.duration <= 0) {
    console.error('DrawAnimation: duration必须大于0')
    return false
  }
  return true
}

defineExpose({
  start: startAnimation,
  stop: stopAnimation,
  reset: resetAnimation
})

onMounted(() => {
  checkCapabilities()
})

onBeforeUnmount(() => {
  stopAnimation()
})
</script>

<style scoped>
.draw-animation-container {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 999;
  perspective: 1000px;
  transform-style: preserve-3d;
}

/* Canvas 粒子层 */
.particle-canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 998;
}

.flying-card {
  transform-style: preserve-3d;
  will-change: transform;
  /* 强制GPU加速 */
  transform: translate3d(0, 0, 0);
}

/* 塔罗牌背面 */
.tarot-card-back {
  width: 100%;
  height: 100%;
  background: linear-gradient(
    135deg,
    var(--mystical-purple, #2d1b4e) 0%,
    var(--mystical-dark, #1a0a2e) 100%
  );
  border: 2px solid var(--gold-dark, #b8860b);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow:
    0 4px 8px rgba(0, 0, 0, 0.3),
    0 0 20px rgba(212, 175, 55, 0.1);
  backface-visibility: hidden;
  /* GPU加速 */
  transform: translateZ(0);
}

/* 卡背图案 */
.card-back-pattern {
  width: 60%;
  height: 60%;
  background: radial-gradient(
    circle,
    rgba(212, 175, 55, 0.3) 0%,
    transparent 70%
  );
  border-radius: 50%;
  position: relative;
  /* GPU加速 */
  transform: translateZ(0);
}

.card-back-pattern::before {
  content: '';
  position: absolute;
  inset: 0;
  background: repeating-conic-gradient(
    from 0deg,
    var(--gold-primary, #d4af37) 0deg,
    var(--gold-light, #f4e4bc) 15deg,
    var(--gold-primary, #d4af37) 30deg
  );
  opacity: 0.2;
  border-radius: 50%;
  animation: rotate-pattern 10s linear infinite;
  /* GPU加速 */
  will-change: transform;
  transform: translateZ(0);
}

@keyframes rotate-pattern {
  from {
    transform: rotate(0deg) translateZ(0);
  }
  to {
    transform: rotate(360deg) translateZ(0);
  }
}

/* 金色拖尾粒子效果 */
.card-trail {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 100%;
  height: 100%;
  transform: translate(-50%, -50%);
  pointer-events: none;
  opacity: 0.6;
}

.card-trail::before,
.card-trail::after {
  content: '';
  position: absolute;
  width: 8px;
  height: 8px;
  background: radial-gradient(
    circle,
    var(--gold-primary, #d4af37) 0%,
    transparent 70%
  );
  border-radius: 50%;
  animation: trail-particle 0.6s ease-out infinite;
  will-change: transform, opacity;
}

.card-trail::before {
  top: 0;
  left: 0;
  animation-delay: 0s;
}

.card-trail::after {
  top: 0;
  right: 0;
  animation-delay: 0.2s;
}

@keyframes trail-particle {
  0% {
    transform: translate(0, 0) scale(1);
    opacity: 1;
  }
  100% {
    transform: translate(0, 30px) scale(0);
    opacity: 0;
  }
}

/* 响应式适配 */
@media (max-width: 768px) {
  .flying-card {
    width: 80px !important;
    height: 130px !important;
  }

  /* 移动端减少粒子效果 */
  .card-trail::after {
    display: none;
  }
}

@media (max-width: 640px) {
  .flying-card {
    width: 60px !important;
    height: 98px !important;
  }

  /* 小屏手机完全隐藏拖尾 */
  .card-trail {
    display: none;
  }
}

/* 减弱动画偏好设置 */
@media (prefers-reduced-motion: reduce) {
  .flying-card {
    transition: none;
  }

  .card-trail,
  .card-back-pattern::before {
    animation: none;
  }

  /* 简化为简单过渡 */
  .draw-animation-container {
    perspective: none;
  }
}
</style>
