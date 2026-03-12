<template>
  <div class="example-container">
    <h2>抽牌飞行动画示例</h2>

    <!-- 牌堆区域 -->
    <div class="deck-area">
      <div class="card-deck">牌堆</div>
    </div>

    <!-- 目标位置区域 -->
    <div class="targets-area">
      <div
        v-for="(target, index) in targets"
        :key="index"
        class="target-position"
        :style="{
          left: `${target.x}px`,
          top: `${target.y}px`
        }"
      >
        位置{{ index + 1 }}
      </div>
    </div>

    <!-- 控制按钮 -->
    <div class="controls">
      <button @click="startAnimation" class="btn-primary">
        开始动画
      </button>
      <button @click="resetAnimation" class="btn-secondary">
        重置
      </button>
    </div>

    <!-- 动画状态 -->
    <div class="status">
      <p>已到达: {{ arrivedCount }} / {{ cards.length }}</p>
      <p v-if="isComplete">所有卡牌已到达！</p>
    </div>

    <!-- 抽牌动画组件 -->
    <DrawAnimation
      v-if="showAnimation"
      ref="animationRef"
      :cards="cards"
      :targets="targets"
      :duration="0.8"
      :stagger-delay="0.2"
      :show-trail="true"
      @card-arrived="handleCardArrived"
      @complete="handleComplete"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import DrawAnimation from './DrawAnimation.vue'

// 示例卡牌数据
const cards = ref([
  { id: 1, code: 'major_00', name_cn: '愚者', image_url: '/images/cards/major_00.jpg' },
  { id: 2, code: 'major_07', name_cn: '战车', image_url: '/images/cards/major_07.jpg' },
  { id: 3, code: 'major_19', name_cn: '太阳', image_url: '/images/cards/major_19.jpg' }
])

// 目标位置（三张牌横排）
const targets = ref([
  { x: -200, y: 100 },  // 左侧
  { x: 0, y: 100 },     // 中间
  { x: 200, y: 100 }    // 右侧
])

const animationRef = ref<InstanceType<typeof DrawAnimation> | null>(null)
const showAnimation = ref(false)
const arrivedCount = ref(0)
const isComplete = ref(false)

// 开始动画
const startAnimation = () => {
  arrivedCount.value = 0
  isComplete.value = false
  showAnimation.value = true

  // 等待组件挂载后开始
  setTimeout(() => {
    animationRef.value?.start()
  }, 100)
}

// 重置动画
const resetAnimation = () => {
  animationRef.value?.reset()
  showAnimation.value = false
  arrivedCount.value = 0
  isComplete.value = false
}

// 处理单张牌到达
const handleCardArrived = (index: number) => {
  arrivedCount.value++
  console.log(`卡牌 ${index + 1} 已到达`)
}

// 处理动画完成
const handleComplete = () => {
  isComplete.value = true
  console.log('所有卡牌动画完成')
}
</script>

<style scoped>
.example-container {
  position: relative;
  width: 100vw;
  height: 100vh;
  background: radial-gradient(
    ellipse at center,
    #2d1b4e 0%,
    #1a0a2e 70%,
    #0a0014 100%
  );
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40px;
  color: white;
}

h2 {
  font-family: var(--font-title, 'Cinzel', serif);
  font-size: 2rem;
  color: var(--gold-primary, #d4af37);
  margin-bottom: 40px;
}

.deck-area {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
}

.card-deck {
  width: 128px;
  height: 208px;
  background: linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%);
  border: 2px solid #b8860b;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #d4af37;
  font-size: 18px;
  font-weight: 600;
}

.targets-area {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.target-position {
  position: absolute;
  width: 128px;
  height: 208px;
  border: 2px dashed rgba(212, 175, 55, 0.5);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: rgba(212, 175, 55, 0.7);
  font-size: 14px;
  transform: translate(-50%, -50%);
}

.controls {
  position: fixed;
  bottom: 40px;
  display: flex;
  gap: 16px;
  z-index: 1000;
}

.btn-primary,
.btn-secondary {
  padding: 12px 32px;
  min-height: 48px;
  font-family: var(--font-title, 'Cinzel', serif);
  font-size: 16px;
  font-weight: 600;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary {
  background: linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%);
  color: #1a0a2e;
  border: none;
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.btn-secondary {
  background: transparent;
  color: #d4af37;
  border: 2px solid #d4af37;
}

.btn-secondary:hover {
  background: #d4af37;
  color: #1a0a2e;
}

.status {
  position: fixed;
  top: 40px;
  right: 40px;
  background: rgba(45, 27, 78, 0.8);
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 8px;
  padding: 16px;
  z-index: 1000;
}

.status p {
  margin: 4px 0;
  color: #b8b8c0;
}

.status p:last-child {
  color: #d4af37;
  font-weight: 600;
}
</style>
