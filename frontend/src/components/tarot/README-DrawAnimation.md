# DrawAnimation 组件

## 概述

DrawAnimation.vue 是一个用于实现塔罗牌抽牌飞行动画的Vue 3组件。支持多张牌依次从牌堆飞向目标位置，并带有3D旋转和金色拖尾粒子效果。

## 功能特性

- 3D飞行动画：卡牌在飞行过程中有X轴、Y轴、Z轴的旋转效果
- Stagger效果：多张牌依次飞出，间隔可配置
- 弹性缓动：到达目标位置时有弹性效果
- 金色拖尾：可选的金色粒子拖尾效果
- 响应式：自动适配移动端和桌面端
- 无障碍：支持prefers-reduced-motion偏好设置

## 安装依赖

组件依赖GSAP动画库，确保已安装：

```bash
npm install gsap
```

## Props

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| cards | DrawAnimationCard[] | 必填 | 要飞的牌数据数组 |
| targets | AnimationTarget[] | 必填 | 目标位置数组 |
| duration | number | 0.8 | 单张牌动画时长（秒） |
| staggerDelay | number | 0.2 | 牌之间间隔（秒） |
| showTrail | boolean | true | 是否显示金色拖尾 |

## Events

| 事件名 | 参数 | 说明 |
|--------|------|------|
| cardArrived | index: number | 单张牌到达目标位置时触发 |
| complete | - | 所有动画完成时触发 |

## 类型定义

```typescript
// 卡牌数据
export interface DrawAnimationCard {
  id: number
  code: string
  name_cn: string
  image_url: string
}

// 目标位置
export interface AnimationTarget {
  x: number
  y: number
}
```

## 使用示例

### 基础用法

```vue
<template>
  <div>
    <!-- 抽牌动画组件 -->
    <DrawAnimation
      :cards="cards"
      :targets="targets"
      @card-arrived="handleCardArrived"
      @complete="handleComplete"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import DrawAnimation from '@/components/tarot/DrawAnimation.vue'

// 卡牌数据（三张牌示例）
const cards = ref([
  { id: 1, code: 'major_00', name_cn: '愚者', image_url: '/images/cards/major_00.jpg' },
  { id: 2, code: 'major_07', name_cn: '战车', image_url: '/images/cards/major_07.jpg' },
  { id: 3, code: 'major_19', name_cn: '太阳', image_url: '/images/cards/major_19.jpg' }
])

// 目标位置（三张牌横排）
const targets = ref([
  { x: -200, y: 100 },  // 左侧
  { x: 0, y: 100 },     // 中间
  { x: 200, y: 100 }    // 右侧
])

// 单张牌到达处理
const handleCardArrived = (index: number) => {
  console.log(`卡牌 ${index + 1} 已到达`)
}

// 动画完成处理
const handleComplete = () => {
  console.log('所有卡牌动画完成')
}
</script>
```

### 手动控制动画

```vue
<template>
  <div>
    <button @click="startAnimation">开始动画</button>
    <button @click="resetAnimation">重置</button>

    <DrawAnimation
      ref="animationRef"
      :cards="cards"
      :targets="targets"
      @complete="handleComplete"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import DrawAnimation from '@/components/tarot/DrawAnimation.vue'

const animationRef = ref<InstanceType<typeof DrawAnimation> | null>(null)

const cards = ref([...])
const targets = ref([...])

// 手动开始动画
const startAnimation = () => {
  animationRef.value?.start()
}

// 重置动画
const resetAnimation = () => {
  animationRef.value?.reset()
}

const handleComplete = () => {
  console.log('动画完成')
}
</script>
```

### 自定义配置

```vue
<template>
  <DrawAnimation
    :cards="cards"
    :targets="targets"
    :duration="1.2"
    :stagger-delay="0.3"
    :show-trail="false"
    @card-arrived="handleCardArrived"
    @complete="handleComplete"
  />
</template>
```

## 暴露的方法

组件通过`defineExpose`暴露以下方法：

- `start()`: 手动开始动画
- `stop()`: 停止动画
- `reset()`: 重置动画

## 坐标系统

目标位置`targets`使用相对于屏幕中心的坐标系统：

- 原点(0, 0)：屏幕中心
- X轴：向右为正，向左为负
- Y轴：向下为正，向上为负

示例：
```typescript
const targets = [
  { x: -200, y: 0 },    // 中心左侧200px
  { x: 0, y: 0 },       // 正中心
  { x: 200, y: 0 },     // 中心右侧200px
  { x: 0, y: -150 },    // 中心上方150px
  { x: 0, y: 150 }      // 中心下方150px
]
```

## 动画细节

### 飞行轨迹

卡牌从牌堆中心(0, 0)飞向目标位置，飞行过程中会进行3D旋转：

- X轴旋转（上下翻转）：`Math.sin(progress * Math.PI * 2) * 180`
- Y轴旋转（左右翻转）：`Math.sin(progress * Math.PI * 3) * 90`
- Z轴旋转（自转）：`progress * 360 * 2`

### 缓动函数

- 主要飞行动画：`cubic-bezier(0.175, 0.885, 0.32, 1.275)` （弹性缓动）
- 到达时弹性：`elastic.out(1, 0.5)`

### Stagger效果

多张牌依次飞出，时间间隔由`staggerDelay`控制（默认0.2秒）。

例如：3张牌，staggerDelay=0.2秒
- 第1张：0秒开始
- 第2张：0.2秒开始
- 第3张：0.4秒开始

## 样式定制

组件使用CSS变量，可在全局CSS中覆盖：

```css
:root {
  --mystical-purple: #2d1b4e;
  --mystical-dark: #1a0a2e;
  --gold-primary: #d4af37;
  --gold-light: #f4e4bc;
  --gold-dark: #b8860b;
}
```

## 响应式适配

卡牌尺寸会根据屏幕宽度自动调整：

- 桌面端（> 768px）：128px × 208px
- 移动端（≤ 768px）：80px × 130px
- 小屏手机（≤ 640px）：60px × 98px

## 性能优化

- 使用`will-change: transform`优化动画性能
- 使用`transform-style: preserve-3d`启用硬件加速
- 支持`prefers-reduced-motion`媒体查询，尊重用户偏好

## 注意事项

1. 确保`cards`和`targets`数组长度一致
2. 组件挂载时会自动开始动画，如需手动控制请使用ref
3. 目标位置坐标为相对于屏幕中心的坐标
4. 动画过程中组件使用`pointer-events: none`，不会阻挡用户交互

## 完整示例

查看`DrawAnimationExample.vue`获取完整的可运行示例。

## 相关文档

- [UI风格指南](/docs/ui-style-guide.md)
- [需求文档](/docs/requirements.md)
- [GSAP文档](https://greensock.com/docs/)
