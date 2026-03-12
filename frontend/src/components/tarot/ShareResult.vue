<template>
  <div class="share-result">
    <!-- 分享预览卡片 -->
    <div class="preview-card card" ref="shareCardRef">
      <!-- 背景渐变 -->
      <div class="share-background"></div>

      <!-- 内容区域 -->
      <div class="share-content">
        <!-- 标题区 -->
        <div class="share-header">
          <h2 class="spread-title">{{ spreadName }}</h2>
          <div class="watermark">塔罗牌AI占卜</div>
        </div>

        <!-- 卡牌展示区 -->
        <div class="cards-container" :class="cardsLayoutClass">
          <div
            v-for="(card, index) in cards"
            :key="card.id"
            class="card-item"
            :class="{ 'reversed': card.isReversed }"
          >
            <div class="card-wrapper">
              <img
                v-if="card.imageUrl"
                :src="card.imageUrl"
                :alt="card.name"
                class="card-img"
              />
              <div v-else class="card-placeholder">
                <span class="card-placeholder-text">{{ card.name }}</span>
              </div>
            </div>
            <div class="card-position-label">{{ index + 1 }}</div>
          </div>
        </div>

        <!-- 解读摘要区 -->
        <div class="interpretation-section">
          <h3 class="interpretation-title">占卜解读</h3>
          <p class="interpretation-text">{{ interpretationSummary }}</p>
        </div>
      </div>
    </div>

    <!-- 操作按钮组 -->
    <div class="action-buttons">
      <button
        class="btn-secondary share-btn"
        @click="handleCopyLink"
        :disabled="isGenerating"
        aria-label="复制分享链接"
      >
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/>
          <path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>
        </svg>
        <span>{{ copyButtonText }}</span>
      </button>

      <button
        class="btn-primary download-btn"
        @click="handleDownload"
        :disabled="isGenerating"
        aria-label="下载分享图片"
      >
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
          <polyline points="7 10 12 15 17 10"/>
          <line x1="12" y1="15" x2="12" y2="3"/>
        </svg>
        <span>{{ isGenerating ? '生成中...' : '下载图片' }}</span>
      </button>
    </div>

    <!-- 提示信息 -->
    <div v-if="message" class="message" :class="messageType">
      {{ message }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

/**
 * IMPORTANT: 此组件需要安装 html2canvas 依赖
 * 运行命令: npm install html2canvas
 * 或: pnpm add html2canvas
 */

// Props 定义
interface Card {
  id: string
  name: string
  imageUrl: string
  isReversed?: boolean
}

interface Props {
  cards: Card[]
  interpretation: string
  spreadName: string
  divinationId?: string
}

const props = withDefaults(defineProps<Props>(), {
  cards: () => [],
  interpretation: '',
  spreadName: '塔罗占卜',
  divinationId: ''
})

// Emits 定义
const emit = defineEmits<{
  share: []
  download: []
}>()

// 响应式状态
const shareCardRef = ref<HTMLElement | null>(null)
const isGenerating = ref(false)
const message = ref('')
const messageType = ref<'success' | 'error' | ''>('')
const copyButtonText = ref('复制链接')

// 计算解读摘要（最多200字）
const interpretationSummary = computed(() => {
  if (props.interpretation.length <= 200) {
    return props.interpretation
  }
  return props.interpretation.slice(0, 197) + '...'
})

// 计算卡牌布局类型
const cardsLayoutClass = computed(() => {
  const count = props.cards.length
  if (count === 1) return 'layout-single'
  if (count === 3) return 'layout-three'
  if (count <= 5) return 'layout-row'
  if (count === 10) return 'layout-celtic'
  return 'layout-grid'
})

// 显示消息提示
const showMessage = (text: string, type: 'success' | 'error') => {
  message.value = text
  messageType.value = type
  setTimeout(() => {
    message.value = ''
    messageType.value = ''
  }, 3000)
}

// 复制分享链接
const handleCopyLink = async () => {
  try {
    const shareUrl = props.divinationId
      ? `${window.location.origin}/result/${props.divinationId}`
      : window.location.href

    await navigator.clipboard.writeText(shareUrl)

    copyButtonText.value = '已复制'
    showMessage('分享链接已复制到剪贴板', 'success')
    emit('share')

    setTimeout(() => {
      copyButtonText.value = '复制链接'
    }, 2000)
  } catch (error) {
    console.error('复制链接失败:', error)
    showMessage('复制失败，请手动复制链接', 'error')
  }
}

// 下载分享图片
const handleDownload = async () => {
  if (!shareCardRef.value) {
    showMessage('图片生成失败，请重试', 'error')
    return
  }

  isGenerating.value = true

  try {
    // 动态导入 html2canvas
    const html2canvas = await import('html2canvas').then(m => m.default)

    // 生成图片
    const canvas = await html2canvas(shareCardRef.value, {
      scale: 2, // 提高清晰度
      backgroundColor: '#1a0a2e',
      logging: false,
      useCORS: true,
      allowTaint: true,
      width: 1080,
      height: 1920,
      windowWidth: 1080,
      windowHeight: 1920,
    })

    // 转换为 Blob
    canvas.toBlob((blob: Blob | null) => {
      if (!blob) {
        showMessage('图片生成失败', 'error')
        isGenerating.value = false
        return
      }

      // 创建下载链接
      const url = URL.createObjectURL(blob)
      const link = document.createElement('a')
      link.href = url
      link.download = `tarot-reading-${Date.now()}.png`
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)
      URL.revokeObjectURL(url)

      showMessage('图片已保存到本地', 'success')
      emit('download')
      isGenerating.value = false
    }, 'image/png')
  } catch (error) {
    console.error('生成图片失败:', error)

    // 如果是依赖缺失错误
    if (error instanceof Error && error.message.includes('html2canvas')) {
      showMessage('请先安装 html2canvas 依赖: npm install html2canvas', 'error')
    } else {
      showMessage('图片生成失败，请重试', 'error')
    }

    isGenerating.value = false
  }
}
</script>

<style scoped>
/* 主容器 */
.share-result {
  width: 100%;
  max-width: 600px;
  margin: 0 auto;
  padding: var(--space-4);
}

/* 预览卡片 */
.preview-card {
  position: relative;
  width: 100%;
  aspect-ratio: 9 / 16;
  overflow: hidden;
  margin-bottom: var(--space-6);
}

/* 背景渐变 */
.share-background {
  position: absolute;
  inset: 0;
  background: radial-gradient(
    ellipse at center,
    #2d1b4e 0%,
    #1a0a2e 70%,
    #0a0014 100%
  );
}

/* 内容区域 */
.share-content {
  position: relative;
  z-index: 1;
  height: 100%;
  display: flex;
  flex-direction: column;
  padding: var(--space-8);
}

/* 标题区 */
.share-header {
  text-align: center;
  margin-bottom: var(--space-6);
}

.spread-title {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 2rem;
  font-weight: 700;
  color: var(--gold-primary, #d4af37);
  margin-bottom: var(--space-3);
  text-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.watermark {
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  font-size: 0.875rem;
  color: var(--text-secondary, #b8b8c0);
  letter-spacing: 0.1em;
}

/* 卡牌容器 */
.cards-container {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-4);
  margin-bottom: var(--space-6);
  flex-wrap: wrap;
}

/* 单张卡牌布局 */
.layout-single {
  justify-content: center;
}

.layout-single .card-item {
  width: 200px;
  height: 326px;
}

/* 三张卡牌横排 */
.layout-three {
  justify-content: space-evenly;
}

.layout-three .card-item {
  width: 128px;
  height: 208px;
}

/* 横排布局（4-5张） */
.layout-row {
  justify-content: space-evenly;
}

.layout-row .card-item {
  width: 100px;
  height: 163px;
}

/* 网格布局（6-9张） */
.layout-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--space-3);
}

.layout-grid .card-item {
  width: 100%;
  aspect-ratio: 13 / 21;
}

/* 凯尔特十字布局（10张） */
.layout-celtic {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-template-rows: repeat(4, 1fr);
  gap: var(--space-2);
  max-width: 400px;
  margin: 0 auto;
}

.layout-celtic .card-item {
  width: 100%;
  aspect-ratio: 13 / 21;
}

.layout-celtic .card-item:nth-child(1) {
  grid-column: 2;
  grid-row: 2;
}

.layout-celtic .card-item:nth-child(2) {
  grid-column: 2;
  grid-row: 2;
  transform: rotate(90deg);
}

/* 卡牌项 */
.card-item {
  position: relative;
  flex-shrink: 0;
}

.card-wrapper {
  width: 100%;
  height: 100%;
  border-radius: 8px;
  overflow: hidden;
  border: 2px solid var(--gold-dark, #b8860b);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
  background: white;
}

.card-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* 逆位卡牌 */
.card-item.reversed .card-wrapper {
  transform: rotate(180deg);
}

/* 卡牌占位符 */
.card-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #f4e4bc 0%, #ffffff 100%);
  padding: var(--space-3);
}

.card-placeholder-text {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1a0a2e;
  text-align: center;
  word-break: break-word;
}

/* 位置标签 */
.card-position-label {
  position: absolute;
  top: -8px;
  left: -8px;
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%);
  color: #1a0a2e;
  font-family: 'Cinzel', serif;
  font-size: 12px;
  font-weight: 700;
  border-radius: 50%;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
  z-index: 10;
}

/* 解读区域 */
.interpretation-section {
  background: rgba(45, 27, 78, 0.6);
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 12px;
  padding: var(--space-5);
  backdrop-filter: blur(10px);
}

.interpretation-title {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--gold-light, #f4e4bc);
  margin-bottom: var(--space-3);
  text-align: center;
}

.interpretation-text {
  font-family: 'Inter', 'Noto Sans SC', sans-serif;
  font-size: 0.875rem;
  line-height: 1.6;
  color: var(--text-primary, #ffffff);
  text-align: center;
}

/* 操作按钮组 */
.action-buttons {
  display: flex;
  gap: var(--space-4);
  justify-content: center;
  flex-wrap: wrap;
}

/* 次级按钮（分享按钮） */
.btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px 32px;
  min-height: 48px;
  background: transparent;
  color: var(--gold-primary, #d4af37);
  border: 2px solid var(--gold-primary, #d4af37);
  border-radius: 4px;
  font-family: 'Cinzel', serif;
  font-size: 16px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover:not(:disabled) {
  background: var(--gold-primary, #d4af37);
  color: #1a0a2e;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.5);
}

.btn-secondary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* 主按钮（下载按钮） */
.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px 32px;
  min-height: 48px;
  background: linear-gradient(
    135deg,
    #d4af37 0%,
    #f4e4bc 50%,
    #d4af37 100%
  );
  color: #1a0a2e;
  border: none;
  border-radius: 4px;
  font-family: 'Cinzel', serif;
  font-size: 16px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.btn-primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.5),
              0 0 40px rgba(212, 175, 55, 0.3),
              0 0 60px rgba(212, 175, 55, 0.2);
}

.btn-primary:active:not(:disabled) {
  transform: translateY(0);
}

.btn-primary:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

/* 图标 */
.icon {
  width: 20px;
  height: 20px;
}

/* 提示信息 */
.message {
  margin-top: var(--space-4);
  padding: var(--space-3) var(--space-4);
  border-radius: 8px;
  text-align: center;
  font-size: 0.875rem;
  animation: fadeInUp 0.3s ease;
}

.message.success {
  background: rgba(76, 175, 80, 0.2);
  border: 1px solid rgba(76, 175, 80, 0.5);
  color: #4caf50;
}

.message.error {
  background: rgba(244, 67, 54, 0.2);
  border: 1px solid rgba(244, 67, 54, 0.5);
  color: #f44336;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 响应式适配 */
@media (max-width: 640px) {
  .share-result {
    padding: var(--space-3);
  }

  .share-content {
    padding: var(--space-5);
  }

  .spread-title {
    font-size: 1.5rem;
  }

  .layout-three .card-item {
    width: 100px;
    height: 163px;
  }

  .layout-row .card-item {
    width: 80px;
    height: 130px;
  }

  .action-buttons {
    flex-direction: column;
    width: 100%;
  }

  .btn-secondary,
  .btn-primary {
    width: 100%;
  }
}
</style>
