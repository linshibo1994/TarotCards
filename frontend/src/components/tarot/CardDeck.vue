<template>
  <div class="card-deck-container">
    <div
      class="card-deck"
      :class="{ 'spread': isSpread }"
    >
      <div
        v-for="index in cardCount"
        :key="index"
        :ref="(el) => setCardRef(el as HTMLElement, index - 1)"
        class="deck-card"
        :class="{
          'selected': isCardSelected(index - 1),
          'disabled': isMaxSelected && !isCardSelected(index - 1)
        }"
        @click="handleCardClick(index - 1)"
        @mouseenter="handleCardHover(index - 1)"
        @mouseleave="handleCardLeave(index - 1)"
      >
        <div class="deck-card-back">
          <!-- 卡牌背面图案 -->
          <svg viewBox="0 0 100 100" class="card-pattern">
            <!-- 外圈装饰 -->
            <circle
              cx="50"
              cy="50"
              r="30"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              opacity="0.6"
            />
            <!-- 内圈装饰 -->
            <circle
              cx="50"
              cy="50"
              r="20"
              fill="none"
              stroke="currentColor"
              stroke-width="1.5"
              opacity="0.4"
            />
            <!-- 中心点 -->
            <circle
              cx="50"
              cy="50"
              r="3"
              fill="currentColor"
              opacity="0.8"
            />
          </svg>

          <!-- 选中状态指示器 -->
          <div v-if="isCardSelected(index - 1)" class="selected-indicator">
            <svg viewBox="0 0 24 24" class="check-icon">
              <path
                d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41L9 16.17z"
                fill="currentColor"
              />
            </svg>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onBeforeUnmount, nextTick } from 'vue'
import { gsap } from 'gsap'
import { audioManager } from '@/utils/audio'

// Props 定义
interface Props {
  cardCount?: number           // 牌数量,默认78
  maxSelectable?: number       // 最大可选数量,0表示无限制
  selectedCards?: number[]     // 已选牌的索引数组
  isSpread?: boolean          // 是否展开(true=扇形展开, false=堆叠)
}

const props = withDefaults(defineProps<Props>(), {
  cardCount: 78,
  maxSelectable: 0,
  selectedCards: () => [],
  isSpread: true
})

// Emits 定义
const emit = defineEmits<{
  select: [cardIndex: number]
  unselect: [cardIndex: number]
}>()

// 响应式状态
const cardRefs = ref<(HTMLElement | null)[]>([])
const windowWidth = ref(typeof window !== 'undefined' ? window.innerWidth : 1024)
const hoveredCard = ref<number | null>(null)

// 设置卡牌引用
const setCardRef = (el: HTMLElement | null, index: number) => {
  if (el) {
    cardRefs.value[index] = el
  }
}

// 计算属性
const isMobile = computed(() => windowWidth.value < 768)

const isMaxSelected = computed(() => {
  return props.maxSelectable > 0 && props.selectedCards.length >= props.maxSelectable
})

// 判断卡牌是否被选中
const isCardSelected = (index: number): boolean => {
  return props.selectedCards.includes(index)
}

// 获取卡牌样式参数
const getCardTransform = (index: number) => {
  if (!props.isSpread) {
    // 堆叠模式: 略微错开
    return {
      x: index * 2,
      y: index * 2,
      rotation: 0,
      scale: 1
    }
  }

  // 扇形展开模式
  const total = props.cardCount

  // 移动端使用更小的扇形角度和半径
  const fanAngle = isMobile.value ? 90 : 120        // 扇形总角度
  const radius = isMobile.value ? 150 : 250         // 圆弧半径
  const verticalOffset = isMobile.value ? 0.2 : 0.15 // 垂直偏移比例

  const startAngle = -fanAngle / 2
  const step = total > 1 ? fanAngle / (total - 1) : 0
  const rotation = startAngle + (index * step)

  // 计算圆弧上的位置
  const radian = (rotation * Math.PI) / 180
  const x = Math.sin(radian) * radius
  const y = -Math.cos(radian) * radius * verticalOffset

  // 选中的牌略微抬起
  const isSelected = isCardSelected(index)
  const isHovered = hoveredCard.value === index
  const liftOffset = isSelected ? -30 : (isHovered ? -15 : 0)

  return {
    x,
    y: y + liftOffset,
    rotation,
    scale: isSelected ? 1.05 : (isHovered ? 1.02 : 1)
  }
}

// 更新卡牌位置动画
const updateCardPositions = (immediate = false) => {
  nextTick(() => {
    cardRefs.value.forEach((cardEl, index) => {
      if (!cardEl) return

      const transform = getCardTransform(index)
      const duration = immediate ? 0 : 0.6
      const delay = immediate ? 0 : index * 0.02

      gsap.to(cardEl, {
        x: transform.x,
        y: transform.y,
        rotation: transform.rotation,
        scale: transform.scale,
        duration,
        delay,
        ease: 'cubic-bezier(0.175, 0.885, 0.32, 1.275)',
        zIndex: isCardSelected(index) ? 1000 + index : index
      })
    })
  })
}

// 处理卡牌点击
const handleCardClick = (index: number) => {
  // 如果已经达到最大可选数量且该牌未被选中,则禁止选择
  if (isMaxSelected.value && !isCardSelected(index)) {
    // 添加抖动动画提示用户
    const cardEl = cardRefs.value[index]
    if (cardEl) {
      gsap.timeline()
        .to(cardEl, {
          x: '+=10',
          duration: 0.1,
          ease: 'power2.out'
        })
        .to(cardEl, {
          x: '-=10',
          duration: 0.1,
          ease: 'power2.out'
        })
    }
    return
  }

  // 如果卡牌已被选中,不允许取消选择（在抽牌阶段）
  if (isCardSelected(index)) {
    return
  }

  // 发出选择事件
  emit('select', index)
  audioManager.playSfx('draw')

  // 延迟更新位置以便动画流畅
  setTimeout(() => {
    updateCardPositions()
  }, 50)
}

// 处理卡牌悬停
const handleCardHover = (index: number) => {
  // 如果已达到最大选择数且该牌未被选中,不触发悬停效果
  if (isMaxSelected.value && !isCardSelected(index)) {
    return
  }

  hoveredCard.value = index
  updateCardPositions()
  // 极轻微的音效，可选
  // audioManager.playSfx('click')
}

// 处理卡牌离开
const handleCardLeave = (_index: number) => {
  hoveredCard.value = null
  updateCardPositions()
}

// 窗口大小变化处理
const handleResize = () => {
  windowWidth.value = window.innerWidth
  updateCardPositions(true) // 立即更新,不需要动画
}

// 监听 props 变化
watch(() => props.isSpread, () => {
  updateCardPositions()
})

watch(() => props.cardCount, () => {
  nextTick(() => {
    updateCardPositions()
  })
})

watch(() => props.selectedCards, () => {
  updateCardPositions()
}, { deep: true })

// 获取特定索引卡牌的屏幕位置（用于动画衔接）
const getCardRect = (index: number): DOMRect | null => {
  const cardEl = cardRefs.value[index]
  if (cardEl) {
    return cardEl.getBoundingClientRect()
  }
  return null
}

// 暴露方法给父组件
defineExpose({
  getCardRect
})

// 生命周期
onMounted(() => {
  window.addEventListener('resize', handleResize)

  nextTick(() => {
    // 初始动画: 从堆叠到展开
    if (props.isSpread) {
      // 先设置为堆叠状态（从底部飞入）
      cardRefs.value.forEach((cardEl, index) => {
        if (!cardEl) return
        gsap.set(cardEl, {
          x: 0,
          y: 300 + index * 5, // 从下方开始
          rotation: gsap.utils.random(-15, 15),
          scale: 0.8,
          opacity: 0,
          rotationX: 30 // 3D透视效果
        })
      })

      // 卡牌飞入动画
      cardRefs.value.forEach((cardEl, index) => {
        if (!cardEl) return
        gsap.to(cardEl, {
          y: index * 2,
          rotation: 0,
          scale: 1,
          opacity: 1,
          rotationX: 0,
          duration: 0.5,
          delay: index * 0.015,
          ease: 'back.out(1.2)'
        })
      })

      // 延迟后展开为扇形
      setTimeout(() => {
        updateCardPositions()
      }, 500 + cardRefs.value.length * 15)
    } else {
      updateCardPositions(true)
    }
  })
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', handleResize)
})
</script>

<style scoped>
.card-deck-container {
  position: relative;
  width: 100%;
  min-height: 500px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: visible;
  padding: 60px 20px;
}

.card-deck {
  position: relative;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.deck-card {
  position: absolute;
  width: 128px;
  height: 208px;
  cursor: pointer;
  transform-origin: center center;
  transition: filter 0.3s ease;
  will-change: transform;
}

.deck-card.disabled {
  cursor: not-allowed;
  filter: brightness(0.6);
}

.deck-card-back {
  position: relative;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%);
  border: 2px solid #d4af37;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  color: #d4af37;
  box-shadow:
    0 4px 8px rgba(0, 0, 0, 0.3),
    0 0 20px rgba(212, 175, 55, 0.1);
  /* 允许点击穿透到父元素 */
  pointer-events: none;
}

/* 悬浮发光效果 */
.deck-card:hover .deck-card-back {
  box-shadow:
    0 8px 16px rgba(0, 0, 0, 0.4),
    0 0 30px rgba(212, 175, 55, 0.4),
    0 0 50px rgba(212, 175, 55, 0.2);
  border-color: #f4e4bc;
}

/* 选中状态 */
.deck-card.selected {
  opacity: 0;
  pointer-events: none;
}

/* 移除旧的 selected 样式 */
/* .deck-card.selected .deck-card-back { ... } */

/* 卡牌图案 */
.card-pattern {
  width: 48px;
  height: 48px;
  transition: transform 0.3s ease;
}

.deck-card:hover .card-pattern {
  transform: scale(1.1);
}

.deck-card.selected .card-pattern {
  transform: scale(1.15);
}

/* 选中指示器 */
.selected-indicator {
  position: absolute;
  top: 8px;
  right: 8px;
  width: 32px;
  height: 32px;
  background: #d4af37;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #1a0a2e;
  box-shadow: 0 2px 8px rgba(212, 175, 55, 0.5);
  animation: pulse-indicator 2s ease-in-out infinite;
}

.check-icon {
  width: 20px;
  height: 20px;
}

@keyframes pulse-indicator {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.1);
    opacity: 0.9;
  }
}

/* 移动端适配 */
@media (max-width: 768px) {
  .card-deck-container {
    min-height: 400px;
    padding: 40px 10px;
  }

  .deck-card {
    width: 80px;
    height: 130px;
  }

  .deck-card-back {
    border-radius: 8px;
  }

  .card-pattern {
    width: 32px;
    height: 32px;
  }

  .selected-indicator {
    width: 24px;
    height: 24px;
    top: 6px;
    right: 6px;
  }

  .check-icon {
    width: 14px;
    height: 14px;
  }
}

/* 小屏幕手机 */
@media (max-width: 480px) {
  .card-deck-container {
    min-height: 320px;
    padding: 30px 5px;
  }

  .deck-card {
    width: 60px;
    height: 98px;
  }

  .card-pattern {
    width: 24px;
    height: 24px;
  }

  .selected-indicator {
    width: 20px;
    height: 20px;
    top: 4px;
    right: 4px;
  }

  .check-icon {
    width: 12px;
    height: 12px;
  }
}

/* 无障碍: 尊重用户的动画偏好 */
@media (prefers-reduced-motion: reduce) {
  .deck-card,
  .deck-card-back,
  .card-pattern,
  .selected-indicator {
    transition: none !important;
    animation: none !important;
  }
}
</style>
