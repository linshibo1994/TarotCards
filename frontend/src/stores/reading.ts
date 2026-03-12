import { defineStore } from 'pinia'
import type { Reading, Spread, DrawnCard } from '@/types'

/**
 * 占卜状态管理
 */
export const useReadingStore = defineStore('reading', {
  state: () => ({
    // 当前选择的牌阵
    currentSpread: null as Spread | null,
    // 用户提问
    question: '',
    // 已抽取的牌
    drawnCards: [] as DrawnCard[],
    // 完整的占卜结果
    currentReading: null as Reading | null,
    // 加载状态
    isLoading: false,
    // 占卜流程阶段
    phase: 'idle' as 'idle' | 'shuffling' | 'drawing' | 'flipping' | 'interpreting' | 'complete'
  }),

  getters: {
    /**
     * 是否已选择牌阵
     */
    hasSpread: (state) => state.currentSpread !== null,

    /**
     * 当前需要抽取的牌数
     */
    requiredCardCount: (state) => state.currentSpread?.card_count || 0,

    /**
     * 是否已完成抽牌
     */
    isDrawingComplete: (state) => {
      return state.drawnCards.length === state.currentSpread?.card_count
    },

    /**
     * 当前阶段是否可以继续
     */
    canProceed: (state) => {
      switch (state.phase) {
        case 'idle':
          return state.currentSpread !== null
        case 'shuffling':
          return true
        case 'drawing':
          return state.drawnCards.length === state.currentSpread?.card_count
        case 'flipping':
          return true
        case 'interpreting':
          return false // 等待AI生成
        case 'complete':
          return true
        default:
          return false
      }
    }
  },

  actions: {
    /**
     * 设置当前牌阵
     */
    setSpread(spread: Spread) {
      this.currentSpread = spread
      this.phase = 'idle'
    },

    /**
     * 设置用户问题
     */
    setQuestion(question: string) {
      this.question = question
    },

    /**
     * 设置当前阶段
     */
    setPhase(phase: typeof this.phase) {
      this.phase = phase
    },

    /**
     * 添加抽取的牌
     */
    addDrawnCard(card: DrawnCard) {
      this.drawnCards.push(card)
    },

    /**
     * 设置完整的占卜结果
     */
    setReading(reading: Reading) {
      this.currentReading = reading
      this.drawnCards = reading.cards
      this.phase = 'complete'
      this.isLoading = false
    },

    /**
     * 设置加载状态
     */
    setLoading(loading: boolean) {
      this.isLoading = loading
    },

    /**
     * 重置所有状态
     */
    reset() {
      this.currentSpread = null
      this.question = ''
      this.drawnCards = []
      this.currentReading = null
      this.isLoading = false
      this.phase = 'idle'
    },

    /**
     * 开始新的占卜（保留牌阵选择）
     */
    startNew() {
      const spread = this.currentSpread
      this.reset()
      if (spread) {
        this.setSpread(spread)
      }
    }
  }
})
