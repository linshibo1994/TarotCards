# CSS 变量使用示例

本文档展示如何在组件中使用 `variables.css` 中定义的 CSS 变量。

## 1. 在 Vue 组件的 `<style>` 中使用

### 示例 1: 使用颜色变量

```vue
<template>
  <div class="tarot-card">
    <h3>塔罗牌标题</h3>
    <p>描述文字</p>
  </div>
</template>

<style scoped>
.tarot-card {
  /* 使用背景渐变 */
  background: var(--gradient-card-back);

  /* 使用金色边框 */
  border: 2px solid var(--gold-primary);
  border-radius: var(--card-md-radius);

  /* 使用间距变量 */
  padding: var(--space-6);
  margin: var(--space-4);

  /* 使用发光效果 */
  box-shadow: var(--glow-gold);

  /* 使用动画时长和缓动 */
  transition: all var(--duration-normal) var(--ease-out);
}

.tarot-card:hover {
  box-shadow: var(--glow-purple);
  transform: translateY(-8px);
}

.tarot-card h3 {
  /* 使用标题字体 */
  font-family: var(--font-title);
  color: var(--gold-light);
}

.tarot-card p {
  /* 使用正文字体 */
  font-family: var(--font-body);
  color: var(--text-secondary);
}
</style>
```

### 示例 2: 使用卡牌尺寸变量

```vue
<template>
  <div class="card-container">
    <div class="card-sm">小卡片</div>
    <div class="card-md">中等卡片</div>
    <div class="card-lg">大卡片</div>
  </div>
</template>

<style scoped>
.card-sm {
  width: var(--card-sm-width);
  height: var(--card-sm-height);
  border-radius: var(--card-sm-radius);
}

.card-md {
  width: var(--card-md-width);
  height: var(--card-md-height);
  border-radius: var(--card-md-radius);
}

.card-lg {
  width: var(--card-lg-width);
  height: var(--card-lg-height);
  border-radius: var(--card-lg-radius);
}

/* 所有卡片共同样式 */
.card-sm,
.card-md,
.card-lg {
  background: var(--mystical-purple);
  border: 2px solid var(--gold-dark);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-primary);
  font-family: var(--font-title);
}
</style>
```

### 示例 3: 使用动画变量

```vue
<template>
  <button class="mystical-button" @click="onClick">
    开始占卜
  </button>
</template>

<style scoped>
.mystical-button {
  /* 使用金色渐变背景 */
  background: var(--gradient-gold);

  /* 使用深色文字 */
  color: var(--mystical-dark);

  /* 使用字体和间距 */
  font-family: var(--font-title);
  padding: var(--space-4) var(--space-6);

  /* 使用圆角 */
  border-radius: 8px;
  border: none;

  /* 使用动画变量 */
  transition:
    transform var(--duration-normal) var(--ease-bounce),
    box-shadow var(--duration-fast) var(--ease-out);

  cursor: pointer;
}

.mystical-button:hover {
  transform: translateY(-4px) scale(1.05);
  box-shadow: var(--glow-gold);
}

.mystical-button:active {
  transform: translateY(-1px) scale(1.02);
  transition-duration: var(--duration-fast);
}
</style>
```

### 示例 4: 3D 翻转卡片动画

```vue
<template>
  <div class="flip-container" :class="{ flipped: isFlipped }" @click="toggleFlip">
    <div class="flipper">
      <div class="front">
        <img src="/cards/back.png" alt="卡片背面">
      </div>
      <div class="back">
        <img src="/cards/the-fool.png" alt="愚者">
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const isFlipped = ref(false)

const toggleFlip = () => {
  isFlipped.value = !isFlipped.value
}
</script>

<style scoped>
.flip-container {
  /* 使用卡片尺寸 */
  width: var(--card-md-width);
  height: var(--card-md-height);

  /* 3D 透视 */
  perspective: 1000px;
  cursor: pointer;
}

.flipper {
  position: relative;
  width: 100%;
  height: 100%;

  /* 使用卡片翻转动画时长和神秘缓动 */
  transition: transform var(--duration-card) var(--ease-mystical);
  transform-style: preserve-3d;
}

.flip-container.flipped .flipper {
  transform: rotateY(180deg);
}

.front,
.back {
  position: absolute;
  width: 100%;
  height: 100%;

  /* 使用圆角 */
  border-radius: var(--card-md-radius);

  /* 使用边框和阴影 */
  border: 2px solid var(--gold-dark);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);

  backface-visibility: hidden;
}

.front {
  background: var(--gradient-card-back);
}

.back {
  background: white;
  transform: rotateY(180deg);
}

.front:hover,
.back:hover {
  box-shadow: var(--glow-gold);
}
</style>
```

## 2. 在 Tailwind CSS 中使用

### 配置 Tailwind 使用 CSS 变量

在 `tailwind.config.js` 中扩展主题：

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        mystical: {
          dark: 'var(--mystical-dark)',
          purple: 'var(--mystical-purple)',
          violet: 'var(--mystical-violet)',
        },
        gold: {
          primary: 'var(--gold-primary)',
          light: 'var(--gold-light)',
          dark: 'var(--gold-dark)',
        },
        accent: {
          teal: 'var(--accent-teal)',
          rose: 'var(--accent-rose)',
          blue: 'var(--accent-blue)',
        },
      },
      fontFamily: {
        title: 'var(--font-title)',
        body: 'var(--font-body)',
        mystical: 'var(--font-mystical)',
        mono: 'var(--font-mono)',
      },
      spacing: {
        1: 'var(--space-1)',
        2: 'var(--space-2)',
        3: 'var(--space-3)',
        4: 'var(--space-4)',
        5: 'var(--space-5)',
        6: 'var(--space-6)',
        8: 'var(--space-8)',
        10: 'var(--space-10)',
        12: 'var(--space-12)',
      },
      transitionDuration: {
        fast: 'var(--duration-fast)',
        normal: 'var(--duration-normal)',
        slow: 'var(--duration-slow)',
        card: 'var(--duration-card)',
        shuffle: 'var(--duration-shuffle)',
      },
      transitionTimingFunction: {
        'out-custom': 'var(--ease-out)',
        'bounce-custom': 'var(--ease-bounce)',
        'mystical': 'var(--ease-mystical)',
      },
    },
  },
  plugins: [],
}
```

### 在模板中使用 Tailwind 类

```vue
<template>
  <div class="bg-mystical-dark text-gold-light font-title p-6 rounded-lg">
    <h2 class="text-2xl mb-4 font-title">塔罗牌标题</h2>
    <p class="font-body text-base">描述文字</p>
    <button class="mt-6 px-6 py-4 bg-gold-primary text-mystical-dark
                   hover:scale-105 transition-transform duration-normal
                   ease-bounce-custom rounded">
      开始占卜
    </button>
  </div>
</template>
```

## 3. 在 JavaScript/TypeScript 中动态使用

```vue
<script setup>
import { onMounted, ref } from 'vue'

const cardElement = ref(null)

onMounted(() => {
  // 读取 CSS 变量值
  const rootStyles = getComputedStyle(document.documentElement)
  const goldColor = rootStyles.getPropertyValue('--gold-primary').trim()
  const duration = rootStyles.getPropertyValue('--duration-card').trim()

  console.log('金色:', goldColor) // #d4af37
  console.log('动画时长:', duration) // 800ms

  // 动态设置 CSS 变量
  if (cardElement.value) {
    cardElement.value.style.setProperty('--custom-delay', '2s')
  }
})
</script>

<template>
  <div ref="cardElement" class="animated-card">
    动画卡片
  </div>
</template>

<style scoped>
.animated-card {
  animation: fadeIn var(--duration-slow) var(--ease-out);
  animation-delay: var(--custom-delay, 0s);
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
</style>
```

## 4. 响应式使用

```vue
<style scoped>
.responsive-container {
  padding: var(--page-padding-mobile);
}

/* 使用 Tailwind 断点或媒体查询 */
@media (min-width: 768px) {
  .responsive-container {
    padding: var(--page-padding-tablet);
  }
}

@media (min-width: 1024px) {
  .responsive-container {
    padding: var(--page-padding-desktop);
  }
}
</style>
```

## 5. 组合使用多个变量

```vue
<style scoped>
.mystical-card {
  /* 组合使用多个变量创建复杂效果 */
  background: var(--gradient-card-back);
  border: 2px solid var(--gold-primary);
  border-radius: var(--card-md-radius);
  padding: var(--space-6);
  box-shadow: var(--glow-gold);

  /* 组合动画变量 */
  transition:
    transform var(--duration-normal) var(--ease-out),
    box-shadow var(--duration-fast) var(--ease-mystical),
    border-color var(--duration-normal) var(--ease-out);
}

.mystical-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: var(--glow-purple);
  border-color: var(--accent-rose);
}

.mystical-card h3 {
  font-family: var(--font-title);
  color: var(--gold-light);
  margin-bottom: var(--space-4);
}

.mystical-card p {
  font-family: var(--font-body);
  color: var(--text-secondary);
  line-height: 1.6;
}
</style>
```

## 6. 最佳实践

### ✅ 推荐做法

1. **优先使用 CSS 变量**，而不是硬编码颜色和尺寸
2. **保持一致性**，使用标准化的间距和尺寸
3. **利用语义化命名**，如 `--text-primary` 而不是 `--white`
4. **组合变量**创建复杂效果，提高可维护性

```css
/* ✅ 好 */
.card {
  background: var(--mystical-purple);
  padding: var(--space-6);
  transition: transform var(--duration-normal) var(--ease-out);
}

/* ❌ 不好 */
.card {
  background: #2d1b4e;
  padding: 32px;
  transition: transform 300ms cubic-bezier(0.33, 1, 0.68, 1);
}
```

### ✅ 性能优化

```css
/* 使用 CSS 变量不会影响性能，但注意避免过度使用 calc() */

/* ✅ 性能好 */
.element {
  width: var(--card-md-width);
}

/* ⚠️ 谨慎使用 */
.element {
  width: calc(var(--card-md-width) * 1.5 + var(--space-4) * 2);
}
```

### ✅ 无障碍支持

所有动画变量已考虑 `prefers-reduced-motion`，无需额外处理：

```css
/* variables.css 已经包含，组件无需重复 */
@media (prefers-reduced-motion: reduce) {
  :root {
    --duration-fast: 0ms;
    --duration-normal: 0ms;
    /* ... */
  }
}
```

## 7. 常见问题

### Q: CSS 变量和 Tailwind 冲突吗？
A: 不冲突。CSS 变量提供基础设计令牌，Tailwind 可以引用这些变量。两者配合使用效果最佳。

### Q: 如何在 TypeScript 中获得类型提示？
A: 可以创建类型定义文件：

```typescript
// types/css-variables.d.ts
export type CSSVariable =
  | '--mystical-dark'
  | '--gold-primary'
  | '--duration-normal'
  // ... 其他变量
```

### Q: 浏览器兼容性如何？
A: CSS 变量被所有现代浏览器支持 (Chrome 49+, Firefox 31+, Safari 9.1+)。不需要考虑 IE11。

---

**相关文件：**
- `/Users/linshibo/GithubProject/TarotCards/docs/ui-style-guide.md` - 完整 UI 风格指南
- `/Users/linshibo/GithubProject/TarotCards/frontend/src/assets/styles/variables.css` - CSS 变量定义
- `/Users/linshibo/GithubProject/TarotCards/frontend/src/assets/styles/main.css` - 全局样式
