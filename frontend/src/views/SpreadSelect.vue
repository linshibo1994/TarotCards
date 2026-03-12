<template>
  <div class="min-h-screen relative flex flex-col overflow-hidden bg-transparent">
    <!-- StarBackground moved to App.vue -->
    <Header />

    <main class="flex-grow container mx-auto px-4 py-24 z-10 flex flex-col items-center">
      <!-- 页面标题 -->
      <h2 class="text-3xl md:text-4xl font-title text-gold-light mb-4 text-center animate-fade-in">
        选择你的牌阵
      </h2>
      <p class="text-text-secondary text-center mb-12 animate-fade-in delay-100">
        不同的牌阵适合不同的问题,选择最适合你的方式
      </p>

      <!-- 问题输入框 -->
      <div class="w-full max-w-2xl mb-12 animate-fade-in delay-200">
        <label for="question" class="block text-text-secondary mb-2 text-sm font-body">
          你想询问什么问题?(可选)
        </label>
        <input
          id="question"
          v-model="question"
          type="text"
          placeholder="请输入你想问的问题(可选)"
          class="w-full bg-mystical-purple/50 border border-gold-primary/30 rounded-lg px-4 py-3 text-text-primary placeholder-text-tertiary focus:outline-none focus:border-gold-primary focus:shadow-input-glow transition-all duration-300 font-body"
        />
      </div>

      <!-- 牌阵选择卡片 -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 w-full max-w-6xl mb-12 animate-fade-in delay-300">
        <!-- 骨架屏加载状态 -->
        <template v-if="isLoading">
          <div
            v-for="n in 3"
            :key="`skeleton-${n}`"
            class="skeleton-card"
          >
            <!-- 图标骨架 -->
            <div class="flex justify-center mb-4">
              <div class="skeleton-circle"></div>
            </div>
            <!-- 难度标签骨架 -->
            <div class="absolute top-4 right-4">
              <div class="skeleton-badge"></div>
            </div>
            <!-- 牌数骨架 -->
            <div class="flex justify-center mb-3">
              <div class="skeleton-text-sm"></div>
            </div>
            <!-- 标题骨架 -->
            <div class="flex justify-center mb-3">
              <div class="skeleton-title"></div>
            </div>
            <!-- 描述骨架 -->
            <div class="flex flex-col items-center gap-2 mb-4">
              <div class="skeleton-text-lg"></div>
              <div class="skeleton-text-md"></div>
            </div>
            <!-- 标签骨架 -->
            <div class="flex gap-2 justify-center mb-4">
              <div class="skeleton-tag"></div>
              <div class="skeleton-tag"></div>
              <div class="skeleton-tag"></div>
            </div>
            <!-- 预览区骨架 -->
            <div class="skeleton-preview"></div>
          </div>
        </template>

        <!-- 实际牌阵卡片 -->
        <template v-else>
        <div
          v-for="spread in spreadsWithMetadata"
          :key="spread.id"
          @click="selectSpread(spread)"
          :class="[
            'group relative rounded-2xl p-6 cursor-pointer transition-all duration-300',
            'border backdrop-blur-md',
            selectedSpreadId === spread.id
              ? 'bg-mystical-purple/80 border-gold-primary border-2 shadow-card-selected'
              : 'bg-mystical-purple/80 border-gold-primary/20 border hover:border-gold-primary/40 hover:shadow-card-hover'
          ]"
        >
          <!-- 牌阵图标 -->
          <div class="flex justify-center mb-4">
            <div class="w-20 h-20 rounded-full bg-mystical-dark/50 flex items-center justify-center border border-gold-primary/30 group-hover:border-gold-primary transition-colors duration-300">
              <component :is="spread.icon" class="w-10 h-10 text-gold-primary" />
            </div>
          </div>

          <!-- 难度标签 -->
          <div class="absolute top-4 right-4">
            <span
              :class="[
                'px-3 py-1 rounded-full text-xs font-body font-medium',
                spread.difficultyColor
              ]"
            >
              {{ spread.difficultyLabel }}
            </span>
          </div>

          <!-- 牌数量标识 -->
          <div class="text-center mb-3">
            <span class="text-gold-light font-title text-sm">{{ spread.cardCount }} 张牌</span>
          </div>

          <!-- 牌阵名称 -->
          <h3 class="text-2xl font-title font-bold text-gold-light mb-3 text-center group-hover:text-gold-primary transition-colors duration-300">
            {{ spread.displayName }}
          </h3>

          <!-- 牌阵描述 -->
          <p class="text-text-secondary text-sm text-center mb-4 font-body leading-relaxed">
            {{ spread.description }}
          </p>

          <!-- 适用场景标签 -->
          <div class="flex flex-wrap gap-2 justify-center mb-4">
            <span
              v-for="tag in spread.tags"
              :key="tag"
              class="px-2 py-1 rounded bg-mystical-dark/50 text-gold-light/70 text-xs font-body border border-gold-primary/20"
            >
              {{ tag }}
            </span>
          </div>

          <!-- 牌阵预览 -->
          <div class="w-full h-32 bg-mystical-dark/50 rounded-lg relative overflow-hidden flex items-center justify-center border border-gold-primary/20">
            <!-- 单张牌预览 -->
            <div v-if="spread.id === 'single'" class="card-preview"></div>

            <!-- 三张牌预览 -->
            <div v-if="spread.id === 'three_card' || spread.id === 'three'" class="flex gap-2">
              <div class="card-preview"></div>
              <div class="card-preview"></div>
              <div class="card-preview"></div>
            </div>

            <!-- 凯尔特十字预览 -->
            <div v-if="spread.id === 'celtic_cross' || spread.id === 'celtic'" class="celtic-preview">
              <!-- 十字部分 -->
              <div class="celtic-cross-part">
                <div class="card-preview-small"></div>
                <div class="celtic-center">
                  <div class="card-preview-small"></div>
                  <div class="card-preview-small rotated"></div>
                </div>
                <div class="card-preview-small"></div>
              </div>
              <!-- 上下牌 -->
              <div class="card-preview-small top-card"></div>
              <div class="card-preview-small bottom-card"></div>
              <!-- 权杖列 -->
              <div class="celtic-staff">
                <div class="card-preview-mini"></div>
                <div class="card-preview-mini"></div>
                <div class="card-preview-mini"></div>
                <div class="card-preview-mini"></div>
              </div>
            </div>
          </div>

          <!-- 选中指示器 -->
          <div
            v-if="selectedSpreadId === spread.id"
            class="absolute -bottom-2 left-1/2 transform -translate-x-1/2 w-16 h-1 bg-gold-primary rounded-full shadow-glow-gold"
          ></div>
        </div>
        </template>
      </div>

      <!-- 开始占卜按钮 -->
      <div class="animate-fade-in delay-400">
        <button
          @click="startReading"
          :disabled="!selectedSpreadId"
          :class="[
            'px-8 py-4 rounded-lg font-title font-semibold text-lg uppercase tracking-wider transition-all duration-300',
            'flex items-center gap-3',
            selectedSpreadId
              ? 'bg-gradient-gold text-mystical-dark hover:shadow-glow-gold hover:-translate-y-1 cursor-pointer'
              : 'bg-mystical-purple/50 text-text-tertiary cursor-not-allowed border border-gold-primary/20'
          ]"
        >
          <span>开始占卜</span>
          <ArrowRightIcon :size="20" />
        </button>
      </div>
    </main>

    <Footer />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, h } from 'vue';
import { useRouter } from 'vue-router';
import { ArrowRightIcon } from 'lucide-vue-next';
import { useTarotStore } from '../stores/tarot';
import type { Spread } from '../types/tarot';
import type { Spread as ApiSpread } from '../types';
import { getAllSpreads } from '../api/spreads';
import Header from '../components/layout/Header.vue';
import Footer from '../components/layout/Footer.vue';

const router = useRouter();
const tarotStore = useTarotStore();

const question = ref('');
const spreads = ref<Spread[]>([]);
const selectedSpreadId = ref<string | null>(null);
const isLoading = ref(true);

// 定义默认布局坐标
const defaultLayouts: Record<string, { x: number; y: number }[]> = {
  single: [{ x: 50, y: 50 }],
  three_card: [
    { x: 20, y: 50 },
    { x: 50, y: 50 },
    { x: 80, y: 50 }
  ],
  celtic_cross: [
    { x: 32, y: 50 },
    { x: 32, y: 50 },
    { x: 32, y: 78 },
    { x: 14, y: 50 },
    { x: 32, y: 22 },
    { x: 52, y: 50 },
    { x: 74, y: 86 },
    { x: 74, y: 65 },
    { x: 74, y: 44 },
    { x: 74, y: 23 }
  ]
};

// SVG 图标组件
const SingleCardIcon = () => h('svg', {
  fill: 'none',
  stroke: 'currentColor',
  viewBox: '0 0 24 24',
  xmlns: 'http://www.w3.org/2000/svg'
}, [
  h('rect', { x: 7, y: 3, width: 10, height: 18, rx: 2, strokeWidth: 2 })
]);

const ThreeCardIcon = () => h('svg', {
  fill: 'none',
  stroke: 'currentColor',
  viewBox: '0 0 24 24',
  xmlns: 'http://www.w3.org/2000/svg'
}, [
  h('rect', { x: 3, y: 4, width: 6, height: 16, rx: 1, strokeWidth: 1.5 }),
  h('rect', { x: 9, y: 2, width: 6, height: 20, rx: 1, strokeWidth: 2 }),
  h('rect', { x: 15, y: 4, width: 6, height: 16, rx: 1, strokeWidth: 1.5 })
]);

const CelticCrossIcon = () => h('svg', {
  fill: 'none',
  stroke: 'currentColor',
  viewBox: '0 0 24 24',
  xmlns: 'http://www.w3.org/2000/svg'
}, [
  // 十字中心
  h('rect', { x: 10, y: 10, width: 4, height: 4, rx: 0.5, strokeWidth: 1.5 }),
  // 上下左右牌
  h('rect', { x: 10, y: 4, width: 4, height: 4, rx: 0.5, strokeWidth: 1 }),
  h('rect', { x: 10, y: 16, width: 4, height: 4, rx: 0.5, strokeWidth: 1 }),
  h('rect', { x: 4, y: 10, width: 4, height: 4, rx: 0.5, strokeWidth: 1 }),
  h('rect', { x: 16, y: 10, width: 4, height: 4, rx: 0.5, strokeWidth: 1 }),
  // 权杖列
  h('rect', { x: 19, y: 4, width: 2, height: 3, rx: 0.5, strokeWidth: 0.8 }),
  h('rect', { x: 19, y: 8, width: 2, height: 3, rx: 0.5, strokeWidth: 0.8 }),
  h('rect', { x: 19, y: 12, width: 2, height: 3, rx: 0.5, strokeWidth: 0.8 }),
  h('rect', { x: 19, y: 16, width: 2, height: 3, rx: 0.5, strokeWidth: 0.8 })
]);

// 牌阵元数据映射
const spreadMetadata = {
  single: {
    icon: SingleCardIcon,
    tags: ['每日指引', '是非题', '快速解答'],
    difficulty: 'easy',
    difficultyLabel: '简单',
    difficultyColor: 'bg-accent-teal/20 text-accent-teal border border-accent-teal/30'
  },
  three_card: {
    icon: ThreeCardIcon,
    tags: ['时间线', '过去现在未来', '脉络分析'],
    difficulty: 'easy',
    difficultyLabel: '简单',
    difficultyColor: 'bg-accent-teal/20 text-accent-teal border border-accent-teal/30'
  },
  three: {
    icon: ThreeCardIcon,
    tags: ['时间线', '过去现在未来', '脉络分析'],
    difficulty: 'easy',
    difficultyLabel: '简单',
    difficultyColor: 'bg-accent-teal/20 text-accent-teal border border-accent-teal/30'
  },
  celtic_cross: {
    icon: CelticCrossIcon,
    tags: ['深度分析', '全方位', '复杂问题'],
    difficulty: 'advanced',
    difficultyLabel: '高级',
    difficultyColor: 'bg-accent-rose/20 text-accent-rose border border-accent-rose/30'
  },
  celtic: {
    icon: CelticCrossIcon,
    tags: ['深度分析', '全方位', '复杂问题'],
    difficulty: 'advanced',
    difficultyLabel: '高级',
    difficultyColor: 'bg-accent-rose/20 text-accent-rose border border-accent-rose/30'
  }
};

// 计算属性:为牌阵添加元数据
const spreadsWithMetadata = computed(() => {
  return spreads.value.map(spread => {
    const metadata = spreadMetadata[spread.id as keyof typeof spreadMetadata] || spreadMetadata.single;
    return {
      ...spread,
      ...metadata
    };
  });
});

onMounted(async () => {
  isLoading.value = true;
  try {
    const res = await getAllSpreads();
    const apiSpreads = res.data || [];
    spreads.value = apiSpreads.map(mapSpreadFromApi);
  } catch (error) {
    console.error('获取牌阵失败,使用本地备用数据', error);
    spreads.value = getFallbackSpreads();
  } finally {
    isLoading.value = false;
  }
});

function mapSpreadFromApi(spread: ApiSpread): Spread {
  const coords = defaultLayouts[spread.name] || [];
  return {
    id: spread.name,
    apiId: spread.id,
    apiName: spread.name,
    displayName: spread.display_name,
    name: spread.display_name,
    description: spread.description || '',
    cardCount: spread.card_count,
    positions: (spread.positions || []).map((pos, idx) => {
      const coord = coords[idx] || coords[coords.length - 1] || { x: 50, y: 50 };
      return {
        id: pos.position || idx + 1,
        name: pos.meaning || `位置${idx + 1}`,
        description: pos.description || '',
        x: coord.x,
        y: coord.y
      };
    })
  };
}

function getFallbackSpreads(): Spread[] {
  return [
    {
      id: 'single',
      apiName: 'single',
      apiId: 1,
      name: '单张牌',
      displayName: '单张牌',
      description: '最简单直接的占卜方式,适合具体的是非问题或每日指引。',
      cardCount: 1,
      positions: [
        { id: 1, name: '核心', description: '问题的核心或答案', x: 50, y: 50 }
      ]
    },
    {
      id: 'three_card',
      apiName: 'three_card',
      apiId: 2,
      name: '三张牌',
      displayName: '三张牌',
      description: '经典的过去、现在、未来牌阵,用于理清事情的时间线和发展脉络。',
      cardCount: 3,
      positions: [
        { id: 1, name: '过去', description: '导致现状的原因', x: 20, y: 50 },
        { id: 2, name: '现在', description: '目前的情况', x: 50, y: 50 },
        { id: 3, name: '未来', description: '未来的发展趋势', x: 80, y: 50 }
      ]
    },
    {
      id: 'celtic_cross',
      apiName: 'celtic_cross',
      apiId: 3,
      name: '凯尔特十字',
      displayName: '凯尔特十字',
      description: '最古老、最著名的牌阵之一,全方位深入分析复杂问题。',
      cardCount: 10,
      positions: [
        { id: 1, name: '现状', description: '目前的核心状况', x: 32, y: 50 },
        { id: 2, name: '阻碍', description: '遇到的挑战或助力', x: 32, y: 50 },
        { id: 3, name: '基石', description: '潜意识或过去的基础', x: 32, y: 78 },
        { id: 4, name: '过去', description: '刚刚发生的事件', x: 14, y: 50 },
        { id: 5, name: '目标', description: '显意识或可能的结果', x: 32, y: 22 },
        { id: 6, name: '未来', description: '即将发生的事情', x: 52, y: 50 },
        { id: 7, name: '自我', description: '当事人的态度', x: 74, y: 86 },
        { id: 8, name: '环境', description: '周围的影响', x: 74, y: 65 },
        { id: 9, name: '希望/恐惧', description: '内心的想法', x: 74, y: 44 },
        { id: 10, name: '结果', description: '最终的结局', x: 74, y: 23 },
      ]
    }
  ];
}

function selectSpread(spread: Spread) {
  selectedSpreadId.value = spread.id;
}

function startReading() {
  if (!selectedSpreadId.value) return;

  const selectedSpread = spreads.value.find(s => s.id === selectedSpreadId.value);
  if (!selectedSpread) return;

  tarotStore.resetReading(); // 先重置状态
  tarotStore.setSpread(selectedSpread);
  tarotStore.setQuestion(question.value);
  router.push('/reading');
}
</script>

<style scoped>
/* 动画效果 */
.animate-fade-in {
  animation: fadeIn 0.8s ease-out forwards;
  opacity: 0;
}

.delay-100 { animation-delay: 100ms; }
.delay-200 { animation-delay: 200ms; }
.delay-300 { animation-delay: 300ms; }
.delay-400 { animation-delay: 400ms; }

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

/* 输入框发光效果 */
.shadow-input-glow {
  box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.2);
}

/* 卡片悬停效果 */
.shadow-card-hover {
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.3),
    0 0 20px rgba(212, 175, 55, 0.1);
}

/* 卡片选中效果 */
.shadow-card-selected {
  box-shadow: var(--shadow-card-hover);
}

/* 按钮发光效果 */
.shadow-glow-gold {
  box-shadow: var(--shadow-glow-gold);
}

/* 金色渐变背景 */
.bg-gradient-gold {
  background: var(--gradient-gold);
}

/* 卡牌预览样式 */
.card-preview {
  width: 32px;
  height: 52px;
  border: 2px solid rgba(212, 175, 55, 0.3);
  border-radius: var(--radius-sm);
  background: rgba(45, 27, 78, 0.5);
  flex-shrink: 0;
}

.card-preview-small {
  width: 14px;
  height: 20px;
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 2px;
  background: rgba(45, 27, 78, 0.5);
  flex-shrink: 0;
}

.card-preview-mini {
  width: 12px;
  height: 18px;
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 2px;
  background: rgba(45, 27, 78, 0.5);
  flex-shrink: 0;
}

/* 凯尔特十字预览样式 */
.celtic-preview {
  position: relative;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.celtic-cross-part {
  display: flex;
  align-items: center;
  gap: 2px;
  position: relative;
}

.celtic-center {
  position: relative;
  width: 14px;
  height: 20px;
}

.celtic-center > .card-preview-small:first-child {
  position: absolute;
  top: 0;
  left: 0;
}

.celtic-center > .card-preview-small.rotated {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%) rotate(90deg);
  opacity: 0.8;
}

.top-card {
  position: absolute;
  top: 8px;
  left: 50%;
  transform: translateX(-50%) translateX(-16px);
}

.bottom-card {
  position: absolute;
  bottom: 8px;
  left: 50%;
  transform: translateX(-50%) translateX(-16px);
}

.celtic-staff {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  display: flex;
  flex-direction: column;
  gap: 2px;
}

/* 响应式调整 */
@media (max-width: 768px) {
  .card-preview {
    width: 24px;
    height: 40px;
  }
}

/* 禁用状态按钮样式 */
button:disabled {
  opacity: 0.5;
}

button:not(:disabled):active {
  transform: translateY(0) !important;
}

/* 骨架屏样式 */
.skeleton-card {
  position: relative;
  border-radius: 1rem;
  padding: 1.5rem;
  background: rgba(45, 27, 78, 0.6);
  border: 1px solid rgba(212, 175, 55, 0.15);
  backdrop-filter: blur(8px);
}

.skeleton-circle {
  width: 5rem;
  height: 5rem;
  border-radius: 50%;
  background: linear-gradient(90deg, rgba(212, 175, 55, 0.1) 0%, rgba(212, 175, 55, 0.2) 50%, rgba(212, 175, 55, 0.1) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-badge {
  width: 3rem;
  height: 1.25rem;
  border-radius: 9999px;
  background: linear-gradient(90deg, rgba(107, 107, 120, 0.2) 0%, rgba(107, 107, 120, 0.3) 50%, rgba(107, 107, 120, 0.2) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-text-sm {
  width: 4rem;
  height: 0.875rem;
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(212, 175, 55, 0.1) 0%, rgba(212, 175, 55, 0.2) 50%, rgba(212, 175, 55, 0.1) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-title {
  width: 8rem;
  height: 1.5rem;
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(212, 175, 55, 0.15) 0%, rgba(212, 175, 55, 0.25) 50%, rgba(212, 175, 55, 0.15) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-text-lg {
  width: 90%;
  height: 0.875rem;
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(107, 107, 120, 0.15) 0%, rgba(107, 107, 120, 0.25) 50%, rgba(107, 107, 120, 0.15) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-text-md {
  width: 70%;
  height: 0.875rem;
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(107, 107, 120, 0.15) 0%, rgba(107, 107, 120, 0.25) 50%, rgba(107, 107, 120, 0.15) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-tag {
  width: 3.5rem;
  height: 1.5rem;
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(45, 27, 78, 0.3) 0%, rgba(45, 27, 78, 0.5) 50%, rgba(45, 27, 78, 0.3) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

.skeleton-preview {
  width: 100%;
  height: 8rem;
  border-radius: 0.5rem;
  background: linear-gradient(90deg, rgba(45, 27, 78, 0.3) 0%, rgba(45, 27, 78, 0.5) 50%, rgba(45, 27, 78, 0.3) 100%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
}

@keyframes skeleton-shimmer {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}
</style>
