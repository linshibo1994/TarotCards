<template>
  <div class="example-container">
    <h1>AIInterpretation 组件示例</h1>

    <div class="controls">
      <button @click="loadInterpretation(false)">加载解读(直接显示)</button>
      <button @click="loadInterpretation(true)">加载解读(流式显示)</button>
      <button @click="showLoading">显示加载状态</button>
      <button @click="clearInterpretation">清空内容</button>
    </div>

    <div class="interpretation-wrapper">
      <AIInterpretation
        :interpretation="interpretation"
        :is-loading="isLoading"
        :is-streaming="isStreaming"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import AIInterpretation from './AIInterpretation.vue'

// 状态
const interpretation = ref<any>(null)
const isLoading = ref(false)
const isStreaming = ref(false)

// 模拟解读数据
const mockInterpretation = {
  summary: '您的事业正处于一个重要的转折点。从牌面来看，过去的勇敢尝试为现在的发展奠定了基础，您正在积极地推进各项计划。未来充满希望，成功就在眼前。',
  card_readings: [
    {
      position: 1,
      reading: '愚者牌出现在过去位置，表明您曾经勇敢地踏出了第一步，开始了全新的职业旅程。那时的您充满信任和纯真，敢于冒险，不惧怕未知。这种勇气是您现在成就的基石。'
    },
    {
      position: 2,
      reading: '战车牌在现在位置，说明您当前正处于快速前进的阶段。您有明确的目标，并且正在克服障碍、突破困难。保持这种决心和专注，您正走在正确的道路上。'
    },
    {
      position: 3,
      reading: '太阳牌出现在未来位置，这是一个非常积极的信号。它预示着光明、成功和认可即将到来。您的努力会得到应有的回报，事业将迎来辉煌的时刻。'
    }
  ],
  advice: '建议您保持当前的积极态度和行动力。不要因为小的挫折而气馁，继续推进您的计划。同时，记得在忙碌中保持内心的平衡，庆祝每一个小的胜利。成功需要时间，但您已经走在正确的道路上了。相信自己，保持信心，美好的未来正在向您招手。'
}

// 方法
const loadInterpretation = (streaming: boolean) => {
  isLoading.value = false
  isStreaming.value = streaming
  interpretation.value = mockInterpretation
}

const showLoading = () => {
  isLoading.value = true
  interpretation.value = null

  // 模拟3秒后加载完成
  setTimeout(() => {
    loadInterpretation(true)
  }, 3000)
}

const clearInterpretation = () => {
  isLoading.value = false
  interpretation.value = null
}
</script>

<style scoped>
.example-container {
  padding: 40px;
  background: #1a0a2e;
  min-height: 100vh;
}

h1 {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 32px;
  color: #d4af37;
  text-align: center;
  margin-bottom: 40px;
}

.controls {
  display: flex;
  gap: 16px;
  justify-content: center;
  margin-bottom: 40px;
  flex-wrap: wrap;
}

.controls button {
  padding: 12px 24px;
  background: linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%);
  color: #1a0a2e;
  border: none;
  border-radius: 4px;
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.controls button:hover {
  transform: translateY(-2px);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.controls button:active {
  transform: translateY(0);
}

.interpretation-wrapper {
  max-width: 1200px;
  margin: 0 auto;
}
</style>
