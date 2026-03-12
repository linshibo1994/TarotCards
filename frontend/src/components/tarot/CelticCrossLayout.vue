<template>
  <div class="celtic-cross-container" ref="containerRef">
    <!-- 牌阵标题 -->
    <div class="spread-title">
      <h3 class="text-gold-light text-xl font-title mb-2">凯尔特十字牌阵</h3>
      <p class="text-text-secondary text-sm">点击卡牌翻开查看</p>
    </div>

    <!-- 牌阵布局区域 -->
    <div 
      ref="layoutRef"
      class="celtic-cross-layout"
      :style="{ transform: `scale(${layoutScale})` }"
    >
      <!-- 十字部分 (Cross Section) -->
      <div class="cross-section">
        <!-- 中心堆叠组 (位置1 & 2) -->
        <div class="center-cluster" @mouseenter="isCenterHovered = true" @mouseleave="isCenterHovered = false">
          
          <!-- 位置1: 当前境况 (底层) -->
          <div
            class="card-position position-1"
            :class="{ 'revealed': isRevealed(0), 'clickable': canReveal(0) }"
            @click.stop="handleReveal(0)"
          >
            <div class="position-label">1</div>
            <TarotCard
              v-if="cards[0]"
              :card="cards[0].card"
              :is-reversed="cards[0].is_reversed"
              :is-flipped="isRevealed(0)"
              size="md"
            />
            <div v-else class="card-placeholder">
              <span class="placeholder-text">当前境况</span>
            </div>
          </div>

          <!-- 位置2: 挑战 (上层，横放) -->
          <div
            class="card-position position-2"
            :class="{ 
              'revealed': isRevealed(1), 
              'clickable': canReveal(1),
              'ghost-mode': isCenterHovered && isRevealed(1) // 悬停且已翻开时变透明
            }"
            @click.stop="handleReveal(1)"
          >
            <div class="position-label">2</div>
            <div class="rotated-card-wrapper">
              <TarotCard
                v-if="cards[1]"
                :card="cards[1].card"
                :is-reversed="cards[1].is_reversed"
                :is-flipped="isRevealed(1)"
                size="md"
              />
              <div v-else class="card-placeholder">
                <span class="placeholder-text">挑战</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 位置3: 潜意识 (下方) -->
        <div
          class="card-position position-3"
          :class="{ 'revealed': isRevealed(2), 'clickable': canReveal(2) }"
          @click="handleReveal(2)"
        >
          <div class="position-label">3</div>
          <TarotCard
            v-if="cards[2]"
            :card="cards[2].card"
            :is-reversed="cards[2].is_reversed"
            :is-flipped="isRevealed(2)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">潜意识</span>
          </div>
        </div>

        <!-- 位置4: 有意识的目标 (上方) -->
        <div
          class="card-position position-4"
          :class="{ 'revealed': isRevealed(3), 'clickable': canReveal(3) }"
          @click="handleReveal(3)"
        >
          <div class="position-label">4</div>
          <TarotCard
            v-if="cards[3]"
            :card="cards[3].card"
            :is-reversed="cards[3].is_reversed"
            :is-flipped="isRevealed(3)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">目标</span>
          </div>
        </div>

        <!-- 位置5: 即将过去 (左侧) -->
        <div
          class="card-position position-5"
          :class="{ 'revealed': isRevealed(4), 'clickable': canReveal(4) }"
          @click="handleReveal(4)"
        >
          <div class="position-label">5</div>
          <TarotCard
            v-if="cards[4]"
            :card="cards[4].card"
            :is-reversed="cards[4].is_reversed"
            :is-flipped="isRevealed(4)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">过去</span>
          </div>
        </div>

        <!-- 位置6: 即将到来 (右侧) -->
        <div
          class="card-position position-6"
          :class="{ 'revealed': isRevealed(5), 'clickable': canReveal(5) }"
          @click="handleReveal(5)"
        >
          <div class="position-label">6</div>
          <TarotCard
            v-if="cards[5]"
            :card="cards[5].card"
            :is-reversed="cards[5].is_reversed"
            :is-flipped="isRevealed(5)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">未来</span>
          </div>
        </div>
      </div>

      <!-- 权杖部分 (Staff Section) - 右侧垂直列 -->
      <div class="staff-section">
        <!-- 位置7: 自我 (底部) -->
        <div
          class="card-position position-7"
          :class="{ 'revealed': isRevealed(6), 'clickable': canReveal(6) }"
          @click="handleReveal(6)"
        >
          <div class="position-label">7</div>
          <TarotCard
            v-if="cards[6]"
            :card="cards[6].card"
            :is-reversed="cards[6].is_reversed"
            :is-flipped="isRevealed(6)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">自我</span>
          </div>
        </div>

        <!-- 位置8: 外部环境 -->
        <div
          class="card-position position-8"
          :class="{ 'revealed': isRevealed(7), 'clickable': canReveal(7) }"
          @click="handleReveal(7)"
        >
          <div class="position-label">8</div>
          <TarotCard
            v-if="cards[7]"
            :card="cards[7].card"
            :is-reversed="cards[7].is_reversed"
            :is-flipped="isRevealed(7)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">环境</span>
          </div>
        </div>

        <!-- 位置9: 希望与恐惧 -->
        <div
          class="card-position position-9"
          :class="{ 'revealed': isRevealed(8), 'clickable': canReveal(8) }"
          @click="handleReveal(8)"
        >
          <div class="position-label">9</div>
          <TarotCard
            v-if="cards[8]"
            :card="cards[8].card"
            :is-reversed="cards[8].is_reversed"
            :is-flipped="isRevealed(8)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">希望/恐惧</span>
          </div>
        </div>

        <!-- 位置10: 最终结果 (顶部) -->
        <div
          class="card-position position-10"
          :class="{ 'revealed': isRevealed(9), 'clickable': canReveal(9) }"
          @click="handleReveal(9)"
        >
          <div class="position-label">10</div>
          <TarotCard
            v-if="cards[9]"
            :card="cards[9].card"
            :is-reversed="cards[9].is_reversed"
            :is-flipped="isRevealed(9)"
            size="md"
          />
          <div v-else class="card-placeholder">
            <span class="placeholder-text">结果</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 位置说明面板 -->
    <div v-if="showPositionInfo && activePosition !== null && positionInfo[activePosition]" class="position-info-panel">
      <div class="info-content">
        <h4 class="info-title">{{ positionInfo[activePosition]?.name }}</h4>
        <p class="info-description">{{ positionInfo[activePosition]?.description }}</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import TarotCard from './TarotCard.vue'
import { audioManager } from '@/utils/audio'

// 卡牌数据接口
interface CardData {
  card: {
    id: number
    name: string
    nameEn: string
    image: string
  }
  is_reversed: boolean
}

// 位置信息接口
interface PositionInfo {
  name: string
  nameEn: string
  description: string
}

// Props 定义
const props = withDefaults(defineProps<{
  cards: CardData[]
  revealedPositions: number[]
  showPositionInfo?: boolean
}>(), {
  showPositionInfo: true
})

// Emits 定义
const emit = defineEmits<{
  reveal: [position: number]
}>()

// 响应式引用
const activePosition = ref<number | null>(null)
const layoutScale = ref(1)
const layoutRef = ref<HTMLElement | null>(null)
const containerRef = ref<HTMLElement | null>(null)
const isCenterHovered = ref(false)
const containerHeight = ref('auto')

// 暴露 layoutRef 供外部访问
defineExpose({ layoutRef })

// ResizeObserver instance
let resizeObserver: ResizeObserver | null = null

// 响应式缩放计算
const updateScale = () => {
  if (!containerRef.value) return
  
  const containerWidth = containerRef.value.clientWidth
  if (containerWidth === 0) return

  // 基础宽度：包含十字区(580) + 间距(48) + 权杖区(128) + 内边距
  // 设定一个固定的基准宽度，确保布局比例一致
  const baseWidth = 900
  const baseHeight = 900 // 预估最大高度
  
  // 计算缩放比例
  // 留出一些边距 (32px)
  const scale = Math.min(1, (containerWidth - 16) / baseWidth)
  
  // 限制最小缩放
  layoutScale.value = Math.max(0.3, scale)
  
  // 动态调整容器高度，消除缩放后的垂直空白
  // 使用 nextTick 确保在 scale 更新后计算
  nextTick(() => {
    containerHeight.value = `${baseHeight * layoutScale.value}px`
  })
}

onMounted(() => {
  updateScale()
  
  if (containerRef.value) {
    resizeObserver = new ResizeObserver(() => {
      requestAnimationFrame(updateScale)
    })
    resizeObserver.observe(containerRef.value)
  }
  
  window.addEventListener('resize', updateScale)
})

onUnmounted(() => {
  if (resizeObserver) {
    resizeObserver.disconnect()
  }
  window.removeEventListener('resize', updateScale)
})

// 10个位置的详细信息
const positionInfo: PositionInfo[] = [
  { name: '当前境况', nameEn: 'The Present', description: '代表当前的情况和中心问题，显示影响提问者或事件的整体氛围' },
  { name: '挑战/阻碍', nameEn: 'The Challenge', description: '显示面临的障碍或挑战的本质，横跨核心牌' },
  { name: '潜意识/基础', nameEn: 'Foundation', description: '代表潜在的思想、感受或不为人知的影响因素' },
  { name: '有意识的目标', nameEn: 'Crown', description: '显示有意识的目标、理想或期待' },
  { name: '即将过去', nameEn: 'Recent Past', description: '显示刚要进入过去的影响力，正在消退的能量' },
  { name: '即将到来', nameEn: 'Near Future', description: '代表不久将来即将到来的影响力' },
  { name: '自我', nameEn: 'The Self', description: '代表提问者的态度、观点和对情况的看法' },
  { name: '外部环境', nameEn: 'Environment', description: '代表周围环境、他人的影响以及外部因素' },
  { name: '希望与恐惧', nameEn: 'Hopes and Fears', description: '显示提问者对情况的深层期望或暗藏的恐惧' },
  { name: '最终结果', nameEn: 'Outcome', description: '显示在所有因素综合影响下的最可能的结果' }
]

// 计算属性
const isRevealed = (index: number): boolean => {
  return props.revealedPositions.includes(index)
}

const canReveal = (index: number): boolean => {
  return props.cards[index] !== undefined && !isRevealed(index)
}

// 方法
const handleReveal = (index: number) => {
  if (canReveal(index)) {
    audioManager.playSfx('flip')
    activePosition.value = index
    emit('reveal', index)
    setTimeout(() => {
      if (activePosition.value === index) {
        activePosition.value = null
      }
    }, 3000)
  }
}
</script>

<style scoped>
.celtic-cross-container {
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 0.5rem;
  /* 确保容器本身不溢出 */
  overflow: hidden;
  position: relative;
  transition: height 0.3s ease;
}

.spread-title {
  text-align: center;
  margin-bottom: 1rem;
  z-index: 20;
}

/* 主布局区域 - 设定固定基准尺寸，通过 scale 适应屏幕 */
.celtic-cross-layout {
  position: relative;
  display: flex;
  gap: 3rem;
  justify-content: center;
  align-items: flex-start; /* 顶部对齐 */
  
  /* 关键：固定宽度，确保内部绝对定位的像素值比例正确 */
  width: 900px; 
  height: 900px; /* 给予足够的高度 */
  
  /* 缩放中心设为顶部中心，配合容器高度调整 */
  transform-origin: center top;
  
  /* 移除复杂的 perspective，改用扁平化堆叠 */
  transform-style: flat; 
}

/* 十字部分 */
.cross-section {
  position: relative;
  width: 580px;
  height: 100%; /* 占满高度 */
}

/* 卡牌位置通用样式 */
.card-position {
  position: absolute;
  width: 128px;
  height: 208px;
  cursor: pointer;
  transition: transform 0.3s ease, z-index 0.3s ease;
  z-index: 10;
}

.center-cluster {
  position: absolute;
  top: 50%; /* 垂直居中相对于 cross-section */
  left: 50%;
  width: 0;
  height: 0;
  z-index: 20;
}

.card-position.clickable:hover {
  z-index: 100;
  transform: scale(1.05); /* 简单的缩放效果 */
}

/* 位置1: 当前境况 (底层) */
.position-1 {
  top: 0;
  left: 0;
  transform: translate(-50%, -50%);
  z-index: 21;
}

/* 位置2: 挑战 (上层，横放) */
.position-2 {
  top: 0;
  left: 0;
  transform: translate(-50%, -50%); /* 移除 translateZ */
  z-index: 22; /* 确保在位置1之上 */
}

.position-2.clickable:hover {
  transform: translate(-50%, -50%) scale(1.05);
}

/* 幽灵模式 */
.position-2.ghost-mode {
  opacity: 0.1;
  pointer-events: none;
}

.rotated-card-wrapper {
  transform: rotateZ(90deg);
  transform-origin: center center;
}

/* 位置3: 潜意识 (中心下方) */
.position-3 {
  top: 50%;
  left: 50%;
  /* 调整垂直间距，确保不重叠且不溢出 */
  transform: translate(-50%, calc(-50% + 240px));
}

.position-3.clickable:hover {
  transform: translate(-50%, calc(-50% + 240px)) scale(1.05);
}

/* 位置4: 目标 (中心上方) */
.position-4 {
  top: 50%;
  left: 50%;
  transform: translate(-50%, calc(-50% - 240px));
}

.position-4.clickable:hover {
  transform: translate(-50%, calc(-50% - 240px)) scale(1.05);
}

/* 位置5: 过去 (中心左侧) */
.position-5 {
  top: 50%;
  left: 50%;
  transform: translate(calc(-50% - 180px), -50%);
}

.position-5.clickable:hover {
  transform: translate(calc(-50% - 180px), -50%) scale(1.05);
}

/* 位置6: 未来 (中心右侧) */
.position-6 {
  top: 50%;
  left: 50%;
  transform: translate(calc(-50% + 180px), -50%);
}

.position-6.clickable:hover {
  transform: translate(calc(-50% + 180px), -50%) scale(1.05);
}

.card-position.revealed {
  cursor: default;
}

/* 位置标签 */
.position-label {
  position: absolute;
  top: -10px;
  left: -10px;
  width: 24px;
  height: 24px;
  background: linear-gradient(135deg, #d4af37 0%, #b8860b 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: bold;
  color: #1a0a2e;
  z-index: 30;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
}

/* 权杖部分 - 右侧垂直列 */
.staff-section {
  display: flex;
  flex-direction: column-reverse; /* 从下往上 7->10 */
  gap: 16px;
  height: 100%;
  justify-content: center; /* 垂直居中 */
  padding-top: 20px;
}

/* 位置7-10 */
.position-7,
.position-8,
.position-9,
.position-10 {
  position: relative;
  width: 128px;
  height: 208px;
  /* 恢复默认定位流 */
  top: auto;
  left: auto;
  transform: none;
}

.position-7.clickable:hover,
.position-8.clickable:hover,
.position-9.clickable:hover,
.position-10.clickable:hover {
  transform: scale(1.05);
  z-index: 100;
}

/* 占位符样式 */
.card-placeholder {
  width: 100%;
  height: 100%;
  border: 2px dashed rgba(212, 175, 55, 0.5);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, rgba(26, 10, 46, 0.6) 0%, rgba(45, 27, 78, 0.6) 100%);
  backdrop-filter: blur(5px);
  transition: all 0.3s ease;
}

.card-placeholder:hover {
  border-color: rgba(212, 175, 55, 0.8);
  background: linear-gradient(135deg, rgba(26, 10, 46, 0.8) 0%, rgba(45, 27, 78, 0.8) 100%);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
}

.placeholder-text {
  color: #f4e4bc;
  font-size: 0.875rem;
  text-align: center;
  padding: 0.5rem;
}

/* 位置信息面板 */
.position-info-panel {
  position: fixed;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  max-width: 400px;
  width: 90%;
  background: linear-gradient(135deg, rgba(26, 10, 46, 0.95) 0%, rgba(45, 27, 78, 0.95) 100%);
  border: 1px solid rgba(212, 175, 55, 0.5);
  border-radius: 12px;
  padding: 1rem 1.5rem;
  backdrop-filter: blur(10px);
  z-index: 1000;
  animation: slideUp 0.3s ease;
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateX(-50%) translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }
}

.info-content {
  text-align: center;
}

.info-title {
  color: #d4af37;
  font-size: 1.125rem;
  font-weight: bold;
  margin-bottom: 0.5rem;
}

.info-description {
  color: #f4e4bc;
  font-size: 0.875rem;
  line-height: 1.5;
}

/* 移除不再需要的媒体查询，因为我们使用了整体 scale 缩放 */

</style>
