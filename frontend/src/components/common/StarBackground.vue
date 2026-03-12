<template>
  <div class="star-bg-container fixed inset-0 -z-10 bg-[#0d1b2a]">
    <canvas 
      v-show="isCanvasSupported" 
      ref="canvasRef" 
      class="block w-full h-full"
    ></canvas>
    <div 
      v-if="!isCanvasSupported" 
      class="fallback-bg w-full h-full bg-gradient-to-b from-[#1a0a2e] via-[#2d1b4e] to-[#0d1b2a]"
    ></div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

const canvasRef = ref<HTMLCanvasElement>()
const isCanvasSupported = ref(true)
let animationId: number

// 星星类
class Star {
  x: number
  y: number
  size: number
  brightness: number
  velocity: { x: number; y: number }
  twinkleSpeed: number
  twinklePhase: number

  constructor(width: number, height: number) {
    this.x = Math.random() * width
    this.y = Math.random() * height
    this.size = Math.random() * 2 + 1
    this.brightness = Math.random()
    this.velocity = {
      x: (Math.random() - 0.5) * 0.1,
      y: (Math.random() - 0.5) * 0.1
    }
    this.twinkleSpeed = Math.random() * 0.02 + 0.005
    this.twinklePhase = Math.random() * Math.PI * 2
  }

  update(width: number, height: number) {
    // 移动
    this.x += this.velocity.x
    this.y += this.velocity.y

    // 边界检测
    if (this.x < 0) this.x = width
    if (this.x > width) this.x = 0
    if (this.y < 0) this.y = height
    if (this.y > height) this.y = 0

    // 闪烁
    this.twinklePhase += this.twinkleSpeed
    this.brightness = (Math.sin(this.twinklePhase) + 1) / 2
  }

  draw(ctx: CanvasRenderingContext2D) {
    ctx.beginPath()
    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2)
    ctx.fillStyle = `rgba(255, 255, 255, ${this.brightness})`
    ctx.fill()
  }
}

onMounted(() => {
  if (!canvasRef.value) return
  
  const canvas = canvasRef.value
  const ctx = canvas.getContext('2d')
  
  if (!ctx) {
    isCanvasSupported.value = false
    return
  }

  // 设置canvas尺寸
  const resizeCanvas = () => {
    canvas.width = window.innerWidth
    canvas.height = window.innerHeight
  }
  resizeCanvas()

  // 创建星星
  const stars: Star[] = []
  for (let i = 0; i < 150; i++) {
    stars.push(new Star(canvas.width, canvas.height))
  }

  // 动画循环
  const animate = () => {
    // 渐变背景
    const gradient = ctx.createLinearGradient(0, 0, 0, canvas.height)
    gradient.addColorStop(0, '#1a0a2e')
    gradient.addColorStop(0.5, '#2d1b4e')
    gradient.addColorStop(1, '#0d1b2a')
    ctx.fillStyle = gradient
    ctx.fillRect(0, 0, canvas.width, canvas.height)

    // 更新和绘制星星
    stars.forEach(star => {
      star.update(canvas.width, canvas.height)
      star.draw(ctx)
    })

    animationId = requestAnimationFrame(animate)
  }
  animate()

  // 响应窗口resize
  window.addEventListener('resize', resizeCanvas)

  onUnmounted(() => {
    window.removeEventListener('resize', resizeCanvas)
    cancelAnimationFrame(animationId)
  })
})
</script>
