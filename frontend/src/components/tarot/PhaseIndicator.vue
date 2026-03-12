<template>
  <div class="phase-indicator">
    <!-- 洗牌阶段 -->
    <div class="phase-item">
      <div
        class="phase-circle"
        :class="getCircleClass('shuffle')"
      >
        <!-- 已完成：显示勾选图标 -->
        <svg
          v-if="isCompleted('shuffle')"
          class="check-icon"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="3"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <polyline points="20 6 9 17 4 12"></polyline>
        </svg>
        <!-- 当前/未完成：显示数字 -->
        <span v-else class="phase-number">1</span>
      </div>
      <div class="phase-label">
        <span class="label-zh">洗牌</span>
        <span class="label-en">Shuffle</span>
      </div>
    </div>

    <!-- 连接线 1 -->
    <div
      class="phase-line"
      :class="getLineClass('shuffle')"
    ></div>

    <!-- 抽牌阶段 -->
    <div class="phase-item">
      <div
        class="phase-circle"
        :class="getCircleClass('draw')"
      >
        <!-- 已完成：显示勾选图标 -->
        <svg
          v-if="isCompleted('draw')"
          class="check-icon"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="3"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <polyline points="20 6 9 17 4 12"></polyline>
        </svg>
        <!-- 当前/未完成：显示数字 -->
        <span v-else class="phase-number">2</span>
      </div>
      <div class="phase-label">
        <span class="label-zh">抽牌</span>
        <span class="label-en">Draw</span>
      </div>
    </div>

    <!-- 连接线 2 -->
    <div
      class="phase-line"
      :class="getLineClass('draw')"
    ></div>

    <!-- 翻牌阶段 -->
    <div class="phase-item">
      <div
        class="phase-circle"
        :class="getCircleClass('reveal')"
      >
        <!-- 已完成：显示勾选图标 -->
        <svg
          v-if="isCompleted('reveal')"
          class="check-icon"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="3"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <polyline points="20 6 9 17 4 12"></polyline>
        </svg>
        <!-- 当前/未完成：显示数字 -->
        <span v-else class="phase-number">3</span>
      </div>
      <div class="phase-label">
        <span class="label-zh">翻牌</span>
        <span class="label-en">Reveal</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
// 定义 Props 接口
interface Props {
  currentPhase: 'shuffle' | 'draw' | 'reveal'
  completedPhases?: string[]
}

// 定义 Props
const props = withDefaults(defineProps<Props>(), {
  completedPhases: () => []
})

// 判断是否为当前阶段
const isCurrent = (phase: string): boolean => {
  return props.currentPhase === phase
}

// 判断是否已完成
const isCompleted = (phase: string): boolean => {
  return props.completedPhases.includes(phase)
}

// 判断是否未激活（未到达）
const isInactive = (phase: string): boolean => {
  return !isCurrent(phase) && !isCompleted(phase)
}

// 获取圆圈样式类
const getCircleClass = (phase: string) => {
  return {
    'circle-current': isCurrent(phase),
    'circle-completed': isCompleted(phase),
    'circle-inactive': isInactive(phase)
  }
}

// 获取连接线样式类
const getLineClass = (phase: string) => {
  // 连接线跟随其前一个阶段的状态
  return {
    'line-completed': isCompleted(phase),
    'line-current': isCurrent(phase),
    'line-inactive': isInactive(phase)
  }
}
</script>

<style scoped>
/* 容器样式 */
.phase-indicator {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0;
  padding: 24px;
}

/* 阶段项 */
.phase-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  position: relative;
}

/* 圆圈容器 */
.phase-circle {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  font-size: 18px;
  font-weight: 700;
  transition: all 0.3s cubic-bezier(0.65, 0, 0.35, 1);
  position: relative;
  z-index: 2;
}

/* 未激活状态（灰色） */
.circle-inactive {
  background: rgba(107, 107, 120, 0.3);
  color: #6b6b78;
  border: 2px solid #6b6b78;
}

/* 当前阶段（金色高亮 + 发光） */
.circle-current {
  background: linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%);
  color: #1a0a2e;
  border: 2px solid #d4af37;
  box-shadow:
    0 0 20px rgba(212, 175, 55, 0.5),
    0 0 40px rgba(212, 175, 55, 0.3);
  animation: pulse-glow 2s ease-in-out infinite;
}

/* 已完成状态（金色填充） */
.circle-completed {
  background: #d4af37;
  color: #1a0a2e;
  border: 2px solid #b8860b;
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
}

/* 勾选图标 */
.check-icon {
  width: 24px;
  height: 24px;
  color: #1a0a2e;
}

/* 数字 */
.phase-number {
  line-height: 1;
}

/* 发光动画 */
@keyframes pulse-glow {
  0%, 100% {
    box-shadow:
      0 0 20px rgba(212, 175, 55, 0.3),
      0 0 30px rgba(212, 175, 55, 0.2);
  }
  50% {
    box-shadow:
      0 0 30px rgba(212, 175, 55, 0.6),
      0 0 50px rgba(212, 175, 55, 0.4);
  }
}

/* 连接线 */
.phase-line {
  width: 120px;
  height: 2px;
  position: relative;
  transition: all 0.5s cubic-bezier(0.65, 0, 0.35, 1);
}

/* 未激活连接线（灰色） */
.line-inactive {
  background: linear-gradient(90deg, #6b6b78 0%, #6b6b78 100%);
}

/* 当前连接线（渐变：金色到灰色） */
.line-current {
  background: linear-gradient(90deg, #d4af37 0%, #6b6b78 100%);
}

/* 已完成连接线（金色） */
.line-completed {
  background: linear-gradient(90deg, #d4af37 0%, #b8860b 100%);
}

/* 阶段标签 */
.phase-label {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  font-family: 'Cinzel', 'Noto Serif SC', serif;
  transition: all 0.3s ease;
}

.label-zh {
  font-size: 16px;
  font-weight: 600;
  letter-spacing: 0.05em;
  color: #ffffff;
}

.label-en {
  font-size: 12px;
  font-weight: 400;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: #b8b8c0;
}

/* 当前阶段标签高亮 */
.phase-item:has(.circle-current) .label-zh {
  color: #d4af37;
}

.phase-item:has(.circle-current) .label-en {
  color: #f4e4bc;
}

/* 已完成阶段标签 */
.phase-item:has(.circle-completed) .label-zh {
  color: #f4e4bc;
}

/* 响应式：平板设备 */
@media (max-width: 768px) {
  .phase-indicator {
    padding: 16px;
    gap: 0;
  }

  .phase-circle {
    width: 40px;
    height: 40px;
    font-size: 16px;
  }

  .check-icon {
    width: 20px;
    height: 20px;
  }

  .phase-line {
    width: 80px;
  }

  .label-zh {
    font-size: 14px;
  }

  .label-en {
    font-size: 10px;
  }
}

/* 响应式：移动设备（紧凑横向布局） */
@media (max-width: 640px) {
  .phase-indicator {
    padding: 12px;
  }

  .phase-circle {
    width: 36px;
    height: 36px;
    font-size: 14px;
  }

  .check-icon {
    width: 18px;
    height: 18px;
  }

  .phase-line {
    width: 60px;
  }

  .label-zh {
    font-size: 12px;
  }

  .label-en {
    font-size: 9px;
  }
}

/* 可选：移动设备垂直布局（如果需要） */
@media (max-width: 480px) {
  .phase-indicator {
    flex-direction: column;
    gap: 0;
  }

  .phase-line {
    width: 2px;
    height: 60px;
    background: linear-gradient(180deg, #d4af37 0%, #6b6b78 100%);
  }

  .line-inactive {
    background: linear-gradient(180deg, #6b6b78 0%, #6b6b78 100%);
  }

  .line-current {
    background: linear-gradient(180deg, #d4af37 0%, #6b6b78 100%);
  }

  .line-completed {
    background: linear-gradient(180deg, #d4af37 0%, #b8860b 100%);
  }
}

/* 无障碍：减少动画 */
@media (prefers-reduced-motion: reduce) {
  .phase-circle,
  .phase-line,
  .phase-label {
    transition: none;
  }

  .circle-current {
    animation: none;
  }
}
</style>
