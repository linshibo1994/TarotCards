<template>
  <div class="min-h-screen relative flex flex-col bg-transparent overflow-hidden">
    <!-- StarBackground moved to App.vue -->
    <Header />

    <main class="flex-grow container mx-auto px-4 py-20 z-10 flex flex-col items-center justify-center relative">

      <!-- 阶段指示器 - 始终显示 -->
      <PhaseIndicator
        :current-phase="phaseIndicatorPhase"
        :completed-phases="completedPhases"
        class="mb-8"
      />

      <!-- Phase 1: Intro / Instructions -->
      <div v-if="phase === 'intro'" class="text-center max-w-2xl animate-fade-in">
        <h2 class="text-3xl font-title text-gold-light mb-6">准备开始</h2>
        <p class="text-text-secondary text-lg mb-8">
          请找一个安静的地方，放松身心。<br>
          在心中默念你的问题："<span class="text-gold-primary">{{ question || '我的指引是什么？' }}</span>"
        </p>
        <button 
          @click="startShuffle"
          class="px-8 py-3 bg-gold-primary text-mystical-dark font-bold rounded hover:bg-gold-light transition-colors shadow-glow-gold"
        >
          我准备好了
        </button>
      </div>

      <!-- Phase 2: Shuffling -->
      <div v-else-if="phase === 'shuffle'" class="w-full flex justify-center">
        <ShuffleAnimation @complete="onShuffleComplete" />
      </div>

      <!-- Phase 3: Draw Cards -->
      <div v-else-if="phase === 'draw'" class="w-full flex flex-col items-center">
        <h3 class="text-xl text-gold-light mb-8 animate-pulse">
          请抽取 {{ spread?.cardCount }} 张牌 ({{ selectedCards.length }}/{{ spread?.cardCount }})
        </h3>
        <p v-if="isPreparing" class="text-text-secondary mb-4">正在准备牌阵，请稍候...</p>

        <!-- 抽牌动画 (常驻DOM以避免挂载卡顿) -->
        <DrawAnimation
          ref="drawAnimationRef"
          :cards="animatingCards"
          :targets="[{
            x: windowWidth / 2 - 64,
            y: windowHeight - 200
          }]"
          :start-positions="animationStartPos"
          @complete="onDrawAnimationComplete"
        />

        <!-- 牌组扇形展开 - 始终显示，允许连续选牌 -->
        <CardDeck
          ref="cardDeckRef"
          :card-count="78"
          :max-selectable="spread?.cardCount || 3"
          :is-spread="true"
          :selected-cards="deckSelectedIndices"
          @select="drawCard"
        />

        <!-- 已选择的牌预览 -->
        <div class="mt-12 flex gap-4 h-32">
          <div
            v-for="(_, idx) in selectedCards"
            :key="idx"
            class="w-20 h-32 rounded border border-gold-dark bg-mystical-purple opacity-80"
          ></div>
           <div
            v-for="n in ((spread?.cardCount || 0) - selectedCards.length)"
            :key="`placeholder-${n}`"
            class="w-20 h-32 rounded border border-white/10 bg-white/5 border-dashed"
          ></div>
        </div>
      </div>

      <!-- Phase 4: Reveal & Interpret -->
      <div v-else-if="phase === 'reveal'" class="w-full h-full flex flex-col items-center">
        <h3 class="text-xl text-gold-light mb-4">翻开你的命运</h3>

        <SpreadLayout
          :spread-type="getSpreadType()"
          :cards="formattedCards"
          :revealed-positions="revealedIndices"
          :positions-data="spread?.positions?.map(pos => ({ meaning: pos.name, description: pos.description }))"
          @reveal="revealCard"
        />

        <div class="mt-8 flex gap-4">
           <button 
            v-if="allRevealed"
            @click="getInterpretation"
            class="px-8 py-3 bg-gold-primary text-mystical-dark font-bold rounded hover:bg-gold-light transition-colors shadow-glow-gold animate-bounce"
          >
            获取 AI 解读
          </button>
        </div>
      </div>

       <!-- Phase 5: Loading AI -->
       <div v-else-if="phase === 'interpreting'" class="text-center">
          <div class="w-16 h-16 border-4 border-gold-primary border-t-transparent rounded-full animate-spin mx-auto mb-6"></div>
          <h3 class="text-xl text-gold-light animate-pulse">AI 正在连接宇宙意识...</h3>
          <p class="text-text-secondary mt-2">正在分析牌阵能量与象征意义</p>
       </div>

    </main>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted, onUnmounted, nextTick } from 'vue';
import { useRouter } from 'vue-router';
import { useTarotStore } from '../stores/tarot';
import { storeToRefs } from 'pinia';
import { tarotApi } from '../api/tarot';
import Header from '../components/layout/Header.vue';
import ShuffleAnimation from '../components/tarot/ShuffleAnimation.vue';
import CardDeck from '../components/tarot/CardDeck.vue';
import SpreadLayout from '../components/tarot/SpreadLayout.vue';
import PhaseIndicator from '../components/tarot/PhaseIndicator.vue';
import DrawAnimation from '../components/tarot/DrawAnimation.vue';
import type { BackendReading, BackendDrawnCard } from '../api/tarot';

const router = useRouter();
const store = useTarotStore();
const { currentPhase: phase, selectedSpread: spread, question, selectedCards } = storeToRefs(store);

// 本地状态
const revealedIndices = ref<number[]>([]);
const backendReading = ref<BackendReading | null>(null);
const backendCards = ref<BackendDrawnCard[]>([]);
const isPreparing = ref(false);
const interpretationContent = ref('');
const isDrawing = ref(false); // 是否正在播放抽牌动画
const shuffleCheckInterval = ref<ReturnType<typeof setInterval> | null>(null);
const drawQueue = ref<number[]>([]); // 待抽牌队列（存储点击的卡牌索引）
const deckClickedIndices = ref<number[]>([]); // 已点击的牌组索引
const cardDeckRef = ref(); // CardDeck 组件引用
const animationStartPos = ref<{ x: number, y: number }[]>([]); // 动画起始位置数组
const drawAnimationRef = ref();
const animatingCards = ref<any[]>([]);

// 牌阵类型映射
const spreadTypeMap: Record<string, 'single' | 'three_card' | 'celtic_cross'> = {
  'single': 'single',
  'three': 'three_card',
  'three_card': 'three_card',
  'holy_trinity': 'three_card',
  'celtic': 'celtic_cross',
  'celtic_cross': 'celtic_cross'
};

// 获取牌阵类型
const getSpreadType = (): 'single' | 'three_card' | 'celtic_cross' => {
  if (!spread.value) return 'single';
  const key = spread.value.apiName || spread.value.id || 'single';
  return spreadTypeMap[key] || 'single';
};

// 将 selectedCards 转换为 SpreadLayout 期望的格式
const formattedCards = computed(() => {
  return selectedCards.value.map(card => ({
    card: {
      id: card.id,
      name: card.name,
      nameEn: card.nameEn,
      image: card.image
    },
    is_reversed: card.isReversed || false
  }));
});

// 是否全部翻开
const allRevealed = computed(() => {
  return spread.value && revealedIndices.value.length === spread.value.cardCount;
});

// CardDeck 组件需要的已选择索引数组
const deckSelectedIndices = computed(() => {
  return deckClickedIndices.value;
});

// 阶段指示器的阶段映射
const phaseIndicatorPhase = computed((): 'shuffle' | 'draw' | 'reveal' => {
  if (phase.value === 'intro' || phase.value === 'shuffle') return 'shuffle';
  if (phase.value === 'draw') return 'draw';
  return 'reveal'; // reveal 和 interpreting 阶段都显示为 reveal
});

// 已完成的阶段列表
const completedPhases = computed((): ('shuffle' | 'draw' | 'reveal')[] => {
  const completed: ('shuffle' | 'draw' | 'reveal')[] = [];
  if (phase.value === 'draw' || phase.value === 'reveal' || phase.value === 'interpreting') {
    completed.push('shuffle');
  }
  if (phase.value === 'reveal' || phase.value === 'interpreting') {
    completed.push('draw');
  }
  return completed;
});

// 生命周期检查
onMounted(() => {
  if (!spread.value) {
    router.push('/select');
  }
});

// 组件卸载时清理
onUnmounted(() => {
  clearShuffleInterval();
});

/**
 * 开始洗牌（同时调用后端API创建占卜记录）
 */
async function startShuffle() {
  if (!spread.value) return;
  store.startReading();
  isPreparing.value = true;

  const spreadId = spread.value.apiId || guessSpreadId(spread.value.apiName || spread.value.id);

  try {
    const res = await tarotApi.getInterpretation({
      spreadId,
      question: question.value
    });

    // 检查返回的 cards 是否为空（API fallback 会返回空数组）
    if (res.reading.cards && res.reading.cards.length > 0) {
      backendReading.value = res.reading;
      interpretationContent.value = res.content;
      backendCards.value = [...res.reading.cards].sort((a, b) => a.position - b.position);
      store.setReadingId(res.id);
    } else {
      // API 返回了空 cards，使用本地 fallback
      throw new Error('API 返回空卡牌数据');
    }
  } catch (error) {
    console.error('创建占卜失败，使用本地备用数据', error);
    // 降级处理：使用占位数据
    const fallbackCount = spread.value.cardCount || 3;
    backendCards.value = Array.from({ length: fallbackCount }, (_, idx) => ({
      position: idx + 1,
      position_meaning: spread.value?.positions[idx]?.name || `位置${idx + 1}`,
      card: {
        id: idx,
        code: `mock_${idx}`,
        name_cn: '神秘之牌',
        name_en: 'Mystic Card',
        arcana_type: 'major',
        number: idx,
        image_url: ''
      },
      is_reversed: false
    }));
    backendReading.value = {
      id: `mock-${Date.now()}`,
      spread: { id: spread.value.apiId || 0, name: spread.value.apiName || spread.value.id, display_name: spread.value.name, card_count: fallbackCount, positions: [] },
      question: question.value,
      cards: backendCards.value,
      interpretation: undefined,
      created_at: new Date().toISOString()
    };
    interpretationContent.value = '解读服务暂不可用，已生成占位结果。';
  } finally {
    isPreparing.value = false;
  }
}

/**
 * 清理洗牌轮询
 */
function clearShuffleInterval() {
  if (shuffleCheckInterval.value) {
    clearInterval(shuffleCheckInterval.value);
    shuffleCheckInterval.value = null;
  }
}

/**
 * 洗牌完成回调
 */
function onShuffleComplete() {
  if (isPreparing.value) {
    const timeoutMs = 30000; // 30秒超时
    const startTime = Date.now();

    shuffleCheckInterval.value = setInterval(() => {
      if (!isPreparing.value) {
        clearShuffleInterval();
        store.setPhase('draw');
      } else if (Date.now() - startTime > timeoutMs) {
        clearShuffleInterval();
        console.error('准备牌阵超时');
        // 超时后尝试继续
        store.setPhase('draw');
      }
    }, 100);
  } else {
    store.setPhase('draw');
  }
}

/**
 * 抽牌 - 用户点击CardDeck时触发
 */
function drawCard(deckIndex: number) {
  if (!spread.value || !backendCards.value.length) return;

  // 检查是否已达到最大选牌数
  const maxCards = spread.value.cardCount || 3;
  if (deckClickedIndices.value.length >= maxCards) return;

  // 检查这张牌是否已被选中
  if (deckClickedIndices.value.includes(deckIndex)) return;

  // 记录已点击的牌索引
  deckClickedIndices.value.push(deckIndex);

  // 将抽牌请求加入队列
  drawQueue.value.push(deckIndex);

  // 如果当前没有在播放动画，则开始处理队列
  if (!isDrawing.value) {
    processDrawQueue();
  }
}

const windowWidth = ref(window.innerWidth);
const windowHeight = ref(window.innerHeight);

onMounted(() => {
  window.addEventListener('resize', () => {
    windowWidth.value = window.innerWidth;
    windowHeight.value = window.innerHeight;
  });
  if (!spread.value) {
    router.push('/select');
  }
});

/**
 * 处理抽牌队列 - 依次播放抽牌动画
 */
function processDrawQueue() {
  if (drawQueue.value.length === 0 || !spread.value) {
    // 检查是否抽满，自动进入翻牌阶段
    if (selectedCards.value.length >= (spread.value?.cardCount || backendCards.value.length)) {
      setTimeout(() => {
        store.setPhase('reveal');
      }, 500);
    }
    return;
  }

  // 获取下一个要处理的牌（从队列中移除）
  const deckIndex = drawQueue.value.shift();
  if (deckIndex === undefined) return;
  
  const nextIndex = selectedCards.value.length;

  // 获取起始位置
  if (cardDeckRef.value) {
    const rect = cardDeckRef.value.getCardRect(deckIndex);
    if (rect) {
      // 这里的 x, y 是相对于视口的左上角
      // DrawAnimation 也是 fixed inset-0，所以坐标系一致
      // 但 DrawAnimation 中的 flying-card 是 absolute 且 centered? 
      // 不，我们改过了 DrawAnimation 的样式，它是 translate3d(0,0,0) 并由 GSAP 控制 x/y
      // GSAP 的 x/y 通常是 translate 值。
      // 如果 flying-card 初始样式是 top: 0, left: 0，那么 x/y 就是绝对坐标。
      // 我们需要确认 DrawAnimation 的 CSS。
      // 如果 DrawAnimation 中 flying-card 是 top: 50%, left: 50%，那么 x/y 是相对于中心的偏移。
      
      // 让我们修正 DrawAnimation 的 CSS 逻辑，让它更简单：top: 0, left: 0。
      // 这样 x/y 就是屏幕绝对坐标。
      
      animationStartPos.value = [{
        x: rect.left,
        y: rect.top
      }];
    }
  }

  // 如果没有后端卡牌数据，跳过动画直接继续
  if (nextIndex >= backendCards.value.length) {
    isDrawing.value = false;
    // 继续处理队列中的其他项
    if (drawQueue.value.length > 0) {
      processDrawQueue();
    }
    return;
  }

  const backendCard = backendCards.value[nextIndex];
  const cardInfo = backendCard.card;

  // 智能处理图片路径
  const getCardImage = () => {
    if (cardInfo.image_url) return cardInfo.image_url;
    if (cardInfo.code) {
      return `/images/cards/${cardInfo.code}.jpg`;
    }
    return '/images/cards/major_00.jpg';
  };

  const cardImage = getCardImage();

  // 设置动画数据
  animatingCards.value = [{
    id: selectedCards.value.length,
    code: `card_${selectedCards.value.length}`,
    name_cn: '',
    image_url: cardImage
  }];

  isDrawing.value = true;

  // 触发动画组件开始 - 使用 setTimeout 确保 Vue 完成渲染
  setTimeout(() => {
    if (drawAnimationRef.value) {
      drawAnimationRef.value.start();
    } else {
      // 如果动画组件不可用，直接完成
      onDrawAnimationComplete();
    }
  }, 50);

  // 将卡牌添加到已选列表
  store.selectCard({
    id: cardInfo.id,
    name: cardInfo.name_cn,
    nameEn: cardInfo.name_en,
    image: cardImage,
    isReversed: backendCard.is_reversed,
    positionMeaning: backendCard.position_meaning
  });

  // 安全超时：如果动画3秒内没有完成，强制继续
  setTimeout(() => {
    if (isDrawing.value) {
      console.warn('抽牌动画超时，强制继续');
      onDrawAnimationComplete();
    }
  }, 3000);
}

/**
 * 抽牌动画完成回调
 */
function onDrawAnimationComplete() {
  isDrawing.value = false;

  // 继续处理队列中的下一张牌
  processDrawQueue();
}

/**
 * 翻牌
 */
function revealCard(index: number) {
  if (!revealedIndices.value.includes(index)) {
    revealedIndices.value.push(index);
  }
}

/**
 * 获取AI解读并跳转到结果页
 */
async function getInterpretation() {
  if (!spread.value || !backendReading.value) return;
  store.setPhase('interpreting');

  try {
    const result = {
      id: backendReading.value.id,
      date: new Date(backendReading.value.created_at),
      spreadId: spread.value.id,
      question: backendReading.value.question || question.value,
      cards: selectedCards.value,
      aiInterpretation: interpretationContent.value,
      interpretationDetail: backendReading.value.interpretation
    };
    store.setResult(result);
    router.push('/result');
  } catch (error) {
    console.error('跳转到结果页失败:', error);
    store.setPhase('reveal');
  }
}

/**
 * 根据牌阵名称猜测ID
 */
function guessSpreadId(name: string): number {
  if (name === 'single') return 1;
  if (name === 'three_card' || name === 'three') return 2;
  return 3;
}
</script>

<style scoped>
/* 淡入动画 */
.animate-fade-in {
  animation: fadeIn 1s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 背景色变量（fallback） */
:root {
  --mystical-dark: #1a0a2e;
  --mystical-purple: #2d1b4e;
  --gold-primary: #d4af37;
  --gold-light: #f4e4bc;
  --gold-dark: #b8860b;
  --text-secondary: #b8b8c0;
}

/* 通用按钮样式 */
.bg-gold-primary {
  background: linear-gradient(135deg, var(--gold-primary) 0%, var(--gold-light) 50%, var(--gold-primary) 100%);
}

.text-mystical-dark {
  color: var(--mystical-dark);
}

.text-gold-primary {
  color: var(--gold-primary);
}

.text-gold-light {
  color: var(--gold-light);
}

.text-text-secondary {
  color: var(--text-secondary);
}

.bg-mystical-dark {
  background-color: var(--mystical-dark);
}

.bg-mystical-purple {
  background-color: var(--mystical-purple);
}

.border-gold-dark {
  border-color: var(--gold-dark);
}

.shadow-glow-gold {
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.shadow-glow-gold:hover {
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.5), 0 0 40px rgba(212, 175, 55, 0.3);
}

/* 标题字体 */
.font-title {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
}
</style>

