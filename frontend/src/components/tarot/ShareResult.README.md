# ShareResult 组件使用文档

## 概述

ShareResult 是一个用于生成和分享塔罗占卜结果的 Vue 3 组件。它可以将占卜结果生成为精美的图片并支持下载和分享链接。

## 安装依赖

在使用此组件前，需要先安装 `html2canvas` 依赖：

```bash
# 使用 npm
npm install html2canvas

# 或使用 pnpm
pnpm add html2canvas

# 或使用 yarn
yarn add html2canvas
```

## Props 属性

| 属性名 | 类型 | 必填 | 默认值 | 说明 |
|--------|------|------|--------|------|
| `cards` | `Array<Card>` | 是 | `[]` | 抽到的牌数据数组 |
| `interpretation` | `string` | 是 | `''` | 解读摘要文本（超过200字自动截断） |
| `spreadName` | `string` | 是 | `'塔罗占卜'` | 牌阵名称 |
| `divinationId` | `string` | 否 | `''` | 占卜ID，用于生成分享链接 |

### Card 类型定义

```typescript
interface Card {
  id: string          // 卡牌唯一标识
  name: string        // 卡牌名称（中文）
  imageUrl: string    // 卡牌图片URL
  isReversed?: boolean // 是否逆位（可选）
}
```

## Events 事件

| 事件名 | 参数 | 说明 |
|--------|------|------|
| `share` | 无 | 分享链接复制成功后触发 |
| `download` | 无 | 图片下载完成后触发 |

## 基础使用

```vue
<template>
  <ShareResult
    :cards="cards"
    :interpretation="interpretation"
    :spread-name="spreadName"
    :divination-id="divinationId"
    @share="handleShare"
    @download="handleDownload"
  />
</template>

<script setup lang="ts">
import { ref } from 'vue'
import ShareResult from '@/components/tarot/ShareResult.vue'

const cards = ref([
  {
    id: '1',
    name: '愚者',
    imageUrl: '/images/cards/fool.jpg',
    isReversed: false
  },
  {
    id: '2',
    name: '魔术师',
    imageUrl: '/images/cards/magician.jpg',
    isReversed: false
  },
  {
    id: '3',
    name: '女祭司',
    imageUrl: '/images/cards/high-priestess.jpg',
    isReversed: true
  }
])

const interpretation = ref('你正处于一个新的开始阶段...')
const spreadName = ref('三牌阵')
const divinationId = ref('divination-123456')

const handleShare = () => {
  console.log('分享完成')
  // 这里可以添加分享成功后的业务逻辑
}

const handleDownload = () => {
  console.log('下载完成')
  // 这里可以添加下载完成后的业务逻辑
}
</script>
```

## 功能特性

### 1. 智能卡牌布局

组件会根据卡牌数量自动选择最佳布局：

- **1张牌**：居中单张显示（200x326px）
- **3张牌**：横排均匀分布（128x208px）
- **4-5张牌**：横排布局（100x163px）
- **6-9张牌**：3列网格布局
- **10张牌**：凯尔特十字特殊布局

### 2. 图片生成

- 生成尺寸：1080x1920px（竖屏 9:16 比例）
- 高清输出：2倍缩放提高清晰度
- 自动包含：牌阵名称、卡牌展示、解读摘要、网站水印

### 3. 分享功能

- **复制链接**：自动生成分享链接并复制到剪贴板
  - 如果提供了 `divinationId`，链接格式为：`{origin}/result/{divinationId}`
  - 否则使用当前页面URL
- **下载图片**：将分享卡片生成为 PNG 图片并下载到本地

### 4. 用户体验

- 加载状态：下载时显示"生成中..."
- 提示消息：操作成功/失败时显示友好提示（3秒自动消失）
- 响应式设计：自适应移动端和桌面端
- 无障碍支持：按钮包含 `aria-label` 属性

## 样式定制

组件使用了 UI 风格指南中定义的设计系统变量，你可以通过覆盖以下 CSS 变量来定制样式：

```css
:root {
  /* 颜色 */
  --gold-primary: #d4af37;
  --gold-light: #f4e4bc;
  --gold-dark: #b8860b;
  --text-primary: #ffffff;
  --text-secondary: #b8b8c0;

  /* 间距 */
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;
  --space-8: 48px;
}
```

## 注意事项

1. **图片跨域问题**：如果卡牌图片来自第三方域名，需要确保服务器配置了 CORS 头部
2. **图片加载**：建议在调用组件前预加载所有卡牌图片，避免生成时图片未加载完成
3. **移动端适配**：在移动端建议使用全屏模式以获得最佳体验
4. **浏览器兼容性**：需要支持 `navigator.clipboard` API 和 `canvas.toBlob()` 方法

## 浏览器兼容性

| 特性 | Chrome | Firefox | Safari | Edge |
|------|--------|---------|--------|------|
| html2canvas | ✅ 60+ | ✅ 55+ | ✅ 12+ | ✅ 79+ |
| Clipboard API | ✅ 66+ | ✅ 63+ | ✅ 13.1+ | ✅ 79+ |
| Canvas toBlob | ✅ 50+ | ✅ 19+ | ✅ 11+ | ✅ 79+ |

## 故障排查

### 问题 1：图片生成失败

**解决方案**：
1. 检查是否安装了 `html2canvas` 依赖
2. 确保卡牌图片 URL 有效且可访问
3. 检查控制台错误信息

### 问题 2：复制链接失败

**解决方案**：
1. 确保浏览器支持 Clipboard API
2. 检查是否在 HTTPS 环境下（本地开发除外）
3. 对于不支持的浏览器，会显示错误提示

### 问题 3：图片显示不全

**解决方案**：
1. 检查卡牌数量是否超过预期
2. 调整 `aspect-ratio` 或卡牌大小
3. 查看浏览器控制台的布局警告

## 完整示例

查看 `ShareResultExample.vue` 文件获取完整的可运行示例。

## 更新日志

- **v1.0.0** (2025-12-15)
  - 初始版本发布
  - 支持 1-10 张卡牌的智能布局
  - 支持图片下载和链接分享
  - 完整的 TypeScript 类型支持
  - 响应式设计和无障碍支持
