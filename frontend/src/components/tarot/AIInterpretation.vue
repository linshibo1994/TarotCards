<template>
  <div class="ai-interpretation">
    <!-- 加载状态 -->
    <div v-if="isLoading" class="loading-container">
      <div class="loading-pulse">
        <div class="pulse-circle"></div>
        <div class="pulse-circle"></div>
        <div class="pulse-circle"></div>
      </div>
      <p class="loading-text">AI正在解读中...</p>
    </div>

    <!-- 解读内容 -->
    <div v-else-if="interpretation" class="interpretation-content">
      <!-- 综合解读 -->
      <InterpretationSection
        title="综合解读"
        :content="displayedSummary"
        :is-expanded="expandedSections.summary"
        :is-streaming="isStreaming && currentStreamingSection === 'summary'"
        @toggle="toggleSection('summary')"
      />

      <!-- 每张牌解读 -->
      <InterpretationSection
        v-for="(cardReading, index) in interpretation.card_readings"
        :key="`card-${cardReading.position}`"
        :title="`位置 ${cardReading.position} 解读`"
        :content="getDisplayedCardReading(index)"
        :is-expanded="expandedSections[`card-${index}`]"
        :is-streaming="isStreaming && currentStreamingSection === `card-${index}`"
        @toggle="toggleSection(`card-${index}`)"
      />

      <!-- 建议指引 -->
      <InterpretationSection
        title="建议指引"
        :content="displayedAdvice"
        :is-expanded="expandedSections.advice"
        :is-streaming="isStreaming && currentStreamingSection === 'advice'"
        @toggle="toggleSection('advice')"
      />
    </div>

    <!-- 空状态 -->
    <div v-else class="empty-state">
      <p class="empty-text">暂无解读内容</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, onUnmounted } from 'vue'

// 类型定义
interface CardReading {
  position: number
  reading: string
}

interface Interpretation {
  summary: string
  card_readings: CardReading[]
  advice: string
}

interface Props {
  interpretation?: Interpretation
  isLoading?: boolean
  isStreaming?: boolean
}

// Props
const props = withDefaults(defineProps<Props>(), {
  interpretation: undefined,
  isLoading: false,
  isStreaming: false
})

// Emits
const emit = defineEmits<{
  'streaming-complete': []
}>()

// 状态管理
const expandedSections = ref<Record<string, boolean>>({
  summary: true,
  advice: true
})

// 当前流式显示的区块
const currentStreamingSection = ref<string>('summary')

// 流式显示的文本内容
const displayedSummary = ref<string>('')
const displayedCardReadings = ref<string[]>([])
const displayedAdvice = ref<string>('')

// 存储所有活动的计时器,用于清理
const activeTimers = ref<number[]>([])

// 计算属性
const getDisplayedCardReading = (index: number) => {
  return displayedCardReadings.value[index] || ''
}

// 方法
const toggleSection = (section: string) => {
  expandedSections.value[section] = !expandedSections.value[section]
}

// 初始化所有卡牌区块为展开状态
const initializeCardSections = () => {
  if (props.interpretation?.card_readings) {
    props.interpretation.card_readings.forEach((_, index) => {
      expandedSections.value[`card-${index}`] = true
    })
  }
}

// 清理所有计时器
const clearAllTimers = () => {
  activeTimers.value.forEach(timer => clearInterval(timer))
  activeTimers.value = []
}

// 异步流式显示所有内容
const streamAllContent = async (interpretation: Interpretation) => {
  // 清理之前的计时器
  clearAllTimers()

  // 重置显示内容
  displayedSummary.value = ''
  displayedCardReadings.value = new Array(interpretation.card_readings.length).fill('')
  displayedAdvice.value = ''

  try {
    // 1. 显示综合解读
    currentStreamingSection.value = 'summary'
    let currentText = ''
    let index = 0

    await new Promise<void>((resolve) => {
      const interval = setInterval(() => {
        if (index < interpretation.summary.length) {
          currentText += interpretation.summary[index]
          displayedSummary.value = currentText
          index++
        } else {
          clearInterval(interval)
          resolve()
        }
      }, 30) as unknown as number
      activeTimers.value.push(interval)
    })

    // 2. 依次显示每张卡牌解读
    for (let i = 0; i < interpretation.card_readings.length; i++) {
      currentStreamingSection.value = `card-${i}`
      const cardReading = interpretation.card_readings[i].reading
      currentText = ''
      index = 0

      await new Promise<void>((resolve) => {
        const interval = setInterval(() => {
          if (index < cardReading.length) {
            currentText += cardReading[index]
            displayedCardReadings.value[i] = currentText
            index++
          } else {
            clearInterval(interval)
            resolve()
          }
        }, 20) as unknown as number
        activeTimers.value.push(interval)
      })

      // 卡牌间的延迟
      await new Promise(resolve => setTimeout(resolve, 100))
    }

    // 3. 显示建议指引
    currentStreamingSection.value = 'advice'
    currentText = ''
    index = 0

    await new Promise<void>((resolve) => {
      const interval = setInterval(() => {
        if (index < interpretation.advice.length) {
          currentText += interpretation.advice[index]
          displayedAdvice.value = currentText
          index++
        } else {
          clearInterval(interval)
          resolve()
        }
      }, 30) as unknown as number
      activeTimers.value.push(interval)
    })

    // 流式显示完成，发送事件
    emit('streaming-complete')

  } catch (error) {
    console.error('流式显示出错:', error)
    // 出错时直接显示所有内容
    displayedSummary.value = interpretation.summary
    displayedCardReadings.value = interpretation.card_readings.map(cr => cr.reading)
    displayedAdvice.value = interpretation.advice
  }
}

// 监听解读内容变化
watch(
  () => props.interpretation,
  (newVal) => {
    if (newVal) {
      initializeCardSections()

      if (props.isStreaming) {
        // 流式显示模式
        streamAllContent(newVal)
      } else {
        // 非流式显示,直接显示所有内容
        displayedSummary.value = newVal.summary
        displayedCardReadings.value = newVal.card_readings.map(cr => cr.reading)
        displayedAdvice.value = newVal.advice
      }
    }
  },
  { immediate: true }
)

// 组件销毁时清理计时器
onUnmounted(() => {
  clearAllTimers()
})
</script>

<script lang="ts">
// 区块组件 - 使用渲染函数避免运行时模板编译
import { defineComponent, computed as vueComputed, h, Transition, withDirectives, vShow } from 'vue'

export const InterpretationSection = defineComponent({
  name: 'InterpretationSection',
  props: {
    title: {
      type: String,
      required: true
    },
    content: {
      type: String,
      required: true
    },
    isExpanded: {
      type: Boolean,
      default: true
    },
    isStreaming: {
      type: Boolean,
      default: false
    }
  },
  emits: ['toggle'],
  setup(props, { emit }) {
    const handleToggle = () => {
      emit('toggle')
    }

    const iconRotation = vueComputed(() => {
      return props.isExpanded ? 'rotate(180deg)' : 'rotate(0deg)'
    })

    return () => h('div', { class: 'interpretation-section' }, [
      // 标题区域
      h('div', { class: 'section-header', onClick: handleToggle }, [
        h('h3', { class: 'section-title' }, props.title),
        h('button', { class: 'toggle-button', style: { transform: iconRotation.value } }, [
          h('svg', {
            width: '20',
            height: '20',
            viewBox: '0 0 20 20',
            fill: 'none',
            xmlns: 'http://www.w3.org/2000/svg'
          }, [
            h('path', {
              d: 'M5 7.5L10 12.5L15 7.5',
              stroke: 'currentColor',
              'stroke-width': '2',
              'stroke-linecap': 'round',
              'stroke-linejoin': 'round'
            })
          ])
        ])
      ]),
      // 内容区域 - 带过渡动画
      h(Transition, { name: 'section-expand' }, () => [
        withDirectives(
          h('div', { class: 'section-content' }, [
            h('p', {
              class: ['content-text', { streaming: props.isStreaming }]
            }, [
              props.content,
              props.isStreaming ? h('span', { class: 'cursor-blink' }, '|') : null
            ])
          ]),
          [[vShow, props.isExpanded]]
        )
      ])
    ])
  }
})
</script>

<style scoped>
/* 主容器 */
.ai-interpretation {
  width: 100%;
  max-width: 800px;
  margin: 0 auto;
}

/* 加载状态 */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 48px 24px;
  background: linear-gradient(
    135deg,
    rgba(45, 27, 78, 0.8) 0%,
    rgba(26, 10, 46, 0.9) 100%
  );
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 16px;
  backdrop-filter: blur(10px);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.loading-pulse {
  display: flex;
  gap: 12px;
  margin-bottom: 24px;
}

.pulse-circle {
  width: 12px;
  height: 12px;
  background: var(--gold-primary, #d4af37);
  border-radius: 50%;
  animation: pulse-glow 1.5s ease-in-out infinite;
}

.pulse-circle:nth-child(2) {
  animation-delay: 0.2s;
}

.pulse-circle:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes pulse-glow {
  0%, 100% {
    opacity: 0.3;
    transform: scale(1);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.3);
  }
  50% {
    opacity: 1;
    transform: scale(1.3);
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.6);
  }
}

.loading-text {
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  font-size: 16px;
  color: var(--text-secondary, #b8b8c0);
  margin: 0;
}

/* 解读内容 */
.interpretation-content {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* 区块样式 */
.interpretation-section {
  background: linear-gradient(
    135deg,
    rgba(45, 27, 78, 0.8) 0%,
    rgba(26, 10, 46, 0.9) 100%
  );
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 16px;
  backdrop-filter: blur(10px);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  overflow: hidden;
  transition: all 0.3s ease;
}

.interpretation-section:hover {
  border-color: rgba(212, 175, 55, 0.4);
  box-shadow: 0 12px 48px rgba(0, 0, 0, 0.4), 0 0 20px rgba(212, 175, 55, 0.1);
}

/* 区块标题 */
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 24px;
  cursor: pointer;
  user-select: none;
  transition: background 0.3s ease;
}

.section-header:hover {
  background: rgba(255, 255, 255, 0.03);
}

.section-title {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 20px;
  font-weight: 600;
  color: var(--gold-primary, #d4af37);
  margin: 0;
  letter-spacing: 0.05em;
}

.toggle-button {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  background: transparent;
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 50%;
  cursor: pointer;
  color: var(--gold-primary, #d4af37);
  transition: all 0.3s ease;
}

.toggle-button:hover {
  background: rgba(212, 175, 55, 0.1);
  border-color: var(--gold-primary, #d4af37);
}

/* 区块内容 */
.section-content {
  padding: 0 24px 24px;
}

.content-text {
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  font-size: 16px;
  line-height: 1.8;
  color: var(--text-primary, #ffffff);
  margin: 0;
  white-space: pre-wrap;
  word-break: break-word;
}

.content-text.streaming {
  position: relative;
}

.cursor-blink {
  display: inline-block;
  margin-left: 2px;
  color: var(--gold-primary, #d4af37);
  animation: blink 1s step-end infinite;
}

@keyframes blink {
  0%, 50% {
    opacity: 1;
  }
  51%, 100% {
    opacity: 0;
  }
}

/* 展开/收起动画 */
.section-expand-enter-active,
.section-expand-leave-active {
  transition: all 0.3s ease;
  overflow: hidden;
}

.section-expand-enter-from,
.section-expand-leave-to {
  max-height: 0;
  opacity: 0;
}

.section-expand-enter-to,
.section-expand-leave-from {
  max-height: 2000px;
  opacity: 1;
}

/* 空状态 */
.empty-state {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 48px 24px;
  background: linear-gradient(
    135deg,
    rgba(45, 27, 78, 0.8) 0%,
    rgba(26, 10, 46, 0.9) 100%
  );
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 16px;
  backdrop-filter: blur(10px);
}

.empty-text {
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  font-size: 16px;
  color: var(--text-secondary, #b8b8c0);
  margin: 0;
}

/* 响应式 */
@media (max-width: 768px) {
  .section-header {
    padding: 16px 20px;
  }

  .section-title {
    font-size: 18px;
  }

  .section-content {
    padding: 0 20px 20px;
  }

  .content-text {
    font-size: 15px;
    line-height: 1.7;
  }

  .loading-container,
  .empty-state {
    padding: 40px 20px;
  }
}
</style>
