<template>
  <div class="min-h-screen relative flex flex-col overflow-hidden bg-transparent">
    <!-- StarBackground moved to App.vue -->

    <!-- 页头 -->
    <Header />

    <!-- 主内容区 -->
    <main class="flex-grow container mx-auto px-4 py-6 sm:py-8 lg:py-8 z-10 lg:h-[calc(100vh-80px)] lg:overflow-hidden">
      <div v-if="readingResult" class="w-full max-w-7xl mx-auto h-full flex flex-col">
        <!-- 页面标题区 (非滚动) -->
        <div class="text-center mb-6 shrink-0 animate-fade-in-up">
          <h1 class="text-3xl sm:text-4xl lg:text-5xl font-title text-gold-light mb-2">
            占卜解读
          </h1>
          <div class="space-y-1">
            <p v-if="readingResult.question" class="text-base sm:text-lg text-text-secondary truncate max-w-2xl mx-auto">
              问题: <span class="text-gold-primary italic">{{ readingResult.question }}</span>
            </p>
            <p v-if="selectedSpread" class="text-xs text-text-tertiary">
              牌阵: {{ selectedSpread.displayName || selectedSpread.name }} ·
              {{ readingResult.date.toLocaleDateString() }}
            </p>
          </div>
        </div>

        <!-- 主要内容区域 (网格布局) -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 lg:h-full lg:overflow-hidden min-h-0">
          
          <!-- 左侧：牌面展示区 -->
          <div class="lg:col-span-5 xl:col-span-4 lg:h-full lg:overflow-y-auto pr-2 custom-scrollbar">
            <div class="card-container h-full">
              <h2 class="section-title sticky top-0 bg-mystical-dark/90 backdrop-blur z-10 py-2 -mt-2 mb-4 border-b border-white/5">
                抽取的牌
              </h2>

              <!-- 根据牌阵类型动态渲染 -->
              <div v-if="isSpreadType('celtic_cross')" class="celtic-cross-wrapper">
                <CelticCrossLayout
                  :cards="celticCrossCards"
                  :revealed-positions="revealedPositions"
                  @reveal="handleReveal"
                />
              </div>
              
              <!-- (其他牌阵布局代码保持不变...) -->
              <div v-else-if="isSpreadType('three_card')" class="three-card-layout">
                <div
                  v-for="(card, index) in readingResult.cards"
                  :key="index"
                  class="card-item-wrapper card-entrance"
                  :style="{ '--entrance-delay': `${index * 0.15}s` }"
                  @click="openCardDetail(card.id)"
                >
                  <div class="position-indicator">
                    {{ getPositionName(index) }}
                  </div>
                  <TarotCard
                    :card="card"
                    :is-reversed="card.isReversed"
                    :is-flipped="true"
                    size="md"
                    class="cursor-pointer hover:scale-105 transition-transform"
                  />
                  <div class="card-name-badge">
                    {{ card.name }}
                    <span :class="card.isReversed ? 'badge-reversed' : 'badge-upright'">
                      {{ card.isReversed ? '逆位' : '正位' }}
                    </span>
                  </div>
                </div>
              </div>

              <div v-else-if="isSpreadType('single')" class="single-card-layout">
                <div
                  v-if="readingResult.cards[0]"
                  class="single-card-wrapper card-entrance"
                  @click="openCardDetail(readingResult.cards[0].id)"
                >
                  <TarotCard
                    :card="readingResult.cards[0]"
                    :is-reversed="readingResult.cards[0].isReversed"
                    :is-flipped="true"
                    size="lg"
                    class="cursor-pointer hover:scale-105 transition-transform"
                  />
                  <div class="card-info-overlay">
                    <h3 class="text-2xl font-title text-gold-light mb-2">
                      {{ readingResult.cards[0].name }}
                    </h3>
                    <div :class="readingResult.cards[0].isReversed ? 'badge-reversed' : 'badge-upright'">
                      {{ readingResult.cards[0].isReversed ? '逆位' : '正位' }}
                    </div>
                    <p class="text-sm text-text-secondary mt-2">
                      点击查看详细牌义
                    </p>
                  </div>
                </div>
              </div>

              <!-- 通用列表模式（其他牌阵） -->
              <div v-else class="cards-list">
                <div
                  v-for="(card, index) in readingResult.cards"
                  :key="index"
                  class="card-list-item"
                  @click="openCardDetail(card.id)"
                >
                  <div class="card-list-visual">
                    <TarotCard
                      :card="card"
                      :is-reversed="card.isReversed"
                      :is-flipped="true"
                      size="sm"
                    />
                  </div>
                  <div class="card-list-info">
                    <div class="flex items-center gap-2 mb-1">
                      <span class="text-gold-light font-semibold">{{ card.name }}</span>
                      <span :class="card.isReversed ? 'badge-reversed-sm' : 'badge-upright-sm'">
                        {{ card.isReversed ? '逆位' : '正位' }}
                      </span>
                    </div>
                    <p class="text-xs text-text-tertiary">
                      {{ card.positionMeaning || `位置 ${index + 1}` }}
                    </p>
                  </div>
                </div>
              </div>

              <!-- 查看详情提示 -->
              <p class="text-xs text-text-tertiary text-center mt-4 pb-4">
                点击任意卡牌查看详细牌义
              </p>
            </div>
          </div>

          <!-- 右侧：解读与追问区 -->
          <div class="lg:col-span-7 xl:col-span-8 lg:h-full lg:overflow-y-auto pr-2 custom-scrollbar space-y-6 pb-20">
            <!-- AI 解读区 -->
            <div class="card-container">
              <h2 class="section-title flex items-center gap-2 sticky top-0 bg-mystical-dark/90 backdrop-blur z-10 py-2 -mt-2 mb-4 border-b border-white/5">
                启示与指引
              </h2>
              
              <!-- (AIInterpretation 组件及后续内容保持不变...) -->
              <AIInterpretation
                :interpretation="interpretationData"
                :is-loading="false"
                :is-streaming="isInterpretationStreaming"
                @streaming-complete="isInterpretationStreaming = false"
              />

              <!-- 操作按钮 -->
              <div class="action-buttons">
                <button
                  @click="showShareModal = true"
                  class="btn-primary"
                >
                  <Share2Icon :size="18" />
                  分享结果
                </button>
                <button
                  @click="router.push('/')"
                  class="btn-secondary"
                >
                  <HomeIcon :size="18" />
                  返回首页
                </button>
                <button
                  @click="router.push('/select')"
                  class="btn-ghost"
                >
                  <RefreshCwIcon :size="18" />
                  重新占卜
                </button>
              </div>
            </div>

            <!-- 追问对话区 -->
            <div class="card-container">
              <h2 class="section-title">继续对话</h2>
              <!-- (追问区内容保持不变...) -->
              <p class="text-sm text-text-secondary mb-4">
                如果您对解读有疑问,可以在这里继续提问
              </p>

              <!-- 追问功能不可用提示 -->
              <div v-if="!readingId" class="alert-warning">
                <AlertCircleIcon :size="18" />
                <p class="text-sm">追问功能暂不可用。请重新进行占卜以启用此功能。</p>
              </div>

              <!-- 对话历史 -->
              <div
                v-if="conversationHistory.length > 0"
                ref="conversationContainerRef"
                class="conversation-history"
              >
                <div
                  v-for="(msg, idx) in conversationHistory"
                  :key="idx"
                  :class="['message', msg.role === 'user' ? 'message-user' : 'message-assistant']"
                >
                  <div class="message-header">
                    <span class="message-author">
                      {{ msg.role === 'user' ? '您' : '塔罗师' }}
                    </span>
                    <span class="message-time">
                      {{ new Date(msg.timestamp).toLocaleTimeString() }}
                    </span>
                  </div>
                  <p class="message-content">{{ msg.content }}</p>
                </div>
              </div>

              <!-- 加载指示器 -->
              <div v-if="isFollowUpLoading" class="loading-indicator">
                <LoaderIcon :size="16" class="animate-spin" />
                <span class="text-sm">塔罗师正在解答...</span>
              </div>

              <!-- 输入区域 -->
              <div class="input-area">
                <textarea
                  v-model="followUpQuestion"
                  placeholder="请输入您的追问..."
                  rows="3"
                  :disabled="isFollowUpLoading || !readingId"
                  class="input-textarea"
                  @keydown.ctrl.enter="sendFollowUp"
                />
                <button
                  @click="sendFollowUp"
                  :disabled="!followUpQuestion.trim() || isFollowUpLoading || !readingId"
                  class="btn-send"
                >
                  <SendIcon :size="18" />
                  发送
                </button>
              </div>
              <p class="text-xs text-text-tertiary mt-2">
                按 Ctrl+Enter 快速发送
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- 无结果时的提示 -->
      <div v-else class="empty-state">
        <div class="empty-state-content">
          <SparklesIcon :size="64" class="text-gold-primary mb-4" />
          <h2 class="text-2xl font-title text-gold-light mb-3">暂无占卜结果</h2>
          <p class="text-text-secondary mb-6">请开始新的占卜以获得指引</p>
          <button @click="router.push('/select')" class="btn-primary">
            开始占卜
          </button>
        </div>
      </div>
    </main>

    <!-- 页脚 -->
    <Footer />

    <!-- 卡牌详情弹窗 -->
    <Teleport to="body">
      <Transition name="modal">
        <div
          v-if="cardDetailVisible"
          class="modal-overlay"
          @click.self="closeCardDetail"
        >
          <div class="modal-content">
            <button
              @click="closeCardDetail"
              class="modal-close"
              aria-label="关闭"
            >
              <XIcon :size="24" />
            </button>

            <div v-if="cardDetailLoading" class="modal-loading">
              <LoaderIcon :size="32" class="animate-spin" />
              <p class="mt-3">加载牌义详情...</p>
            </div>

            <div v-else-if="cardDetailError" class="modal-error">
              <AlertCircleIcon :size="32" />
              <p class="mt-3">{{ cardDetailError }}</p>
            </div>

            <div v-else-if="cardDetail" class="modal-body">
              <!-- 牌名 -->
              <div class="modal-header">
                <h3 class="modal-title">
                  {{ cardDetail.name_cn }}
                  <span class="modal-subtitle">{{ cardDetail.name_en }}</span>
                </h3>
                <div class="modal-meta">
                  <span>元素: {{ cardDetail.element || '未知' }}</span>
                  <span>·</span>
                  <span>{{ cardDetail.arcana_type === 'major' ? '大阿卡纳' : '小阿卡纳' }}</span>
                </div>
              </div>

              <!-- 正逆位含义 -->
              <div class="meanings-grid">
                <div class="meaning-card meaning-upright">
                  <h4 class="meaning-title">正位含义</h4>
                  <p class="meaning-text">
                    {{ cardDetail.upright_meaning?.general || '暂无描述' }}
                  </p>
                  <div class="meaning-keywords">
                    <span class="keywords-label">关键词:</span>
                    <div class="keywords-list">
                      <span
                        v-for="(kw, i) in cardDetail.upright_meaning?.keywords || []"
                        :key="i"
                        class="keyword-tag"
                      >
                        {{ kw }}
                      </span>
                    </div>
                  </div>
                </div>

                <div class="meaning-card meaning-reversed">
                  <h4 class="meaning-title">逆位含义</h4>
                  <p class="meaning-text">
                    {{ cardDetail.reversed_meaning?.general || '暂无描述' }}
                  </p>
                  <div class="meaning-keywords">
                    <span class="keywords-label">关键词:</span>
                    <div class="keywords-list">
                      <span
                        v-for="(kw, i) in cardDetail.reversed_meaning?.keywords || []"
                        :key="i"
                        class="keyword-tag"
                      >
                        {{ kw }}
                      </span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- 象征 -->
              <div v-if="cardDetail.symbolism" class="symbolism-section">
                <h4 class="symbolism-title">象征意义</h4>
                <p class="symbolism-text">{{ cardDetail.symbolism }}</p>
              </div>
            </div>
          </div>
        </div>
      </Transition>
    </Teleport>

    <!-- 分享弹窗 -->
    <Teleport to="body">
      <Transition name="modal">
        <div
          v-if="showShareModal && readingResult"
          class="share-modal-overlay"
          @click.self="showShareModal = false"
        >
          <div class="share-modal-content">
            <button
              @click="showShareModal = false"
              class="share-modal-close"
              aria-label="关闭"
            >
              <XIcon :size="24" />
            </button>
            <ShareResult
              :cards="readingResult.cards.map(c => ({
                id: String(c.id),
                name: c.name,
                imageUrl: c.image,
                isReversed: c.isReversed || false
              }))"
              :interpretation="interpretationSummary"
              :spread-name="selectedSpread?.displayName || selectedSpread?.name || ''"
              :divination-id="readingId || ''"
            />
          </div>
        </div>
      </Transition>
    </Teleport>

    <!-- Toast 提示 -->
    <Teleport to="body">
      <Transition name="toast">
        <div
          v-if="toastMessage"
          :class="['toast', toastType === 'error' ? 'toast-error' : 'toast-success']"
        >
          <AlertCircleIcon v-if="toastType === 'error'" :size="18" />
          <span>{{ toastMessage }}</span>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, nextTick, onMounted, onUnmounted, defineAsyncComponent } from 'vue'
import { useRouter } from 'vue-router'
import { useTarotStore } from '@/stores/tarot'
import { storeToRefs } from 'pinia'
import { tarotApi } from '@/api/tarot'
import { getCardById } from '@/api/cards'
import Header from '@/components/layout/Header.vue'
import Footer from '@/components/layout/Footer.vue'
import TarotCard from '@/components/tarot/TarotCard.vue'
import CelticCrossLayout from '@/components/tarot/CelticCrossLayout.vue'
import AIInterpretation from '@/components/tarot/AIInterpretation.vue'
// ShareResult 懒加载
const ShareResult = defineAsyncComponent(() =>
  import('@/components/tarot/ShareResult.vue')
)
import { Share2Icon, HomeIcon, RefreshCwIcon, AlertCircleIcon, LoaderIcon, SendIcon, XIcon, SparklesIcon } from 'lucide-vue-next'
import { audioManager } from '@/utils/audio'
import type { TarotCard as BackendCard } from '@/types'

// 路由和状态
const router = useRouter()
const store = useTarotStore()
const { readingResult, selectedSpread, conversationHistory, isFollowUpLoading, readingId } =
  storeToRefs(store)

// 本地状态
const followUpQuestion = ref('')
const conversationContainerRef = ref<HTMLElement>()
const cardDetail = ref<BackendCard | null>(null)
const cardDetailVisible = ref(false)
const cardDetailLoading = ref(false)
const cardDetailError = ref('')
const revealedPositions = ref<number[]>([])
const toastMessage = ref('')
const toastType = ref<'success' | 'error' | ''>('')
// AI 打字效果状态
const isInterpretationStreaming = ref(true)

// 显示 toast 提示
function showToast(message: string, type: 'success' | 'error') {
  toastMessage.value = message
  toastType.value = type
  setTimeout(() => {
    toastMessage.value = ''
    toastType.value = ''
  }, 3000)
}

// ESC 键关闭弹窗
function handleEscKey(event: KeyboardEvent) {
  if (event.key === 'Escape') {
    if (showShareModal.value) {
      showShareModal.value = false
    } else if (cardDetailVisible.value) {
      closeCardDetail()
    }
  }
}

// 计算属性
const interpretationSummary = computed(() => {
  return (
    readingResult.value?.interpretationDetail?.summary ||
    readingResult.value?.aiInterpretation ||
    ''
  )
})

const cardReadings = computed(() => {
  return readingResult.value?.interpretationDetail?.card_readings || []
})

const celticCrossCards = computed(() => {
  if (!readingResult.value || !isSpreadType('celtic_cross')) return []
  return readingResult.value.cards.map((card) => ({
    card: {
      id: card.id,
      name: card.name,
      nameEn: card.nameEn,
      image: card.image
    },
    is_reversed: card.isReversed || false
  }))
})

// 格式化为 AIInterpretation 组件所需的数据结构
const interpretationData = computed(() => {
  if (!readingResult.value) return undefined
  return {
    summary: interpretationSummary.value,
    card_readings: cardReadings.value,
    advice: readingResult.value?.interpretationDetail?.advice || ''
  }
})

// 分享弹窗控制
const showShareModal = ref(false)

// 方法
function isSpreadType(type: string): boolean {
  if (!selectedSpread.value) return false
  return (
    selectedSpread.value.apiName === type ||
    selectedSpread.value.name === type ||
    selectedSpread.value.id === type
  )
}

function getPositionName(index: number): string {
  const threeCardPositions = ['过去', '现在', '未来']
  if (isSpreadType('three_card') && index < 3) {
    return threeCardPositions[index]
  }
  return selectedSpread.value?.positions?.[index]?.name || `位置 ${index + 1}`
}

function handleReveal(position: number) {
  if (!revealedPositions.value.includes(position)) {
    revealedPositions.value.push(position)
  }
}

async function openCardDetail(cardId: number) {
  audioManager.playSfx('click')
  cardDetailVisible.value = true
  cardDetailLoading.value = true
  cardDetailError.value = ''
  try {
    const res = await getCardById(cardId)
    cardDetail.value = res.data
  } catch (error) {
    console.error('获取牌义详情失败', error)
    cardDetailError.value = '获取牌义失败，请稍后再试'
  } finally {
    cardDetailLoading.value = false
  }
}

function closeCardDetail() {
  cardDetailVisible.value = false
  cardDetail.value = null
  cardDetailError.value = ''
}

async function sendFollowUp() {
  if (!followUpQuestion.value.trim() || isFollowUpLoading.value || !readingId.value) return

  const questionText = followUpQuestion.value.trim()
  followUpQuestion.value = ''

  // 添加用户消息
  store.addConversationMessage({
    role: 'user',
    content: questionText,
    timestamp: new Date()
  })

  store.setFollowUpLoading(true)

  try {
    const response = await tarotApi.sendFollowUp(readingId.value, questionText)

    if (response.conversation_history?.length) {
      const history = response.conversation_history.map((msg) => ({
        role: msg.role as 'user' | 'assistant',
        content: msg.content,
        timestamp: new Date(msg.timestamp)
      }))
      store.setConversationHistory(history)
    } else {
      store.addConversationMessage({
        role: 'assistant',
        content: response.answer,
        timestamp: new Date()
      })
    }
  } catch (error) {
    console.error('追问失败:', error)
    followUpQuestion.value = questionText
    const history = conversationHistory.value
    if (history.length > 0 && history[history.length - 1].content === questionText) {
      history.pop()
    }
    showToast('追问失败，请稍后重试', 'error')
  } finally {
    store.setFollowUpLoading(false)
  }
}

function scrollToBottom() {
  nextTick(() => {
    if (conversationContainerRef.value) {
      conversationContainerRef.value.scrollTop = conversationContainerRef.value.scrollHeight
    }
  })
}

// 监听对话历史变化
watch(conversationHistory, scrollToBottom, { deep: true })

// 初始化时自动显示所有凯尔特十字牌
onMounted(() => {
  if (isSpreadType('celtic_cross') && readingResult.value) {
    revealedPositions.value = Array.from(
      { length: readingResult.value.cards.length },
      (_, i) => i
    )
  }
  scrollToBottom()
  // 添加 ESC 键监听
  window.addEventListener('keydown', handleEscKey)
})

// 组件销毁时移除事件监听
onUnmounted(() => {
  window.removeEventListener('keydown', handleEscKey)
})
</script>

<style scoped>
/* 容器样式 */
.card-container {
  background: linear-gradient(135deg, rgba(45, 27, 78, 0.8) 0%, rgba(26, 10, 46, 0.9) 100%);
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 16px;
  padding: 1.5rem;
  backdrop-filter: blur(10px);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  transition: border-color 0.3s ease;
}

.card-container:hover {
  border-color: rgba(212, 175, 55, 0.4);
}

/* 标题样式 */
.section-title {
  font-size: 1.5rem;
  font-weight: 600;
  color: var(--gold-light);
  margin-bottom: 1rem;
  font-family: var(--font-title);
}

/* 牌阵布局 */
.celtic-cross-wrapper {
  margin: 2rem 0;
}

.three-card-layout {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 1.5rem;
  padding: 1rem 0;
}

.card-item-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.75rem;
  cursor: pointer;
}

.position-indicator {
  font-size: 0.875rem;
  color: var(--gold-primary);
  font-weight: 600;
}

.card-name-badge {
  text-align: center;
  color: var(--text-primary);
  font-size: 0.875rem;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  align-items: center;
}

.badge-upright,
.badge-reversed {
  display: inline-block;
  padding: 0.125rem 0.5rem;
  font-size: 0.75rem;
  border-radius: 4px;
  font-weight: 600;
}

.badge-upright {
  background: rgba(74, 222, 128, 0.2);
  color: #4ade80;
  border: 1px solid rgba(74, 222, 128, 0.3);
}

.badge-reversed {
  background: rgba(248, 113, 113, 0.2);
  color: #f87171;
  border: 1px solid rgba(248, 113, 113, 0.3);
}

.badge-upright-sm,
.badge-reversed-sm {
  padding: 0.125rem 0.375rem;
  font-size: 0.625rem;
  border-radius: 3px;
  font-weight: 600;
}

.badge-upright-sm {
  background: rgba(74, 222, 128, 0.2);
  color: #4ade80;
}

.badge-reversed-sm {
  background: rgba(248, 113, 113, 0.2);
  color: #f87171;
}

/* 单张牌布局 */
.single-card-layout {
  display: flex;
  justify-content: center;
  padding: 2rem 0;
}

.single-card-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
  cursor: pointer;
}

.card-info-overlay {
  text-align: center;
  padding: 1rem;
  background: rgba(26, 10, 46, 0.6);
  border-radius: 12px;
  border: 1px solid rgba(212, 175, 55, 0.3);
  min-width: 200px;
}

/* 卡牌列表样式 */
.cards-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.card-list-item {
  display: flex;
  gap: 1rem;
  padding: 1rem;
  background: rgba(26, 10, 46, 0.4);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  cursor: pointer;
  transition: all 0.3s ease;
}

.card-list-item:hover {
  border-color: var(--gold-primary);
  background: rgba(26, 10, 46, 0.6);
}

.card-list-visual {
  flex-shrink: 0;
}

.card-list-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

/* 解读内容样式 */
.interpretation-content {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.interpretation-section {
  padding: 1.5rem;
  background: rgba(0, 0, 0, 0.2);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.interpretation-subtitle {
  font-size: 1.125rem;
  font-weight: 600;
  color: var(--gold-primary);
  margin-bottom: 0.75rem;
}

.interpretation-text {
  font-size: 1rem;
  line-height: 1.8;
  color: var(--text-secondary);
  white-space: pre-wrap;
}

.advice-section {
  background: rgba(212, 175, 55, 0.05);
  border-color: rgba(212, 175, 55, 0.2);
}

.card-reading-item {
  padding: 1rem;
  background: rgba(0, 0, 0, 0.1);
  border-radius: 8px;
  border-left: 3px solid var(--gold-primary);
}

.card-reading-header {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  font-size: 0.875rem;
}

.card-reading-position {
  color: var(--text-tertiary);
}

.card-reading-text {
  font-size: 0.875rem;
  line-height: 1.6;
  color: var(--text-secondary);
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-top: 2rem;
  padding-top: 1.5rem;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.btn-primary,
.btn-secondary,
.btn-ghost,
.btn-send {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.875rem;
  transition: all 0.3s ease;
  cursor: pointer;
  border: none;
}

.btn-primary {
  background: linear-gradient(135deg, var(--gold-primary) 0%, var(--gold-light) 50%, var(--gold-primary) 100%);
  color: var(--mystical-dark);
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.btn-primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  background: transparent;
  color: var(--gold-primary);
  border: 2px solid var(--gold-primary);
}

.btn-secondary:hover {
  background: var(--gold-primary);
  color: var(--mystical-dark);
}

.btn-ghost {
  background: transparent;
  color: var(--text-secondary);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.btn-ghost:hover {
  border-color: var(--gold-primary);
  color: var(--gold-light);
}

/* 追问区域 */
.alert-warning {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  background: rgba(255, 152, 0, 0.1);
  border: 1px solid rgba(255, 152, 0, 0.3);
  border-radius: 8px;
  color: var(--warning);
  margin-bottom: 1rem;
}

.conversation-history {
  max-height: 400px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 1rem;
  padding-right: 0.5rem;
}

.message {
  padding: 1rem;
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.message-user {
  background: rgba(139, 92, 246, 0.1);
  border-color: rgba(139, 92, 246, 0.2);
  margin-left: 2rem;
}

.message-assistant {
  background: rgba(45, 27, 78, 0.5);
  border-color: rgba(212, 175, 55, 0.2);
  margin-right: 2rem;
}

.message-header {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
}

.message-author {
  font-size: 0.75rem;
  font-weight: 700;
  color: var(--gold-primary);
}

.message-time {
  font-size: 0.625rem;
  color: var(--text-tertiary);
}

.message-content {
  font-size: 0.875rem;
  line-height: 1.6;
  color: var(--text-secondary);
  white-space: pre-wrap;
}

.loading-indicator {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--accent-rose);
  margin-bottom: 1rem;
}

.input-area {
  display: flex;
  gap: 0.75rem;
  align-items: flex-end;
}

.input-textarea {
  flex: 1;
  padding: 0.875rem;
  background: rgba(26, 10, 46, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 8px;
  color: var(--text-primary);
  font-size: 0.875rem;
  resize: none;
  transition: all 0.3s ease;
}

.input-textarea:focus {
  outline: none;
  border-color: var(--gold-primary);
  box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.1);
}

.input-textarea:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-send {
  background: var(--accent-rose);
  color: white;
  padding: 0.875rem 1.5rem;
}

.btn-send:hover:not(:disabled) {
  background: #b968ff;
}

.btn-send:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* 空状态 */
.empty-state {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 60vh;
}

.empty-state-content {
  text-align: center;
  max-width: 400px;
}

/* 模态框 */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.8);
  backdrop-filter: blur(8px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  padding: 1rem;
}

.modal-content {
  background: linear-gradient(135deg, rgba(45, 27, 78, 0.95) 0%, rgba(26, 10, 46, 0.98) 100%);
  border: 1px solid rgba(212, 175, 55, 0.4);
  border-radius: 20px;
  padding: 2rem;
  max-width: 800px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  position: relative;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}

.modal-close {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: transparent;
  border: none;
  color: var(--text-secondary);
  cursor: pointer;
  transition: color 0.3s ease;
  padding: 0.5rem;
  border-radius: 8px;
}

.modal-close:hover {
  color: var(--gold-light);
  background: rgba(255, 255, 255, 0.05);
}

.modal-loading,
.modal-error {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 3rem 1rem;
  color: var(--gold-light);
}

.modal-error {
  color: var(--warning);
}

.modal-body {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.modal-header {
  text-align: center;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.modal-title {
  font-size: 2rem;
  font-weight: 700;
  color: var(--gold-light);
  font-family: var(--font-title);
  margin-bottom: 0.5rem;
}

.modal-subtitle {
  display: block;
  font-size: 1.125rem;
  font-weight: 400;
  color: var(--text-secondary);
  margin-top: 0.5rem;
}

.modal-meta {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  font-size: 0.875rem;
  color: var(--text-tertiary);
  margin-top: 0.5rem;
}

.meanings-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.meaning-card {
  padding: 1.5rem;
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.meaning-upright {
  background: rgba(74, 222, 128, 0.05);
  border-color: rgba(74, 222, 128, 0.2);
}

.meaning-reversed {
  background: rgba(248, 113, 113, 0.05);
  border-color: rgba(248, 113, 113, 0.2);
}

.meaning-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: var(--gold-primary);
  margin-bottom: 1rem;
}

.meaning-text {
  font-size: 0.938rem;
  line-height: 1.7;
  color: var(--text-secondary);
  margin-bottom: 1rem;
}

.meaning-keywords {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.keywords-label {
  font-size: 0.75rem;
  color: var(--text-tertiary);
  font-weight: 600;
}

.keywords-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.keyword-tag {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  background: rgba(212, 175, 55, 0.1);
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 16px;
  font-size: 0.75rem;
  color: var(--gold-light);
}

.symbolism-section {
  padding: 1.5rem;
  background: rgba(0, 0, 0, 0.2);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.symbolism-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--gold-primary);
  margin-bottom: 0.75rem;
}

.symbolism-text {
  font-size: 0.875rem;
  line-height: 1.7;
  color: var(--text-secondary);
}

/* 动画 */
.animate-fade-in-up {
  animation: fadeInUp 0.8s ease-out forwards;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 卡牌入场动画 */
.card-entrance {
  opacity: 0;
  animation: cardEntranceAnimation 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
  animation-delay: var(--entrance-delay, 0s);
}

@keyframes cardEntranceAnimation {
  0% {
    opacity: 0;
    transform: translateY(60px) scale(0.8) rotateX(30deg);
    filter: blur(4px);
  }
  60% {
    opacity: 1;
    transform: translateY(-10px) scale(1.05) rotateX(0deg);
    filter: blur(0);
  }
  80% {
    transform: translateY(5px) scale(0.98);
  }
  100% {
    opacity: 1;
    transform: translateY(0) scale(1) rotateX(0deg);
    filter: blur(0);
  }
}

.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.3s ease;
}

.modal-enter-active .modal-content,
.modal-leave-active .modal-content {
  transition: transform 0.3s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-from .modal-content,
.modal-leave-to .modal-content {
  transform: scale(0.95);
}

/* 响应式 */
@media (max-width: 1024px) {
  .three-card-layout {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 768px) {
  .card-container {
    padding: 1rem;
  }

  .section-title {
    font-size: 1.25rem;
  }

  .three-card-layout {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .action-buttons {
    flex-direction: column;
  }

  .btn-primary,
  .btn-secondary,
  .btn-ghost {
    width: 100%;
  }

  .message-user {
    margin-left: 1rem;
  }

  .message-assistant {
    margin-right: 1rem;
  }

  .modal-content {
    padding: 1.5rem;
  }

  .meanings-grid {
    grid-template-columns: 1fr;
  }
}

/* 分享弹窗样式 */
.share-modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.8);
  backdrop-filter: blur(8px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  padding: 1rem;
}

.share-modal-content {
  position: relative;
  background: linear-gradient(135deg, rgba(45, 27, 78, 0.95) 0%, rgba(26, 10, 46, 0.98) 100%);
  border: 1px solid rgba(212, 175, 55, 0.4);
  border-radius: 20px;
  padding: 2rem;
  max-width: 600px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}

.share-modal-close {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: transparent;
  border: none;
  color: var(--text-secondary);
  cursor: pointer;
  transition: color 0.3s ease;
  padding: 0.5rem;
  border-radius: 8px;
  z-index: 10;
}

.share-modal-close:hover {
  color: var(--gold-light);
  background: rgba(255, 255, 255, 0.05);
}

/* Toast 提示样式 */
.toast {
  position: fixed;
  bottom: 2rem;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.875rem 1.5rem;
  border-radius: 8px;
  font-size: 0.875rem;
  font-weight: 500;
  z-index: 10000;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.toast-success {
  background: rgba(74, 222, 128, 0.9);
  color: #1a0a2e;
  border: 1px solid rgba(74, 222, 128, 0.5);
}

.toast-error {
  background: rgba(248, 113, 113, 0.9);
  color: #fff;
  border: 1px solid rgba(248, 113, 113, 0.5);
}

.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(-50%) translateY(20px);
}
</style>
