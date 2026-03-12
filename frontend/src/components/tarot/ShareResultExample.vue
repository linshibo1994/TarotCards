<template>
  <div class="share-result-example">
    <h1>ShareResult 组件使用示例</h1>

    <ShareResult
      :cards="mockCards"
      :interpretation="mockInterpretation"
      :spread-name="mockSpreadName"
      :divination-id="mockDivinationId"
      @share="handleShare"
      @download="handleDownload"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import ShareResult from './ShareResult.vue'

// 模拟数据
const mockCards = ref([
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

const mockInterpretation = ref(
  '你正处于一个新的开始阶段，充满无限可能。魔术师提醒你拥有实现目标所需的所有资源和能力。' +
  '女祭司逆位暗示你可能需要更多倾听内心的声音，不要被外界的噪音所干扰。' +
  '整体来看，这是一个充满机遇的时期，但需要保持警觉和内省。'
)

const mockSpreadName = ref('三牌阵')
const mockDivinationId = ref('divination-123456')

// 事件处理
const handleShare = () => {
  console.log('分享完成')
}

const handleDownload = () => {
  console.log('下载完成')
}
</script>

<style scoped>
.share-result-example {
  min-height: 100vh;
  padding: var(--space-8);
  background: radial-gradient(
    ellipse at center,
    #2d1b4e 0%,
    #1a0a2e 70%,
    #0a0014 100%
  );
}

h1 {
  color: var(--gold-primary, #d4af37);
  font-family: 'Cinzel', serif;
  text-align: center;
  margin-bottom: var(--space-8);
}
</style>
