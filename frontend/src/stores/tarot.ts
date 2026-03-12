import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import type { TarotCard, Spread, ReadingResult, ReadingPhase } from '../types/tarot';

// 对话消息类型
export interface ConversationMessage {
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

export const useTarotStore = defineStore('tarot', () => {
  // State
  const currentPhase = ref<ReadingPhase>('intro');
  const selectedSpread = ref<Spread | null>(null);
  const question = ref<string>('');
  const selectedCards = ref<TarotCard[]>([]);
  const readingResult = ref<ReadingResult | null>(null);
  const isLoading = ref(false);

  // 追问相关状态
  const conversationHistory = ref<ConversationMessage[]>([]);
  const isFollowUpLoading = ref(false);
  const readingId = ref<string | null>(null);

  // Getters
  const isReadingComplete = computed(() => currentPhase.value === 'completed');

  // Actions
  function setSpread(spread: Spread) {
    selectedSpread.value = spread;
  }

  function setQuestion(q: string) {
    question.value = q;
  }

  function startReading() {
    currentPhase.value = 'shuffle';
    selectedCards.value = [];
    readingResult.value = null;
    readingId.value = null;
    conversationHistory.value = [];
  }

  function setPhase(phase: ReadingPhase) {
    currentPhase.value = phase;
  }

  function selectCard(card: TarotCard) {
    if (!selectedSpread.value) return;
    if (selectedCards.value.length < selectedSpread.value.cardCount) {
      selectedCards.value.push(card);
    }
  }

  function setSelectedCards(cards: TarotCard[]) {
    selectedCards.value = cards;
  }

  function setResult(result: ReadingResult) {
    readingResult.value = result;
    currentPhase.value = 'completed';
  }

  function resetReading() {
    currentPhase.value = 'intro';
    selectedCards.value = [];
    question.value = '';
    readingResult.value = null;
    conversationHistory.value = [];
    readingId.value = null;
    // Keep selectedSpread or reset it? Depending on UX, keeping it might be better.
  }

  // 追问相关 actions
  function setReadingId(id: string) {
    readingId.value = id;
  }

  function addConversationMessage(message: ConversationMessage) {
    conversationHistory.value.push(message);
  }

  function setConversationHistory(history: ConversationMessage[]) {
    conversationHistory.value = history;
  }

  function clearConversation() {
    conversationHistory.value = [];
  }

  function setFollowUpLoading(loading: boolean) {
    isFollowUpLoading.value = loading;
  }

  return {
    currentPhase,
    selectedSpread,
    question,
    selectedCards,
    readingResult,
    isLoading,
    isReadingComplete,
    conversationHistory,
    isFollowUpLoading,
    readingId,
    setSpread,
    setQuestion,
    startReading,
    setPhase,
    selectCard,
    setResult,
    setSelectedCards,
    resetReading,
    setReadingId,
    addConversationMessage,
    setConversationHistory,
    clearConversation,
    setFollowUpLoading
  };
});
