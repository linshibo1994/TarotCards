<template>
  <!-- 使用 Teleport 将弹窗渲染到 body -->
  <Teleport to="body">
    <Transition name="modal-fade">
      <div
        v-if="visible"
        class="modal-overlay"
        @click="handleOverlayClick"
      >
        <Transition name="modal-scale">
          <div
            v-if="visible"
            class="modal-container"
            @click.stop
          >
            <!-- 关闭按钮 -->
            <button
              class="close-button"
              @click="handleClose"
              aria-label="关闭"
            >
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-6 h-6">
                <line x1="18" y1="6" x2="6" y2="18"></line>
                <line x1="6" y1="6" x2="18" y2="18"></line>
              </svg>
            </button>

            <!-- 内容区域 -->
            <div class="modal-content">
              <!-- 左侧：牌面大图 -->
              <div class="card-image-section">
                <div
                  class="card-display"
                  :class="{ 'reversed': isReversed }"
                >
                  <img
                    v-if="card?.image_url"
                    :src="card.image_url"
                    :alt="card.name_cn"
                    class="card-img"
                  />
                  <div v-else class="card-placeholder">
                    <span>{{ card?.name_cn }}</span>
                  </div>
                </div>
              </div>

              <!-- 右侧：详细信息 -->
              <div class="card-info-section">
                <!-- 标题区域 -->
                <div class="card-header">
                  <h2 class="card-title-cn">{{ card?.name_cn }}</h2>
                  <p class="card-title-en">{{ card?.name_en }}</p>

                  <!-- 正位/逆位标识 -->
                  <div class="orientation-badge" :class="isReversed ? 'reversed' : 'upright'">
                    {{ isReversed ? '逆位' : '正位' }}
                  </div>
                </div>

                <!-- 元素和星座信息 -->
                <div v-if="card?.element || card?.zodiac" class="attributes-section">
                  <div v-if="card.element" class="attribute-item">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="attribute-icon">
                      <path d="M12 3l-1.912 5.813a2 2 0 01-1.275 1.275L3 12l5.813 1.912a2 2 0 011.275 1.275L12 21l1.912-5.813a2 2 0 011.275-1.275L21 12l-5.813-1.912a2 2 0 01-1.275-1.275L12 3z"></path>
                    </svg>
                    <span class="attribute-label">元素：</span>
                    <span class="attribute-value">{{ card.element }}</span>
                  </div>
                  <div v-if="card.zodiac" class="attribute-item">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="attribute-icon">
                      <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon>
                    </svg>
                    <span class="attribute-label">星座：</span>
                    <span class="attribute-value">{{ card.zodiac }}</span>
                  </div>
                </div>

                <!-- 当前位置含义 -->
                <div class="meaning-section">
                  <h3 class="section-title">
                    {{ isReversed ? '逆位含义' : '正位含义' }}
                  </h3>
                  <div class="meaning-content">
                    <!-- 关键词标签 -->
                    <div v-if="currentMeaning.keywords" class="keywords-tags">
                      <span
                        v-for="(keyword, index) in currentMeaning.keywords"
                        :key="index"
                        class="keyword-tag"
                      >
                        {{ keyword }}
                      </span>
                    </div>

                    <!-- 具体含义 -->
                    <div class="meanings-list">
                      <div v-if="currentMeaning.general" class="meaning-item">
                        <h4 class="meaning-subtitle">综合</h4>
                        <p class="meaning-text">{{ currentMeaning.general }}</p>
                      </div>
                      <div v-if="currentMeaning.love" class="meaning-item">
                        <h4 class="meaning-subtitle">爱情</h4>
                        <p class="meaning-text">{{ currentMeaning.love }}</p>
                      </div>
                      <div v-if="currentMeaning.career" class="meaning-item">
                        <h4 class="meaning-subtitle">事业</h4>
                        <p class="meaning-text">{{ currentMeaning.career }}</p>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- 象征意义 -->
                <div v-if="card?.symbolism" class="symbolism-section">
                  <h3 class="section-title">象征意义</h3>
                  <p class="symbolism-text">{{ card.symbolism }}</p>
                </div>
              </div>
            </div>
          </div>
        </Transition>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup lang="ts">
import { computed } from 'vue'

// 定义牌义接口
interface CardMeaning {
  general?: string
  love?: string
  career?: string
  keywords?: string[]
}

// 定义塔罗牌接口
interface TarotCard {
  id: number
  name_cn: string
  name_en: string
  image_url?: string
  upright_meaning: CardMeaning
  reversed_meaning: CardMeaning
  element?: string
  zodiac?: string
  symbolism?: string
}

// 定义 Props
const props = withDefaults(defineProps<{
  card: TarotCard | null
  isReversed: boolean
  visible: boolean
}>(), {
  card: null,
  isReversed: false,
  visible: false
})

// 定义 Emits
const emit = defineEmits<{
  close: []
}>()

// 计算当前含义（正位或逆位）
const currentMeaning = computed<CardMeaning>(() => {
  if (!props.card) return {}
  return props.isReversed ? props.card.reversed_meaning : props.card.upright_meaning
})

// 处理遮罩点击
const handleOverlayClick = () => {
  handleClose()
}

// 处理关闭
const handleClose = () => {
  emit('close')
}
</script>

<style scoped>
/* 遮罩层 */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  z-index: 1000;
  overflow-y: auto;
}

/* 弹窗容器 */
.modal-container {
  position: relative;
  max-width: 900px;
  width: 100%;
  max-height: 90vh;
  background: linear-gradient(135deg, rgba(45, 27, 78, 0.95), rgba(26, 10, 46, 0.95));
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 16px;
  backdrop-filter: blur(10px);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.3),
    0 0 40px rgba(212, 175, 55, 0.2);
  overflow: hidden;
}

/* 关闭按钮 */
.close-button {
  position: absolute;
  top: 1rem;
  right: 1rem;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.5);
  color: #d4af37;
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.3s ease;
  z-index: 10;
}

.close-button:hover {
  background: rgba(212, 175, 55, 0.2);
  border-color: #d4af37;
  transform: rotate(90deg);
}

/* 内容区域 */
.modal-content {
  display: flex;
  gap: 2rem;
  padding: 2rem;
  height: 100%;
  overflow-y: auto;
}

/* 左侧：牌面图片 */
.card-image-section {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-display {
  width: 160px;
  height: 260px;
  border-radius: 14px;
  overflow: hidden;
  border: 2px solid #d4af37;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
  transition: transform 0.3s ease;
}

.card-display.reversed {
  transform: rotate(180deg);
}

.card-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.card-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #2d1b4e 0%, #1a0a2e 100%);
  color: #f4e4bc;
  font-size: 1.25rem;
  font-weight: 600;
  text-align: center;
  padding: 1rem;
}

/* 右侧：详细信息 */
.card-info-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  min-width: 0;
}

/* 标题区域 */
.card-header {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.card-title-cn {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 2rem;
  font-weight: 700;
  color: #f4e4bc;
  line-height: 1.2;
}

.card-title-en {
  font-size: 1rem;
  color: #b8b8c0;
  font-style: italic;
  margin-bottom: 0.5rem;
}

.orientation-badge {
  display: inline-flex;
  align-items: center;
  padding: 0.25rem 0.75rem;
  border-radius: 4px;
  font-size: 0.875rem;
  font-weight: 600;
  width: fit-content;
}

.orientation-badge.upright {
  background: rgba(76, 175, 80, 0.2);
  color: #4caf50;
  border: 1px solid rgba(76, 175, 80, 0.3);
}

.orientation-badge.reversed {
  background: rgba(255, 152, 0, 0.2);
  color: #ff9800;
  border: 1px solid rgba(255, 152, 0, 0.3);
}

/* 属性区域 */
.attributes-section {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.attribute-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background: rgba(212, 175, 55, 0.1);
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 8px;
}

.attribute-icon {
  width: 16px;
  height: 16px;
  color: #d4af37;
}

.attribute-label {
  color: #b8b8c0;
  font-size: 0.875rem;
}

.attribute-value {
  color: #ffffff;
  font-weight: 600;
  font-size: 0.875rem;
}

/* 含义区域 */
.meaning-section {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.section-title {
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 1.25rem;
  font-weight: 600;
  color: #d4af37;
  margin: 0;
}

.meaning-content {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

/* 关键词标签 */
.keywords-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.keyword-tag {
  display: inline-block;
  padding: 0.375rem 0.75rem;
  background: linear-gradient(135deg, rgba(212, 175, 55, 0.2), rgba(212, 175, 55, 0.1));
  color: #f4e4bc;
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 20px;
  font-size: 0.875rem;
  font-weight: 500;
  transition: all 0.3s ease;
}

.keyword-tag:hover {
  background: linear-gradient(135deg, rgba(212, 175, 55, 0.3), rgba(212, 175, 55, 0.2));
  transform: translateY(-2px);
}

/* 含义列表 */
.meanings-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.meaning-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.meaning-subtitle {
  font-size: 1rem;
  font-weight: 600;
  color: #70c1b3;
  margin: 0;
}

.meaning-text {
  font-size: 0.938rem;
  color: #b8b8c0;
  line-height: 1.6;
  margin: 0;
}

/* 象征意义区域 */
.symbolism-section {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  padding: 1rem;
  background: rgba(74, 44, 122, 0.3);
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 12px;
}

.symbolism-text {
  font-size: 0.938rem;
  color: #b8b8c0;
  line-height: 1.6;
  margin: 0;
}

/* 过渡动画 */
.modal-fade-enter-active,
.modal-fade-leave-active {
  transition: opacity 0.3s ease;
}

.modal-fade-enter-from,
.modal-fade-leave-to {
  opacity: 0;
}

.modal-scale-enter-active,
.modal-scale-leave-active {
  transition: all 0.3s ease;
}

.modal-scale-enter-from,
.modal-scale-leave-to {
  opacity: 0;
  transform: scale(0.9) translateY(20px);
}

/* 响应式适配 */
@media (max-width: 768px) {
  .modal-content {
    flex-direction: column;
    gap: 1.5rem;
    padding: 1.5rem;
  }

  .card-image-section {
    width: 100%;
    justify-content: center;
  }

  .card-display {
    width: 140px;
    height: 228px;
  }

  .card-title-cn {
    font-size: 1.5rem;
  }

  .close-button {
    width: 36px;
    height: 36px;
    top: 0.75rem;
    right: 0.75rem;
  }
}

@media (max-width: 480px) {
  .modal-container {
    max-height: 95vh;
  }

  .modal-content {
    padding: 1rem;
    gap: 1rem;
  }

  .card-display {
    width: 120px;
    height: 195px;
  }

  .card-title-cn {
    font-size: 1.25rem;
  }

  .section-title {
    font-size: 1rem;
  }

  .keywords-tags {
    gap: 0.375rem;
  }

  .keyword-tag {
    padding: 0.25rem 0.625rem;
    font-size: 0.813rem;
  }
}

/* 滚动条美化 */
.modal-content::-webkit-scrollbar {
  width: 8px;
}

.modal-content::-webkit-scrollbar-track {
  background: rgba(26, 10, 46, 0.5);
  border-radius: 4px;
}

.modal-content::-webkit-scrollbar-thumb {
  background: rgba(212, 175, 55, 0.3);
  border-radius: 4px;
}

.modal-content::-webkit-scrollbar-thumb:hover {
  background: rgba(212, 175, 55, 0.5);
}
</style>
