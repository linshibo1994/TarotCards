<template>
  <div 
    class="tarot-card cursor-pointer"
    :class="[sizeClass, { 'flipped': isFlipped, 'reversed': isReversed }]"
    @click="handleClick"
  >
    <div class="card-inner">
      <!-- 牌背面 -->
      <div class="card-back">
        <div class="mystical-pattern"></div>
        <div class="center-symbol">
          <svg viewBox="0 0 100 100" class="w-16 h-16">
            <circle cx="50" cy="50" r="30" fill="none" stroke="#d4af37" stroke-width="2"/>
            <circle cx="50" cy="50" r="20" fill="none" stroke="#d4af37" stroke-width="1"/>
            <circle cx="50" cy="50" r="10" fill="none" stroke="#d4af37" stroke-width="1"/>
            <line x1="50" y1="20" x2="50" y2="80" stroke="#d4af37" stroke-width="1"/>
            <line x1="20" y1="50" x2="80" y2="50" stroke="#d4af37" stroke-width="1"/>
          </svg>
        </div>
      </div>
      
      <!-- 牌正面 -->
      <div class="card-front">
        <img v-if="card?.image" :src="card.image" :alt="card.name" class="card-image" />
        <div v-else class="placeholder">
          <span class="card-name">{{ card?.name }}</span>
          <span class="card-name-en">{{ card?.nameEn }}</span>
        </div>
        <div class="card-label">{{ card?.name }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface TarotCard {
  id: number
  name: string
  nameEn: string
  image: string
  isReversed?: boolean
}

const props = withDefaults(defineProps<{
  card?: TarotCard
  isReversed?: boolean
  isFlipped?: boolean
  size?: 'sm' | 'md' | 'lg'
}>(), {
  isReversed: false,
  isFlipped: false,
  size: 'md'
})

const emit = defineEmits<{
  click: []
}>()

const sizeClass = computed(() => {
  const sizes = {
    sm: 'w-24 h-40',
    md: 'w-32 h-52',
    lg: 'w-40 h-64'
  }
  return sizes[props.size]
})

const handleClick = () => {
  emit('click')
}
</script>

<style scoped>
/* 3D容器 */
.tarot-card {
  perspective: 1000px;
  transition: transform 0.3s ease;
  will-change: transform;
}

.tarot-card:hover {
  transform: translateY(-10px) rotateX(5deg);
}

/* 内部翻转容器 */
.card-inner {
  position: relative;
  width: 100%;
  height: 100%;
  /* 弹性缓动函数 - 翻牌时有回弹效果 */
  transition: transform 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  transform-style: preserve-3d;
  will-change: transform;
}

/* 翻转状态 */
.tarot-card.flipped .card-inner {
  transform: rotateY(180deg);
}

/* 逆位状态：我们不旋转整个 card-inner，而是旋转正面的内容 */
/* 这样翻转过程是统一的 rotateY(180deg)，翻过来后看到的是倒着的牌 */
.tarot-card.reversed .card-front {
  transform: rotateY(180deg) rotateZ(180deg);
}

/* 牌面和牌背通用样式 */
.card-back, .card-front {
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
  border-radius: 12px;
  overflow: hidden;
  will-change: box-shadow;
}

/* 牌背面 */
.card-back {
  background: linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%);
  border: 2px solid #d4af37;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.mystical-pattern {
  position: absolute;
  inset: 0;
  opacity: 0.2;
  background-image: 
    repeating-linear-gradient(45deg, transparent, transparent 10px, #d4af37 10px, #d4af37 11px),
    repeating-linear-gradient(-45deg, transparent, transparent 10px, #d4af37 10px, #d4af37 11px);
}

.center-symbol {
  position: relative;
  z-index: 1;
}

/* 牌正面 */
.card-front {
  background: white;
  transform: rotateY(180deg);
  display: flex;
  flex-direction: column;
  border: 2px solid #d4af37;
}

.card-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.placeholder {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  background: linear-gradient(135deg, #f4e4bc 0%, #ffffff 100%);
}

.card-name {
  font-size: 1.25rem;
  font-weight: bold;
  color: #1a0a2e;
  text-align: center;
  margin-bottom: 0.5rem;
}

.card-name-en {
  font-size: 0.75rem;
  color: #666;
  text-align: center;
}

.card-label {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 0.5rem;
  background: rgba(26, 10, 46, 0.9);
  color: #f4e4bc;
  font-size: 0.875rem;
  text-align: center;
  font-weight: 600;
}

/* 悬浮发光效果 */
.tarot-card:hover .card-back,
.tarot-card:hover .card-front {
  /* 优化：减少阴影层数，移除 infinite */
  box-shadow:
    0 0 20px rgba(212, 175, 55, 0.4),
    0 0 40px rgba(212, 175, 55, 0.2);
  /* 只播放一次动画，减少持续性能消耗 */
  animation: hover-glow-pulse 1s ease-in-out;
}

@keyframes hover-glow-pulse {
  0% {
    box-shadow:
      0 0 20px rgba(212, 175, 55, 0.4),
      0 0 40px rgba(212, 175, 55, 0.2);
  }
  50% {
    box-shadow:
      0 0 30px rgba(212, 175, 55, 0.6),
      0 0 50px rgba(212, 175, 55, 0.4);
  }
  100% {
    box-shadow:
      0 0 20px rgba(212, 175, 55, 0.4),
      0 0 40px rgba(212, 175, 55, 0.2);
  }
}

/* 翻牌发光动画 - 优化为使用 box-shadow 替代 filter */
.tarot-card.flipped .card-front {
  animation: flip-glow 0.8s ease-out;
}

@keyframes flip-glow {
  0% {
    box-shadow: 0 0 0 rgba(212, 175, 55, 0);
  }
  50% {
    box-shadow: 
      0 0 30px rgba(212, 175, 55, 0.6),
      0 0 60px rgba(212, 175, 55, 0.4);
  }
  100% {
    box-shadow:
      0 0 15px rgba(212, 175, 55, 0.3),
      0 0 30px rgba(212, 175, 55, 0.1);
  }
}

/* 翻牌完成后的持续发光 - 优化：减少阴影层数 */
.tarot-card.flipped .card-front {
  box-shadow:
    0 0 15px rgba(212, 175, 55, 0.3),
    0 0 30px rgba(212, 175, 55, 0.1);
}

/* 减弱动画偏好 */
@media (prefers-reduced-motion: reduce) {
  .card-inner,
  .tarot-card {
    transition: transform 0.1s linear !important;
  }

  .tarot-card:hover .card-back,
  .tarot-card:hover .card-front,
  .tarot-card.flipped .card-front {
    animation: none !important;
    transition: none !important;
  }
}
</style>
