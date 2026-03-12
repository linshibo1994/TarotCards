# ShareResult 组件 - 快速开始

## 1. 安装依赖（必须）

```bash
# 运行自动安装脚本（推荐）
cd frontend
./install-share-result-deps.sh

# 或手动安装
npm install html2canvas
```

## 2. 导入组件

```vue
<script setup lang="ts">
import ShareResult from '@/components/tarot/ShareResult.vue'
</script>
```

## 3. 使用组件

```vue
<template>
  <ShareResult
    :cards="cards"
    :interpretation="interpretation"
    :spread-name="spreadName"
    @share="onShare"
    @download="onDownload"
  />
</template>

<script setup lang="ts">
const cards = [
  {
    id: '1',
    name: '愚者',
    imageUrl: '/images/cards/fool.jpg',
    isReversed: false
  }
]

const interpretation = '你的解读文本...'
const spreadName = '单牌阵'

const onShare = () => console.log('分享成功')
const onDownload = () => console.log('下载完成')
</script>
```

## 4. Props 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `cards` | `Card[]` | ✅ | 卡牌数组 |
| `interpretation` | `string` | ✅ | 解读文本 |
| `spreadName` | `string` | ✅ | 牌阵名称 |
| `divinationId` | `string` | ❌ | 占卜ID（用于分享链接） |

## 5. Card 类型

```typescript
interface Card {
  id: string
  name: string
  imageUrl: string
  isReversed?: boolean
}
```

## 6. 事件

- `@share` - 分享链接复制成功
- `@download` - 图片下载完成

## 7. 特性

- ✅ 支持 1-10 张卡牌智能布局
- ✅ 生成 1080x1920 高清图片
- ✅ 支持逆位卡牌显示
- ✅ 响应式设计（移动端+桌面端）
- ✅ 无障碍支持
- ✅ 严格遵循 UI 风格指南

## 8. 浏览器要求

- Chrome 66+
- Firefox 63+
- Safari 13.1+
- Edge 79+

## 需要帮助？

查看完整文档：`ShareResult.README.md`
