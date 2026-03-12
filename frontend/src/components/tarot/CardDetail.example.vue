<template>
  <div class="example-container">
    <!-- 触发按钮 -->
    <button @click="showDetail = true" class="example-button">
      查看牌义详情
    </button>

    <!-- CardDetail 组件使用示例 -->
    <CardDetail
      :card="exampleCard"
      :isReversed="false"
      :visible="showDetail"
      @close="showDetail = false"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import CardDetail from './CardDetail.vue'

// 控制弹窗显示/隐藏
const showDetail = ref(false)

// 示例塔罗牌数据
const exampleCard = ref({
  id: 1,
  name_cn: '愚者',
  name_en: 'The Fool',
  image_url: '/images/cards/major_00.jpg',
  upright_meaning: {
    general: '新的开始和冒险。愚者代表着无限的可能性和勇敢踏出第一步的勇气。',
    love: '新的感情关系即将开始，充满期待和纯真的爱情。',
    career: '新的工作机会或职业转变，需要勇气去尝试。',
    keywords: ['纯真', '信任', '自由', '新开始', '冒险']
  },
  reversed_meaning: {
    general: '鲁莽和缺乏思考。可能表示过于冲动或没有做好充分准备。',
    love: '感情的不稳定，缺乏承诺或过于理想化。',
    career: '职业的混乱，缺乏明确的方向或目标。',
    keywords: ['冲动', '愚蠢', '冒失', '缺乏计划', '不稳定']
  },
  element: '风',
  zodiac: '天王星',
  symbolism: '愚者站在悬崖边缘，象征着勇敢地迈向未知。白色的玫瑰代表纯真，背包代表经验的积累，小狗代表本能的警告。'
})
</script>

<style scoped>
.example-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: linear-gradient(
    135deg,
    #1a0a2e 0%,
    #2d1b4e 100%
  );
}

.example-button {
  padding: 1rem 2rem;
  font-size: 1rem;
  font-weight: 600;
  color: #1a0a2e;
  background: linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%);
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

.example-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.5),
              0 0 40px rgba(212, 175, 55, 0.3);
}
</style>
