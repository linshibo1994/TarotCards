# 塔罗牌组件使用文档

## 组件清单

本项目共创建了 7 个 Vue 3 组件,总计约 1000 行代码。所有组件使用 TypeScript + Composition API 开发,完全符合需求规范。

### 1. 公共组件 (common/)

#### StarBackground.vue - 星空粒子背景

**功能**: 使用 Canvas API 绘制流动的星空背景,包含 150 个闪烁的星星粒子。

**特性**:
- Canvas 实时动画渲染
- 星星闪烁和移动效果
- 性能优化(requestAnimationFrame)
- 响应式调整 canvas 尺寸
- Canvas 不支持时降级为 CSS 渐变

**使用示例**:
```vue
<template>
  <StarBackground />
  <div class="relative z-10">
    <!-- 你的内容 -->
  </div>
</template>

<script setup lang="ts">
import StarBackground from '@/components/common/StarBackground.vue'
</script>
```

---

### 2. 布局组件 (layout/)

#### Header.vue - 页头导航

**功能**: 响应式页头导航,包含 Logo、桌面导航和移动端滑动菜单。

**Props**:
- `title?: string` - 自定义标题(可选)

**特性**:
- 桌面端横向导航
- 移动端滑动面板菜单
- 汉堡按钮动画切换
- 完整的无障碍支持(aria-*)

**使用示例**:
```vue
<template>
  <Header title="神秘塔罗" />
</template>
```

#### Footer.vue - 页脚

**功能**: 简洁的页脚信息展示。

**特性**:
- 自动显示当前年份
- 响应式布局
- 神秘主题风格

---

### 3. 塔罗牌核心组件 (tarot/)

#### TarotCard.vue - 单张塔罗牌

**功能**: 可翻转的 3D 塔罗牌组件,支持正位/逆位显示。

**Props**:
```typescript
interface Props {
  card?: {
    id: number
    name: string       // 中文名
    nameEn: string     // 英文名
    image: string      // 图片 URL
  }
  isReversed?: boolean  // 是否逆位(默认 false)
  isFlipped?: boolean   // 是否已翻开(默认 false)
  size?: 'sm' | 'md' | 'lg'  // 尺寸(默认 'md')
}
```

**尺寸定义**:
- `sm`: 96px × 156px (移动端)
- `md`: 128px × 208px (默认)
- `lg`: 160px × 260px (大屏)

**Events**:
- `@click` - 点击牌面触发

**使用示例**:
```vue
<template>
  <TarotCard
    :card="cardData"
    :is-reversed="false"
    :is-flipped="isFlipped"
    size="md"
    @click="handleCardClick"
  />
</template>

<script setup lang="ts">
import { ref } from 'vue'
import TarotCard from '@/components/tarot/TarotCard.vue'

const isFlipped = ref(false)
const cardData = {
  id: 1,
  name: '愚者',
  nameEn: 'The Fool',
  image: '/images/cards/major_00.jpg'
}

const handleCardClick = () => {
  isFlipped.value = !isFlipped.value
}
</script>
```

---

#### CardDeck.vue - 牌组

**功能**: 可堆叠或扇形展开的牌组显示。

**Props**:
```typescript
interface Props {
  cards: Array<{
    id: number
    name: string
  }>
  isSpread?: boolean     // 是否展开成扇形(默认 false)
  maxDisplay?: number    // 最多显示牌数(默认 21)
}
```

**Events**:
- `@select(index: number)` - 选中某张牌

**使用示例**:
```vue
<template>
  <CardDeck
    :cards="cardList"
    :is-spread="isSpread"
    :max-display="21"
    @select="handleSelect"
  />
  <button @click="isSpread = !isSpread">
    {{ isSpread ? '收起' : '展开' }}
  </button>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import CardDeck from '@/components/tarot/CardDeck.vue'

const isSpread = ref(false)
const cardList = Array.from({ length: 78 }, (_, i) => ({
  id: i + 1,
  name: `牌 ${i + 1}`
}))

const handleSelect = (index: number) => {
  console.log('选中第', index + 1, '张牌')
}
</script>
```

---

#### ShuffleAnimation.vue - 洗牌动画

**功能**: 使用 GSAP 实现的复杂洗牌动画效果。

**Props**:
```typescript
interface Props {
  cardCount?: number  // 牌的数量(默认 78)
}
```

**Events**:
- `@complete` - 洗牌动画完成

**暴露方法**:
- `startShuffle()` - 开始洗牌动画

**依赖**: 需要安装 `gsap`
```bash
npm install gsap
```

**使用示例**:
```vue
<template>
  <ShuffleAnimation
    ref="shuffleRef"
    :card-count="78"
    @complete="onShuffleComplete"
  />
  <button @click="startShuffling">开始洗牌</button>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import ShuffleAnimation from '@/components/tarot/ShuffleAnimation.vue'

const shuffleRef = ref<InstanceType<typeof ShuffleAnimation>>()

const startShuffling = () => {
  shuffleRef.value?.startShuffle()
}

const onShuffleComplete = () => {
  console.log('洗牌完成!')
}
</script>
```

**动画流程**:
1. 牌组螺旋旋转 360° (1.5s)
2. 牌张散开到随机位置 (0.6s, stagger)
3. 牌张聚合回原位 (0.6s, stagger)

---

#### SpreadLayout.vue - 牌阵布局

**功能**: 根据牌阵类型显示不同的牌面布局(单张、三张、凯尔特十字)。

**Props**:
```typescript
interface Props {
  spreadType: 'single' | 'three_card' | 'celtic_cross'
  cards: Array<{
    card: {
      id: number
      name: string
      nameEn: string
      image: string
    }
    is_reversed: boolean
  }>
  revealedPositions: number[]  // 已翻开的位置索引
}
```

**Events**:
- `@reveal(position: number)` - 翻开某个位置的牌

**牌阵类型说明**:

1. **single** - 单张牌
   - 位置: 居中
   - 含义: 当前指引

2. **three_card** - 三张牌
   - 位置: 横排
   - 含义: 过去 - 现在 - 未来

3. **celtic_cross** - 凯尔特十字(10张牌)
   - 布局:
   ```
          [4]
       [3][0][1][5]
          [2]
            [6]
            [7]
            [8]
            [9]
   ```
   - 含义:
     - 0: 当前状况
     - 1: 挑战/机遇
     - 2: 根源
     - 3: 过去影响
     - 4: 可能发展
     - 5: 近期未来
     - 6: 自我认知
     - 7: 外部环境
     - 8: 希望/恐惧
     - 9: 最终结果

**使用示例**:
```vue
<template>
  <SpreadLayout
    :spread-type="spreadType"
    :cards="drawnCards"
    :revealed-positions="revealed"
    @reveal="handleReveal"
  />
</template>

<script setup lang="ts">
import { ref } from 'vue'
import SpreadLayout from '@/components/tarot/SpreadLayout.vue'

const spreadType = ref<'single' | 'three_card' | 'celtic_cross'>('three_card')
const revealed = ref<number[]>([])

const drawnCards = [
  {
    card: {
      id: 1,
      name: '愚者',
      nameEn: 'The Fool',
      image: '/images/cards/major_00.jpg'
    },
    is_reversed: false
  },
  // ... 更多牌
]

const handleReveal = (position: number) => {
  if (!revealed.value.includes(position)) {
    revealed.value.push(position)
  }
}
</script>
```

---

## 设计规范

### 颜色系统

```css
/* 主色调 */
--mystic-dark: #1a0a2e;      /* 深紫色 */
--mystic-darker: #0d1b2a;    /* 深蓝色 */
--mystic-purple: #2d1b4e;    /* 中紫色 */

/* 强调色 */
--gold-primary: #d4af37;     /* 金色 */
--gold-light: #f4e4bc;       /* 浅金色 */

/* 渐变 */
background: linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%);
```

### 动画规范

**缓动函数**:
```css
transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
```

**悬浮效果**:
```css
transform: translateY(-10px) rotateX(5deg);
box-shadow: 0 0 30px rgba(212, 175, 55, 0.5);
```

### 响应式断点

- 移动端: < 768px
- 平板: 768px - 1024px
- 桌面: > 1024px

---

## 完整使用示例

### 占卜流程页面

```vue
<template>
  <div class="relative min-h-screen">
    <!-- 背景 -->
    <StarBackground />

    <!-- 页头 -->
    <Header />

    <!-- 主内容 -->
    <main class="relative z-10 container mx-auto px-4 py-8">
      <!-- 阶段1: 洗牌 -->
      <section v-if="phase === 'shuffle'" class="py-12">
        <ShuffleAnimation
          ref="shuffleRef"
          :card-count="78"
          @complete="onShuffleComplete"
        />
        <div class="text-center mt-8">
          <button @click="startShuffle" class="btn-primary">
            开始洗牌
          </button>
        </div>
      </section>

      <!-- 阶段2: 抽牌 -->
      <section v-else-if="phase === 'draw'" class="py-12">
        <CardDeck
          :cards="allCards"
          :is-spread="true"
          :max-display="21"
          @select="drawCard"
        />
        <p class="text-center text-gold-light mt-4">
          请选择 {{ needCardCount - drawnCards.length }} 张牌
        </p>
      </section>

      <!-- 阶段3: 查看结果 -->
      <section v-else-if="phase === 'result'" class="py-12">
        <SpreadLayout
          :spread-type="spreadType"
          :cards="drawnCards"
          :revealed-positions="revealedPositions"
          @reveal="revealCard"
        />
        <div class="text-center mt-8">
          <button @click="resetReading" class="btn-secondary">
            重新占卜
          </button>
        </div>
      </section>
    </main>

    <!-- 页脚 -->
    <Footer />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import StarBackground from '@/components/common/StarBackground.vue'
import Header from '@/components/layout/Header.vue'
import Footer from '@/components/layout/Footer.vue'
import ShuffleAnimation from '@/components/tarot/ShuffleAnimation.vue'
import CardDeck from '@/components/tarot/CardDeck.vue'
import SpreadLayout from '@/components/tarot/SpreadLayout.vue'

type Phase = 'shuffle' | 'draw' | 'result'

const phase = ref<Phase>('shuffle')
const shuffleRef = ref()
const spreadType = ref<'single' | 'three_card' | 'celtic_cross'>('three_card')
const needCardCount = ref(3)
const drawnCards = ref<any[]>([])
const revealedPositions = ref<number[]>([])
const allCards = ref(/* 78张牌数据 */)

const startShuffle = () => {
  shuffleRef.value?.startShuffle()
}

const onShuffleComplete = () => {
  phase.value = 'draw'
}

const drawCard = (index: number) => {
  if (drawnCards.value.length < needCardCount.value) {
    drawnCards.value.push({
      card: allCards.value[index],
      is_reversed: Math.random() > 0.5
    })

    if (drawnCards.value.length === needCardCount.value) {
      setTimeout(() => {
        phase.value = 'result'
      }, 500)
    }
  }
}

const revealCard = (position: number) => {
  if (!revealedPositions.value.includes(position)) {
    revealedPositions.value.push(position)
  }
}

const resetReading = () => {
  phase.value = 'shuffle'
  drawnCards.value = []
  revealedPositions.value = []
}
</script>

<style scoped>
.btn-primary {
  @apply px-8 py-3 bg-gradient-to-r from-[#d4af37] to-[#f4e4bc]
         text-[#1a0a2e] font-bold rounded-lg
         hover:shadow-[0_0_30px_rgba(212,175,55,0.6)]
         transition-all duration-300;
}

.btn-secondary {
  @apply px-6 py-2 border-2 border-[#d4af37] text-[#d4af37]
         rounded-lg hover:bg-[#d4af37] hover:text-[#1a0a2e]
         transition-all duration-300;
}
</style>
```

---

## 技术栈

- **Vue 3.4+** - Composition API
- **TypeScript 5.0+** - 类型安全
- **Tailwind CSS 3.x** - 样式框架
- **GSAP 3.x** - 动画库(仅 ShuffleAnimation)
- **Vite 5.0+** - 构建工具

---

## 性能优化

1. **StarBackground**: 使用 `requestAnimationFrame` 优化动画性能
2. **CardDeck/SpreadLayout**: 响应式监听 window resize 并防抖
3. **TarotCard**: 3D 变换使用 GPU 加速(`transform-style: preserve-3d`)
4. **移动端适配**: 小屏幕自动缩放,避免溢出

---

## 代码质量

- ✅ 完整的 TypeScript 类型定义
- ✅ Vue 3 Composition API 最佳实践
- ✅ 响应式设计(支持移动端)
- ✅ 无障碍支持(aria-* 属性)
- ✅ 错误边界处理(Canvas 降级)
- ✅ 中文注释完整
- ✅ 无 emoji(符合规范)

---

## 浏览器兼容性

- Chrome/Edge 90+
- Safari 14+
- Firefox 88+
- 移动端浏览器(iOS Safari 14+, Chrome Android)

**注意**: Canvas 动画需要现代浏览器支持。不支持的浏览器会自动降级为 CSS 渐变背景。

---

## 下一步建议

1. **类型统一**: 创建 `src/types/tarot.ts` 统一管理所有接口
2. **主题配置**: 在 `tailwind.config.js` 中定义颜色变量
3. **Storybook**: 为每个组件编写 Story 文档
4. **单元测试**: 使用 Vitest + Testing Library 编写测试
5. **性能监控**: 集成 Lighthouse CI

---

生成时间: 2025-12-12
