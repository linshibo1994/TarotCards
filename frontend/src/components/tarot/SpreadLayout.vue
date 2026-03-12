<template>
  <!-- 凯尔特十字使用专用组件 -->
  <CelticCrossLayout
    v-if="spreadType === 'celtic_cross'"
    :cards="cards"
    :revealed-positions="revealedPositions"
    @reveal="revealCard"
  />

  <!-- 其他牌阵使用通用布局 -->
  <div v-else class="spread-layout" :class="`spread-${spreadType}`">
    <div
      v-for="(position, index) in positions"
      :key="index"
      class="spread-position"
      :style="getPositionStyle(index)"
      @click="revealCard(index)"
    >
      <!-- 已放置的牌 -->
      <TarotCard
        v-if="cards[index]"
        :card="cards[index].card"
        :is-reversed="cards[index].is_reversed"
        :is-flipped="revealedPositions.includes(index)"
        size="md"
      />

      <!-- 占位符 -->
      <div v-else class="position-placeholder">
        <span class="position-number">{{ index + 1 }}</span>
        <span class="position-meaning">{{ position.meaning }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import TarotCard from './TarotCard.vue'
import CelticCrossLayout from './CelticCrossLayout.vue'
import { audioManager } from '@/utils/audio'

interface CardData {
  card: {
    id: number
    name: string
    nameEn: string
    image: string
  }
  is_reversed: boolean
}

interface Position {
  meaning: string
  description?: string
  position?: number
  rotation?: number
}

const props = defineProps<{
  spreadType: 'single' | 'three_card' | 'celtic_cross'
  cards: CardData[]
  revealedPositions: number[]
  positionsData?: Position[]
}>()

const emit = defineEmits<{
  reveal: [position: number]
}>()

const windowWidth = ref(typeof window !== 'undefined' ? window.innerWidth : 1024)

const updateWidth = () => {
  windowWidth.value = window.innerWidth
}

onMounted(() => {
  window.addEventListener('resize', updateWidth)
})

onUnmounted(() => {
  window.removeEventListener('resize', updateWidth)
})

// 定义不同牌阵的位置配置（仅用于单张和三张牌阵）
const positions = computed((): Position[] => {
  // 优先使用后端传入的位置含义
  if (props.positionsData && props.positionsData.length > 0) {
    return props.positionsData
  }

  switch (props.spreadType) {
    case 'single':
      return [{ meaning: '当前指引' }]

    case 'three_card':
      return [
        { meaning: '过去' },
        { meaning: '现在' },
        { meaning: '未来' }
      ]

    default:
      return []
  }
})

// 计算每个位置的样式（仅用于单张和三张牌阵）
const getPositionStyle = (index: number) => {
  const isMobile = windowWidth.value < 768
  const cardWidth = isMobile ? 96 : 128
  const gap = isMobile ? 10 : 20

  switch (props.spreadType) {
    case 'single':
      // 单张居中
      return {
        position: 'absolute' as const,
        left: '50%',
        top: '50%',
        transform: 'translate(-50%, -50%)'
      }

    case 'three_card':
      // 三张横排
      const totalWidth = cardWidth * 3 + gap * 2
      const startX = `calc(50% - ${totalWidth / 2}px)`
      return {
        position: 'absolute' as const,
        left: `calc(${startX} + ${index * (cardWidth + gap)}px)`,
        top: '50%',
        transform: 'translateY(-50%)'
      }

    default:
      return {}
  }
}

const revealCard = (position: number) => {
  if (props.cards[position] && !props.revealedPositions.includes(position)) {
    audioManager.playSfx('flip')
    emit('reveal', position)
  }
}
</script>

<style scoped>
.spread-layout {
  position: relative;
  width: 100%;
  min-height: 500px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.spread-layout.spread-single {
  min-height: 300px;
}

.spread-layout.spread-three_card {
  min-height: 400px;
}

.spread-position {
  width: 128px;
  height: 208px;
  transition: all 0.3s ease;
  cursor: pointer;
}

.spread-position:hover {
  transform: scale(1.02);
}

.position-placeholder {
  width: 100%;
  height: 100%;
  border: 2px dashed rgba(212, 175, 55, 0.5);
  border-radius: 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(26, 10, 46, 0.3);
  backdrop-filter: blur(5px);
  transition: all 0.3s ease;
}

.position-placeholder:hover {
  border-color: rgba(212, 175, 55, 0.8);
  background: rgba(26, 10, 46, 0.5);
}

.position-number {
  display: block;
  width: 32px;
  height: 32px;
  line-height: 32px;
  text-align: center;
  background: rgba(212, 175, 55, 0.2);
  border: 1px solid #d4af37;
  border-radius: 50%;
  color: #d4af37;
  font-weight: bold;
  font-size: 1.125rem;
  margin-bottom: 0.5rem;
}

.position-meaning {
  color: #f4e4bc;
  font-size: 0.875rem;
  text-align: center;
  padding: 0 0.5rem;
}

@media (max-width: 768px) {
  .spread-position {
    width: 80px;
    height: 130px;
  }

  .spread-layout.spread-three_card {
    min-height: 250px;
  }

  .position-number {
    width: 24px;
    height: 24px;
    line-height: 24px;
    font-size: 0.875rem;
  }

  .position-meaning {
    font-size: 0.75rem;
  }
}
</style>
