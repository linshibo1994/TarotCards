# ShareResult 组件 - 项目集成指南

## 文件清单

以下文件已成功创建：

| 文件 | 大小 | 说明 |
|------|------|------|
| `ShareResult.vue` | 13KB | 主组件文件 |
| `ShareResult.types.ts` | 2.8KB | TypeScript 类型定义 |
| `ShareResult.README.md` | 5.3KB | 完整文档 |
| `ShareResult.QUICKSTART.md` | 1.7KB | 快速开始指南 |
| `ShareResult.test.ts` | 7.0KB | 单元测试文件 |
| `ShareResultExample.vue` | 1.7KB | 使用示例 |
| `install-share-result-deps.sh` | 1.7KB | 依赖安装脚本 |

**总计：7 个文件，33.2KB**

---

## 快速集成步骤

### 第一步：安装依赖

```bash
cd /Users/linshibo/GithubProject/TarotCards/frontend

# 方法 1：运行自动安装脚本（推荐）
./install-share-result-deps.sh

# 方法 2：手动安装
npm install html2canvas
# 或
pnpm add html2canvas
```

### 第二步：导入组件

在你的 Vue 文件中导入：

```vue
<script setup lang="ts">
import ShareResult from '@/components/tarot/ShareResult.vue'
import type { TarotCard } from '@/components/tarot/ShareResult.types'
</script>
```

### 第三步：使用组件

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
```

---

## 典型使用场景

### 场景 1：占卜结果页

在占卜结果页面中集成分享功能：

```vue
<!-- src/views/DivinationResult.vue -->
<template>
  <div class="result-page">
    <!-- 占卜结果展示 -->
    <div class="result-content">
      <!-- ...其他内容... -->
    </div>

    <!-- 分享组件 -->
    <ShareResult
      :cards="divinationResult.cards"
      :interpretation="divinationResult.interpretation"
      :spread-name="divinationResult.spreadName"
      :divination-id="divinationResult.id"
      @share="trackShare"
      @download="trackDownload"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import ShareResult from '@/components/tarot/ShareResult.vue'

const route = useRoute()
const divinationResult = ref(null)

onMounted(async () => {
  // 加载占卜结果
  const id = route.params.id
  divinationResult.value = await fetchDivinationResult(id)
})

const trackShare = () => {
  // 追踪分享事件（用于数据分析）
  console.log('用户分享了占卜结果')
}

const trackDownload = () => {
  // 追踪下载事件
  console.log('用户下载了占卜图片')
}
</script>
```

### 场景 2：占卜历史页

在历史记录中添加快速分享：

```vue
<template>
  <div class="history-item" v-for="record in history" :key="record.id">
    <!-- 历史记录内容 -->
    <div class="record-info">{{ record.date }}</div>

    <!-- 分享按钮 -->
    <button @click="openShareDialog(record)">分享</button>
  </div>

  <!-- 分享对话框 -->
  <Dialog v-model="showShareDialog">
    <ShareResult
      v-if="selectedRecord"
      :cards="selectedRecord.cards"
      :interpretation="selectedRecord.interpretation"
      :spread-name="selectedRecord.spreadName"
      :divination-id="selectedRecord.id"
    />
  </Dialog>
</template>
```

### 场景 3：社交媒体分享

结合社交媒体 API：

```typescript
const handleShare = async () => {
  // 生成图片
  const imageBlob = await generateShareImage()

  // 分享到社交媒体
  if (navigator.share) {
    await navigator.share({
      title: '我的塔罗占卜结果',
      text: interpretation,
      files: [new File([imageBlob], 'tarot.png', { type: 'image/png' })]
    })
  }
}
```

---

## 自定义配置

### 修改图片尺寸

在 `ShareResult.vue` 中修改：

```typescript
const canvas = await html2canvas(shareCardRef.value, {
  scale: 2,
  width: 1080,   // 修改为你需要的宽度
  height: 1920,  // 修改为你需要的高度
})
```

### 自定义样式

覆盖 CSS 变量：

```vue
<style>
.share-result {
  --gold-primary: #your-color;
  --mystical-dark: #your-background;
}
</style>
```

### 添加自定义水印

修改 `ShareResult.vue` 模板：

```vue
<div class="watermark">
  <img src="/your-logo.png" alt="Logo" />
  <span>你的品牌名称</span>
</div>
```

---

## 性能优化建议

### 1. 图片预加载

在使用组件前预加载卡牌图片：

```typescript
const preloadImages = async (cards: TarotCard[]) => {
  const promises = cards.map(card => {
    return new Promise((resolve, reject) => {
      const img = new Image()
      img.onload = resolve
      img.onerror = reject
      img.src = card.imageUrl
    })
  })

  await Promise.all(promises)
}
```

### 2. 懒加载组件

使用动态导入减少初始包体积：

```typescript
const ShareResult = defineAsyncComponent(() =>
  import('@/components/tarot/ShareResult.vue')
)
```

### 3. 图片压缩

生成图片后进行压缩：

```typescript
canvas.toBlob((blob) => {
  // 使用压缩工具库
  compressImage(blob, { quality: 0.8 })
}, 'image/jpeg', 0.8) // JPEG 格式，80% 质量
```

---

## 故障排查

### 问题：图片生成失败

**原因**：html2canvas 未安装

**解决**：
```bash
npm install html2canvas
```

### 问题：图片中的卡牌不显示

**原因**：跨域问题

**解决**：
1. 确保图片服务器配置了 CORS 头部
2. 或将图片存储到同域名下

### 问题：复制链接失败

**原因**：浏览器不支持 Clipboard API

**解决**：
1. 确保在 HTTPS 环境下（本地开发除外）
2. 提供降级方案（手动复制）

### 问题：移动端显示异常

**原因**：视口配置问题

**解决**：
在 `index.html` 中添加：
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

---

## 数据分析集成

### 追踪分享事件

```typescript
const handleShare = () => {
  // Google Analytics
  gtag('event', 'share', {
    method: 'link',
    content_type: 'tarot_reading',
    item_id: divinationId
  })

  // 或自定义分析
  analytics.track('Tarot Reading Shared', {
    divination_id: divinationId,
    spread_name: spreadName,
    card_count: cards.length
  })
}
```

### 追踪下载事件

```typescript
const handleDownload = () => {
  analytics.track('Tarot Reading Downloaded', {
    divination_id: divinationId,
    image_format: 'png',
    image_size: '1080x1920'
  })
}
```

---

## 测试

### 运行单元测试

```bash
# 使用 Vitest
npm run test

# 运行特定测试文件
npm run test ShareResult.test.ts

# 生成覆盖率报告
npm run test:coverage
```

### 手动测试清单

- [ ] 测试 1-10 张卡牌的显示
- [ ] 测试逆位卡牌显示
- [ ] 测试长文本截断
- [ ] 测试分享链接复制
- [ ] 测试图片下载
- [ ] 测试移动端响应式
- [ ] 测试无障碍功能
- [ ] 测试错误处理

---

## 生产环境检查清单

部署前确认：

- [ ] html2canvas 已添加到 dependencies
- [ ] 图片 URL 使用 CDN 或绝对路径
- [ ] CORS 配置正确
- [ ] HTTPS 已启用（用于 Clipboard API）
- [ ] 图片加载错误处理完善
- [ ] 添加了数据分析追踪
- [ ] 移动端测试通过
- [ ] 跨浏览器测试通过
- [ ] 性能测试通过（Lighthouse）
- [ ] 无障碍测试通过（axe-core）

---

## 联系与支持

- **完整文档**：`ShareResult.README.md`
- **快速开始**：`ShareResult.QUICKSTART.md`
- **类型定义**：`ShareResult.types.ts`
- **使用示例**：`ShareResultExample.vue`
- **测试文件**：`ShareResult.test.ts`

---

## 更新日志

### v1.0.0 (2025-12-15)

✨ **新功能**
- 支持 1-10 张卡牌智能布局
- 生成 1080x1920 高清分享图片
- 支持逆位卡牌显示
- 复制分享链接功能
- 图片下载功能

🎨 **设计**
- 严格遵循 UI 风格指南
- 响应式设计（移动端+桌面端）
- 无障碍支持
- 流畅的动画效果

📦 **技术**
- Vue 3 Composition API
- TypeScript 完整类型支持
- html2canvas 图片生成
- 完善的错误处理

📚 **文档**
- 完整的使用文档
- 快速开始指南
- TypeScript 类型定义
- 单元测试示例

---

**祝你使用愉快！**
