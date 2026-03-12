# CardDetail 组件使用说明

## 概述

CardDetail 是一个模态弹窗组件，用于展示塔罗牌的详细信息，包括牌面图片、中英文名称、正位/逆位状态、关键词、元素/星座信息和象征意义。

## 功能特性

- 模态弹窗形式，使用 Teleport 渲染到 body
- 支持正位/逆位状态显示
- 关键词标签化展示
- 响应式设计，适配移动端
- 流畅的打开/关闭过渡动画
- 点击遮罩或关闭按钮关闭弹窗
- 毛玻璃效果（backdrop-filter）
- 滚动条美化

## Props

| 属性 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| card | TarotCard \| null | 是 | null | 塔罗牌数据对象 |
| isReversed | boolean | 否 | false | 是否为逆位 |
| visible | boolean | 否 | false | 是否显示弹窗 |

### TarotCard 接口定义

```typescript
interface CardMeaning {
  general?: string      // 综合含义
  love?: string        // 爱情含义
  career?: string      // 事业含义
  keywords?: string[]  // 关键词数组
}

interface TarotCard {
  id: number
  name_cn: string              // 中文名
  name_en: string              // 英文名
  image_url?: string           // 图片URL
  upright_meaning: CardMeaning // 正位含义
  reversed_meaning: CardMeaning // 逆位含义
  element?: string             // 元素（如：风、火、水、土）
  zodiac?: string              // 对应星座或行星
  symbolism?: string           // 象征意义
}
```

## Events

| 事件名 | 参数 | 说明 |
|--------|------|------|
| close | - | 关闭弹窗时触发 |

## 使用示例

### 基础用法

```vue
<template>
  <div>
    <!-- 触发按钮 -->
    <button @click="showDetail = true">
      查看牌义详情
    </button>

    <!-- CardDetail 组件 -->
    <CardDetail
      :card="cardData"
      :isReversed="false"
      :visible="showDetail"
      @close="showDetail = false"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import CardDetail from '@/components/tarot/CardDetail.vue'

const showDetail = ref(false)

const cardData = ref({
  id: 1,
  name_cn: '愚者',
  name_en: 'The Fool',
  image_url: '/images/cards/major_00.jpg',
  upright_meaning: {
    general: '新的开始和冒险',
    love: '新的感情关系',
    career: '新的工作机会',
    keywords: ['纯真', '信任', '自由']
  },
  reversed_meaning: {
    general: '鲁莽和缺乏思考',
    love: '感情的不稳定',
    career: '职业的混乱',
    keywords: ['冲动', '愚蠢', '冒失']
  },
  element: '风',
  zodiac: '天王星',
  symbolism: '象征无限可能和勇敢踏出第一步'
})
</script>
```

### 逆位显示

```vue
<CardDetail
  :card="cardData"
  :isReversed="true"
  :visible="showDetail"
  @close="showDetail = false"
/>
```

### 与 TarotCard 组件配合使用

```vue
<template>
  <div>
    <!-- 点击卡牌显示详情 -->
    <TarotCard
      :card="cardData"
      :isFlipped="true"
      @click="showDetail = true"
    />

    <!-- 详情弹窗 -->
    <CardDetail
      :card="cardData"
      :isReversed="cardData.isReversed"
      :visible="showDetail"
      @close="showDetail = false"
    />
  </div>
</template>
```

## UI 规范

组件严格遵循项目 UI 风格指南：

### 配色
- 遮罩：`rgba(0, 0, 0, 0.7)`
- 弹窗背景：`linear-gradient(135deg, rgba(45, 27, 78, 0.95), rgba(26, 10, 46, 0.95))`
- 边框：`1px solid rgba(212, 175, 55, 0.3)`
- 金色强调：`#d4af37`
- 文字主色：`#ffffff`
- 文字次色：`#b8b8c0`

### 字体
- 标题：`Cinzel` 或 `Noto Serif SC`
- 正文：`Inter` 或 `Noto Sans SC`

### 动画
- 遮罩淡入淡出：300ms
- 弹窗缩放：300ms，带位移效果
- 关闭按钮旋转：hover 时旋转 90 度

### 响应式断点
- 桌面端（>768px）：横向布局，图片左侧，信息右侧
- 平板/手机（<=768px）：纵向布局，图片在上，信息在下
- 小屏手机（<=480px）：进一步压缩间距和字号

## 样式定制

如需定制样式，可以通过以下方式：

### 覆盖 CSS 变量

```css
:root {
  --card-detail-overlay-bg: rgba(0, 0, 0, 0.8);
  --card-detail-border-color: rgba(212, 175, 55, 0.5);
}
```

### 使用 scoped 样式

```vue
<style scoped>
/* 修改关闭按钮颜色 */
:deep(.close-button) {
  color: #ff0000;
}
</style>
```

## 注意事项

1. **Teleport 依赖**：组件使用 `Teleport` 将弹窗渲染到 `body`，确保项目使用 Vue 3.x+
2. **图片资源**：`image_url` 需要指向有效的图片路径
3. **可选字段**：`element`、`zodiac`、`symbolism` 为可选字段，不存在时不会显示对应区域
4. **键盘无障碍**：建议在使用时添加 ESC 键关闭功能
5. **阻止滚动**：弹窗打开时可能需要禁止 body 滚动

## 完整示例

参考 `CardDetail.example.vue` 文件查看完整的使用示例。

## 浏览器兼容性

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

主要依赖：
- CSS `backdrop-filter`（部分旧浏览器不支持）
- CSS Grid 和 Flexbox
- Vue 3 Teleport

## 更新日志

### v1.0.0 (2025-12-15)
- 初始版本
- 实现基础弹窗功能
- 支持正位/逆位显示
- 响应式适配
- 过渡动画
