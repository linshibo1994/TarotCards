# AIInterpretation 组件使用文档

## 组件概述

`AIInterpretation.vue` 是塔罗牌 AI 解读内容的展示组件,支持流式显示、区块折叠/展开、加载状态等功能。

## 功能特性

- ✅ 流式显示(打字机效果)
- ✅ 分区显示:综合解读、卡牌解读、建议指引
- ✅ 折叠/展开功能
- ✅ 加载状态脉冲动画
- ✅ 完全符合 UI 风格指南
- ✅ 响应式设计
- ✅ 内存泄漏防护

## Props 定义

```typescript
interface Props {
  // 解读内容对象
  interpretation?: Interpretation
  // 是否加载中
  isLoading?: boolean
  // 是否流式显示
  isStreaming?: boolean
}

interface Interpretation {
  // 综合解读
  summary: string
  // 每张牌的解读
  card_readings: CardReading[]
  // 建议指引
  advice: string
}

interface CardReading {
  // 位置编号
  position: number
  // 解读内容
  reading: string
}
```

## 基本使用

```vue
<template>
  <AIInterpretation
    :interpretation="interpretation"
    :is-loading="isLoading"
    :is-streaming="isStreaming"
  />
</template>

<script setup lang="ts">
import { ref } from 'vue'
import AIInterpretation from '@/components/tarot/AIInterpretation.vue'

const interpretation = ref({
  summary: '您的事业正处于上升期...',
  card_readings: [
    {
      position: 1,
      reading: '愚者牌出现在过去位置...'
    },
    {
      position: 2,
      reading: '战车牌在现在位置...'
    }
  ],
  advice: '建议您保持当前的积极态度...'
})

const isLoading = ref(false)
const isStreaming = ref(true)
</script>
```

## 使用场景

### 场景 1: 加载状态

```vue
<template>
  <AIInterpretation :is-loading="true" />
</template>
```

显示加载动画,用于 API 请求期间。

### 场景 2: 直接显示

```vue
<template>
  <AIInterpretation
    :interpretation="interpretation"
    :is-streaming="false"
  />
</template>
```

立即显示所有内容,无打字机效果。

### 场景 3: 流式显示

```vue
<template>
  <AIInterpretation
    :interpretation="interpretation"
    :is-streaming="true"
  />
</template>
```

逐字显示内容,增强仪式感。

### 场景 4: 空状态

```vue
<template>
  <AIInterpretation />
</template>
```

显示"暂无解读内容"提示。

## 与 API 集成

```typescript
import { ref } from 'vue'
import { createReading } from '@/api/readings'

const interpretation = ref(null)
const isLoading = ref(false)
const isStreaming = ref(false)

// 创建占卜
async function startReading(spreadId: number, question: string) {
  isLoading.value = true

  try {
    const response = await createReading({
      spread_id: spreadId,
      question: question
    })

    // API 返回后开始流式显示
    isLoading.value = false
    isStreaming.value = true
    interpretation.value = response.data.interpretation

  } catch (error) {
    console.error('占卜失败:', error)
    isLoading.value = false
  }
}
```

## API 响应格式

根据 `requirements.md`,后端 API 返回的解读格式:

```json
{
  "code": 0,
  "data": {
    "interpretation": {
      "summary": "综合解读内容...",
      "card_readings": [
        {
          "position": 1,
          "reading": "位置1的解读..."
        },
        {
          "position": 2,
          "reading": "位置2的解读..."
        }
      ],
      "advice": "建议指引内容..."
    }
  }
}
```

## 样式定制

组件已完全符合 UI 风格指南,使用了:

- 背景: `rgba(45, 27, 78, 0.8)`
- 边框: `1px solid rgba(212, 175, 55, 0.2)`
- 圆角: `16px`
- 毛玻璃: `backdrop-filter: blur(10px)`
- 标题字体: `Cinzel`
- 正文字体: `Inter`

如需调整样式,可通过父组件的 CSS 变量覆盖:

```css
.custom-interpretation {
  --gold-primary: #your-color;
  --text-primary: #your-color;
}
```

## 性能考虑

1. **内存泄漏防护**: 组件销毁时自动清理所有计时器
2. **打字机速度**:
   - 综合解读: 30ms/字符
   - 卡牌解读: 20ms/字符
   - 建议指引: 30ms/字符
3. **响应式优化**: 移动端字体和间距自动调整

## 测试示例

查看 `AIInterpretation.example.vue` 获取完整的测试用例。

## 注意事项

1. 组件不包含 emoji,符合代码规范
2. 所有注释使用中文
3. 流式显示过程中切换 prop 会自动重置
4. 支持任意数量的卡牌解读(动态生成)
5. 所有区块默认展开,用户可手动折叠

## 浏览器兼容性

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

需要 `backdrop-filter` 支持,旧版浏览器会降级为纯色背景。

## 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| 1.1.0 | 2025-12-15 | 优化流式显示逻辑,添加内存泄漏防护 |
| 1.0.0 | 2025-12-15 | 初始版本 |
