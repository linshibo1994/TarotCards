# TarotCards UI 风格指南

> 版本: 2.0.0
> 更新日期: 2025-12-15
> 目标: 打造千万美元级塔罗牌占卜体验

---

## 1. 设计愿景

### 1.1 核心理念

**"神秘而不晦涩，高端而不冷淡，沉浸而不压抑"**

我们的塔罗牌应用致力于创造一个：
- **仪式感强烈** - 每一步操作都像在进行神圣的仪式
- **视觉震撼** - 3D动画和特效让用户惊叹
- **情感共鸣** - 神秘的氛围让用户进入冥想状态
- **零门槛体验** - 无需注册即可开始占卜

### 1.2 竞品分析总结

| 竞品 | 核心特点 | 可借鉴元素 |
|------|----------|------------|
| **Tarotap** | 横向滚动78张牌、AI推荐牌阵、多种塔罗师角色 | 扇形展开的牌组、位置标签设计、Tab切换模式 |
| **Quin** | 多主题牌背、移动端原生体验、社交媒体强传播 | 5000万+曝光量、牌背主题系统、每日免费塔罗 |
| **Hall of Tarot** | AI+真人双轨服务、金色强调色、零门槛设计 | 深色背景+金色按钮、圆形头像信任感、极简首页 |
| **TarotQA** | 问答式占卜、清晰的问题引导 | 问题输入流程优化 |

### 1.3 差异化定位

我们的独特卖点：
1. **真正的3D空间布局** - 凯尔特十字牌阵使用3D perspective展示
2. **电影级洗牌动画** - GSAP + Three.js 打造螺旋洗牌效果
3. **沉浸式仪式体验** - 从洗牌到揭牌的完整情绪曲线
4. **AI深度解读** - 不仅解释单张牌，更分析牌与牌之间的关系

---

## 2. 配色系统

### 2.1 主色板

```css
:root {
  /* 核心品牌色 - 神秘紫 */
  --mystical-dark: #1a0a2e;      /* 深邃紫黑 - 主背景 */
  --mystical-purple: #2d1b4e;    /* 暗紫色 - 卡片背景 */
  --mystical-violet: #4a2c7a;    /* 中紫色 - 悬停/激活态 */

  /* 强调色 - 金色系 */
  --gold-primary: #d4af37;       /* 主金色 - CTA按钮、重要元素 */
  --gold-light: #f4e4bc;         /* 浅金色 - 文字高亮、边框 */
  --gold-dark: #b8860b;          /* 暗金色 - 渐变终点 */

  /* 辅助色 */
  --accent-teal: #70c1b3;        /* 青绿色 - 辅助点缀 */
  --accent-rose: #c77dff;        /* 玫瑰紫 - 魔法粒子 */
  --accent-blue: #4a90d9;        /* 星空蓝 - 背景星星 */

  /* 文字色 */
  --text-primary: #ffffff;       /* 主要文字 */
  --text-secondary: #b8b8c0;     /* 次要文字 */
  --text-tertiary: #6b6b78;      /* 辅助文字 */

  /* 功能色 */
  --success: #4caf50;            /* 成功状态 */
  --warning: #ff9800;            /* 警告状态 */
  --error: #f44336;              /* 错误状态 */
}
```

### 2.2 渐变系统

```css
/* 主背景渐变 - 星空效果 */
--gradient-background: radial-gradient(
  ellipse at center,
  var(--mystical-purple) 0%,
  var(--mystical-dark) 70%,
  #0a0014 100%
);

/* 金色按钮渐变 */
--gradient-gold: linear-gradient(
  135deg,
  var(--gold-primary) 0%,
  var(--gold-light) 50%,
  var(--gold-primary) 100%
);

/* 卡片背面渐变 */
--gradient-card-back: linear-gradient(
  135deg,
  var(--mystical-purple) 0%,
  var(--mystical-dark) 100%
);

/* 发光效果 */
--glow-gold: 0 0 20px rgba(212, 175, 55, 0.5),
             0 0 40px rgba(212, 175, 55, 0.3),
             0 0 60px rgba(212, 175, 55, 0.2);

--glow-purple: 0 0 20px rgba(199, 125, 255, 0.5),
               0 0 40px rgba(199, 125, 255, 0.3);
```

### 2.3 暗色模式

网站默认为暗色主题，不提供亮色模式切换，以保持神秘氛围的一致性。

---

## 3. 字体系统

### 3.1 字体家族

```css
:root {
  /* 标题字体 - 优雅衬线 */
  --font-title: 'Cinzel', 'Noto Serif SC', 'STSong', serif;

  /* 正文字体 - 现代无衬线 */
  --font-body: 'Inter', 'Noto Sans SC', 'PingFang SC', sans-serif;

  /* 装饰字体 - 神秘风格 */
  --font-mystical: 'Marcellus', 'Noto Serif SC', serif;

  /* 等宽字体 - 数字/代码 */
  --font-mono: 'JetBrains Mono', 'Noto Sans SC', monospace;
}
```

### 3.2 字体层级

| 层级 | 用途 | 字体 | 大小 | 行高 | 字重 |
|------|------|------|------|------|------|
| H1 | 页面主标题 | Cinzel | 48px / 3rem | 1.2 | 700 |
| H2 | 区块标题 | Cinzel | 32px / 2rem | 1.3 | 600 |
| H3 | 卡片标题 | Cinzel | 24px / 1.5rem | 1.4 | 600 |
| H4 | 小标题 | Inter | 20px / 1.25rem | 1.4 | 600 |
| Body Large | 重要正文 | Inter | 18px / 1.125rem | 1.6 | 400 |
| Body | 普通正文 | Inter | 16px / 1rem | 1.6 | 400 |
| Body Small | 辅助文字 | Inter | 14px / 0.875rem | 1.5 | 400 |
| Caption | 标注/提示 | Inter | 12px / 0.75rem | 1.4 | 400 |

### 3.3 中文字体优化

```css
/* 中文标题 */
.title-cn {
  font-family: 'Noto Serif SC', 'STSong', serif;
  font-weight: 600;
  letter-spacing: 0.05em;
}

/* 中文正文 */
.body-cn {
  font-family: 'Noto Sans SC', 'PingFang SC', sans-serif;
  font-weight: 400;
  letter-spacing: 0.02em;
}
```

---

## 4. 间距系统

### 4.1 基础间距

采用 8px 基础单位的间距系统：

```css
:root {
  --space-1: 4px;    /* 0.25rem - 紧凑间距 */
  --space-2: 8px;    /* 0.5rem - 小间距 */
  --space-3: 12px;   /* 0.75rem - 默认间距 */
  --space-4: 16px;   /* 1rem - 常用间距 */
  --space-5: 24px;   /* 1.5rem - 中等间距 */
  --space-6: 32px;   /* 2rem - 大间距 */
  --space-8: 48px;   /* 3rem - 区块间距 */
  --space-10: 64px;  /* 4rem - 页面间距 */
  --space-12: 96px;  /* 6rem - 大区块间距 */
}
```

### 4.2 布局容器

```css
/* 最大内容宽度 */
--container-sm: 640px;   /* 小容器 */
--container-md: 768px;   /* 中容器 */
--container-lg: 1024px;  /* 大容器 */
--container-xl: 1280px;  /* 超大容器 */
--container-2xl: 1536px; /* 全宽容器 */

/* 页面内边距 */
--page-padding-mobile: 16px;
--page-padding-tablet: 24px;
--page-padding-desktop: 48px;
```

---

## 5. 组件设计规范

### 5.1 塔罗卡牌

#### 卡牌尺寸

| 尺寸 | 宽度 | 高度 | 圆角 | 使用场景 |
|------|------|------|------|----------|
| XS | 60px | 98px | 6px | 缩略图、历史记录 |
| SM | 80px | 130px | 8px | 移动端牌组 |
| MD | 128px | 208px | 12px | 默认牌阵展示 |
| LG | 160px | 260px | 14px | 详情展示 |
| XL | 200px | 326px | 16px | 全屏展示 |

#### 卡牌样式

```css
.tarot-card {
  /* 基础样式 */
  position: relative;
  border-radius: var(--card-radius);
  overflow: hidden;

  /* 3D 翻转准备 */
  transform-style: preserve-3d;
  perspective: 1000px;

  /* 边框效果 */
  border: 2px solid var(--gold-dark);
  box-shadow:
    0 4px 8px rgba(0, 0, 0, 0.3),
    0 0 20px rgba(212, 175, 55, 0.1);

  /* 过渡动画 */
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.tarot-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow:
    0 12px 24px rgba(0, 0, 0, 0.4),
    var(--glow-gold);
}

/* 卡牌背面 */
.tarot-card-back {
  background: var(--gradient-card-back);
  display: flex;
  align-items: center;
  justify-content: center;
}

.tarot-card-back::before {
  content: '';
  width: 60%;
  height: 60%;
  background: url('/images/card-back-pattern.svg') center/contain no-repeat;
  opacity: 0.3;
}
```

#### 卡牌翻转动画

```css
.tarot-card-inner {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  transition: transform 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.tarot-card.flipped .tarot-card-inner {
  transform: rotateY(180deg);
}

.tarot-card-front,
.tarot-card-back {
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
}

.tarot-card-front {
  transform: rotateY(180deg);
}
```

### 5.2 按钮系统

#### 主按钮 (Primary)

```css
.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;

  padding: 12px 32px;
  min-height: 48px;

  background: var(--gradient-gold);
  color: var(--mystical-dark);

  font-family: var(--font-title);
  font-size: 16px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;

  border: none;
  border-radius: 4px;

  cursor: pointer;
  transition: all 0.3s ease;

  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: var(--glow-gold);
}

.btn-primary:active {
  transform: translateY(0);
}
```

#### 次按钮 (Secondary)

```css
.btn-secondary {
  padding: 12px 32px;
  min-height: 48px;

  background: transparent;
  color: var(--gold-primary);

  border: 2px solid var(--gold-primary);
  border-radius: 4px;

  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: var(--gold-primary);
  color: var(--mystical-dark);
}
```

#### 幽灵按钮 (Ghost)

```css
.btn-ghost {
  padding: 12px 24px;

  background: transparent;
  color: var(--text-secondary);

  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 4px;

  transition: all 0.3s ease;
}

.btn-ghost:hover {
  border-color: var(--gold-primary);
  color: var(--gold-light);
}
```

### 5.3 表单控件

#### 输入框

```css
.input {
  width: 100%;
  padding: 14px 16px;

  background: rgba(45, 27, 78, 0.5);
  color: var(--text-primary);

  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 8px;

  font-family: var(--font-body);
  font-size: 16px;

  transition: all 0.3s ease;
}

.input:focus {
  outline: none;
  border-color: var(--gold-primary);
  box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.2);
}

.input::placeholder {
  color: var(--text-tertiary);
}
```

#### 文本域

```css
.textarea {
  min-height: 120px;
  resize: vertical;

  /* 继承 .input 样式 */
}
```

### 5.4 卡片容器

```css
.card {
  background: linear-gradient(
    135deg,
    rgba(45, 27, 78, 0.8) 0%,
    rgba(26, 10, 46, 0.9) 100%
  );

  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 16px;

  padding: 24px;

  backdrop-filter: blur(10px);

  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.3),
    inset 0 1px 0 rgba(255, 255, 255, 0.05);
}

.card:hover {
  border-color: rgba(212, 175, 55, 0.4);
  box-shadow:
    0 12px 48px rgba(0, 0, 0, 0.4),
    0 0 20px rgba(212, 175, 55, 0.1);
}
```

### 5.5 位置标签

用于牌阵中标识每个位置：

```css
.position-label {
  position: absolute;
  top: -10px;
  left: -10px;

  width: 28px;
  height: 28px;

  display: flex;
  align-items: center;
  justify-content: center;

  background: var(--gradient-gold);
  color: var(--mystical-dark);

  font-family: var(--font-title);
  font-size: 14px;
  font-weight: 700;

  border-radius: 50%;

  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);

  z-index: 10;
}
```

---

## 6. 动画系统

### 6.1 动画原则

1. **有意义** - 每个动画都传达信息或增强体验
2. **流畅** - 使用缓动函数，避免生硬
3. **适度** - 不过度使用，避免视觉疲劳
4. **可禁用** - 尊重 `prefers-reduced-motion`

### 6.2 缓动函数

```css
:root {
  /* 标准缓动 */
  --ease-out: cubic-bezier(0.33, 1, 0.68, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);

  /* 弹性缓动 */
  --ease-bounce: cubic-bezier(0.175, 0.885, 0.32, 1.275);
  --ease-elastic: cubic-bezier(0.68, -0.55, 0.265, 1.55);

  /* 神秘缓动 - 用于卡牌动画 */
  --ease-mystical: cubic-bezier(0.4, 0, 0.2, 1);
}
```

### 6.3 时间常量

```css
:root {
  --duration-fast: 150ms;     /* 微交互 */
  --duration-normal: 300ms;   /* 标准过渡 */
  --duration-slow: 500ms;     /* 重要状态变化 */
  --duration-card: 800ms;     /* 卡牌翻转 */
  --duration-shuffle: 2500ms; /* 洗牌动画 */
}
```

### 6.4 关键帧动画

#### 淡入上升

```css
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

.animate-fade-in-up {
  animation: fadeInUp 0.8s var(--ease-out) forwards;
}
```

#### 脉冲发光

```css
@keyframes pulse-glow {
  0%, 100% {
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
  }
  50% {
    box-shadow: 0 0 40px rgba(212, 175, 55, 0.6);
  }
}

.animate-pulse-glow {
  animation: pulse-glow 2s ease-in-out infinite;
}
```

#### 星星闪烁

```css
@keyframes twinkle {
  0%, 100% {
    opacity: 0.3;
    transform: scale(1);
  }
  50% {
    opacity: 1;
    transform: scale(1.2);
  }
}

.star {
  animation: twinkle 3s ease-in-out infinite;
  animation-delay: var(--delay, 0s);
}
```

#### 漂浮效果

```css
@keyframes float {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-10px);
  }
}

.animate-float {
  animation: float 4s ease-in-out infinite;
}
```

### 6.5 3D 洗牌动画 (GSAP)

```javascript
// 洗牌动画配置
const shuffleAnimation = {
  // 螺旋旋转参数
  spiral: {
    duration: 1.5,
    rotations: 2,
    ease: 'power2.inOut'
  },

  // 卡牌散开参数
  scatter: {
    duration: 0.8,
    radius: 300,       // 散开半径
    maxRotation: 45,   // 最大旋转角度
    stagger: 0.02,     // 错开时间
    ease: 'power3.out'
  },

  // 卡牌聚合参数
  gather: {
    duration: 0.6,
    ease: 'power3.in'
  }
};
```

### 6.6 3D 牌阵动画

```javascript
// 凯尔特十字 3D 布局
const celticCross3D = {
  // 3D 透视
  perspective: 1200,

  // 各位置的 3D 坐标 (x, y, z)
  positions: {
    1: { x: 0, y: 0, z: 0 },        // 中心
    2: { x: 0, y: 0, z: 30, rotateZ: 90 }, // 横跨（抬高）
    3: { x: 0, y: 250, z: -20 },    // 下方（后退）
    4: { x: 0, y: -250, z: -20 },   // 上方（后退）
    5: { x: -200, y: 0, z: -30 },   // 左侧（更后）
    6: { x: 200, y: 0, z: -30 },    // 右侧（更后）
    // 权杖列 7-10...
  }
};
```

---

## 7. 图标系统

### 7.1 图标来源

优先级顺序：
1. **Lucide Icons** - 主要图标库
2. **Phosphor Icons** - 备选图标
3. **自定义 SVG** - 塔罗牌相关专用图标

### 7.2 图标尺寸

```css
--icon-xs: 16px;
--icon-sm: 20px;
--icon-md: 24px;
--icon-lg: 32px;
--icon-xl: 48px;
```

### 7.3 禁止事项

- 禁止使用 Emoji 作为图标
- 禁止使用低分辨率图标
- 禁止在代码中使用内联 SVG（除非必要）

---

## 8. 背景效果

### 8.1 星空背景

```vue
<template>
  <div class="star-background">
    <div v-for="i in 100" :key="i"
         class="star"
         :style="starStyle(i)">
    </div>
    <!-- 流星效果 -->
    <div v-for="j in 3" :key="`meteor-${j}`"
         class="meteor"
         :style="meteorStyle(j)">
    </div>
  </div>
</template>

<style>
.star-background {
  position: fixed;
  inset: 0;
  overflow: hidden;
  background: var(--gradient-background);
}

.star {
  position: absolute;
  width: 2px;
  height: 2px;
  background: white;
  border-radius: 50%;
  animation: twinkle var(--duration) ease-in-out infinite;
}

.meteor {
  position: absolute;
  width: 100px;
  height: 2px;
  background: linear-gradient(90deg, white, transparent);
  animation: meteor 5s linear infinite;
}

@keyframes meteor {
  from {
    transform: translate(0, 0) rotate(-45deg);
    opacity: 1;
  }
  to {
    transform: translate(-1000px, 1000px) rotate(-45deg);
    opacity: 0;
  }
}
</style>
```

### 8.2 粒子效果

使用 Canvas 实现魔法粒子效果：

```javascript
// 粒子配置
const particleConfig = {
  count: 50,
  color: ['#d4af37', '#c77dff', '#70c1b3'],
  size: { min: 2, max: 6 },
  speed: { min: 0.5, max: 2 },
  opacity: { min: 0.3, max: 0.8 }
};
```

---

## 9. 响应式设计

### 9.1 断点系统

```css
/* 移动优先断点 */
--breakpoint-sm: 640px;   /* 大手机 */
--breakpoint-md: 768px;   /* 平板竖屏 */
--breakpoint-lg: 1024px;  /* 平板横屏 */
--breakpoint-xl: 1280px;  /* 小桌面 */
--breakpoint-2xl: 1536px; /* 大桌面 */
```

### 9.2 移动端适配要点

1. **卡牌尺寸** - 移动端使用 SM 尺寸 (80x130px)
2. **牌阵布局** - 凯尔特十字在移动端改为上下两部分
3. **触摸优化** - 按钮最小高度 44px
4. **手势支持** - 支持滑动抽牌、双指缩放

### 9.3 桌面端特性

1. **全屏模式** - 支持全屏沉浸式占卜
2. **键盘快捷键** - 空格键翻牌、方向键切换
3. **鼠标悬停** - 丰富的悬停效果

---

## 10. 无障碍设计

### 10.1 色彩对比

- 文字与背景对比度 ≥ 4.5:1 (WCAG AA)
- 重要按钮对比度 ≥ 7:1 (WCAG AAA)

### 10.2 键盘导航

- 所有交互元素可通过 Tab 聚焦
- 明显的焦点指示器
- 支持 Enter/Space 触发操作

### 10.3 屏幕阅读器

- 所有图片提供 alt 文本
- 动态内容使用 ARIA live regions
- 表单字段关联 label

### 10.4 动画偏好

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## 11. 页面布局规范

### 11.1 首页布局

```
┌────────────────────────────────────────────────────────┐
│ Header (固定, 透明渐变)                                  │
│  Logo          Navigation            登录/用户头像      │
├────────────────────────────────────────────────────────┤
│                                                        │
│                    Hero Section                        │
│                                                        │
│              主标题: 塔罗牌 AI 占卜                      │
│              副标题: 探索内心的指引                       │
│                                                        │
│              [开始占卜] 主按钮                           │
│                                                        │
├────────────────────────────────────────────────────────┤
│                  Feature Cards (3列)                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐             │
│  │ AI 解读  │  │ 多种牌阵  │  │ 沉浸体验  │             │
│  └──────────┘  └──────────┘  └──────────┘             │
├────────────────────────────────────────────────────────┤
│                     Footer                             │
└────────────────────────────────────────────────────────┘
```

### 11.2 占卜流程页布局

```
┌────────────────────────────────────────────────────────┐
│ Header (简化版, 仅 Logo 和返回)                          │
├────────────────────────────────────────────────────────┤
│                                                        │
│           Phase Indicator (步骤指示器)                  │
│           ● 准备 ── ○ 洗牌 ── ○ 抽牌 ── ○ 翻牌          │
│                                                        │
├────────────────────────────────────────────────────────┤
│                                                        │
│                   Main Content                         │
│                                                        │
│              (根据阶段动态切换)                          │
│                                                        │
│              1. 问题输入 + 牌阵选择                      │
│              2. 3D 洗牌动画                             │
│              3. 抽牌界面                                │
│              4. 翻牌 + AI 解读                          │
│                                                        │
├────────────────────────────────────────────────────────┤
│                  Action Bar                            │
│                 [下一步] 按钮                           │
└────────────────────────────────────────────────────────┘
```

### 11.3 凯尔特十字牌阵布局 (3D 版本)

```
                    ┌───┐
                    │ 4 │  目标
                    └───┘
                      ↑
    ┌───┐    ┌───┐    z轴
    │ 5 │    │ 1 │────┼────  ┌───┐   ┌───┐
    └───┘  ╔═╧═══╧═╗  │      │ 10│   │结果│
   过去    ║   2   ║  │      └───┘   │    │
           ╚═══════╝  │      ┌───┐   │    │
              ↓       │      │ 9 │   │ 权 │
            ┌───┐     │      └───┘   │ 杖 │
            │ 3 │  潜意识    ┌───┐   │ 列 │
            └───┘            │ 8 │   │    │
                  ┌───┐      └───┘   │    │
                  │ 6 │      ┌───┐   │    │
                  └───┘      │ 7 │   └───┘
                  未来       └───┘
                             自我

3D 特性:
- 位置 2 在 z 轴上抬高 30px，不再遮挡位置 1
- 位置 3、4、5、6 稍微后退 (z: -20px)
- 权杖列位于右侧，正面朝向用户
```

---

## 12. 实施检查清单

### 12.1 开发前检查

- [ ] 安装所需字体 (Cinzel, Inter, Noto Sans SC)
- [ ] 配置 Tailwind CSS 自定义主题
- [ ] 设置 GSAP 动画库
- [ ] 准备塔罗牌图片资源 (78张)

### 12.2 组件开发检查

- [ ] TarotCard 组件实现 3D 翻转
- [ ] ShuffleAnimation 组件实现螺旋洗牌
- [ ] CelticCrossLayout 组件实现 3D 空间布局
- [ ] StarBackground 组件实现星空效果
- [ ] Button 系列组件实现所有变体

### 12.3 页面开发检查

- [ ] 首页布局和动画
- [ ] 占卜流程页各阶段
- [ ] 结果页布局
- [ ] 响应式适配测试
- [ ] 无障碍测试

### 12.4 上线前检查

- [ ] 所有动画在移动端流畅
- [ ] 键盘导航完整
- [ ] 色彩对比度达标
- [ ] 加载性能优化
- [ ] SEO meta 标签

---

## 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| 2.0.0 | 2025-12-15 | 完整重构，添加3D布局、竞品分析、详细动画规范 |
| 1.0.0 | 2025-12-10 | 初始版本 |
