/**
 * ShareResult 组件类型定义
 *
 * 用于提供完整的 TypeScript 类型支持
 */

/**
 * 塔罗卡牌数据接口
 */
export interface TarotCard {
  /** 卡牌唯一标识符 */
  id: string

  /** 卡牌名称（中文） */
  name: string

  /** 卡牌图片URL（建议使用绝对路径或CDN链接） */
  imageUrl: string

  /** 是否为逆位（默认为false） */
  isReversed?: boolean
}

/**
 * ShareResult 组件 Props 接口
 */
export interface ShareResultProps {
  /** 抽到的卡牌数组（支持1-10张） */
  cards: TarotCard[]

  /** 解读摘要文本（超过200字将自动截断） */
  interpretation: string

  /** 牌阵名称（如：三牌阵、凯尔特十字等） */
  spreadName: string

  /** 占卜ID，用于生成分享链接（可选） */
  divinationId?: string
}

/**
 * ShareResult 组件事件接口
 */
export interface ShareResultEmits {
  /** 分享链接复制成功时触发 */
  share: () => void

  /** 图片下载完成时触发 */
  download: () => void
}

/**
 * 卡牌布局类型
 */
export type CardLayoutType =
  | 'layout-single'    // 单张卡牌
  | 'layout-three'     // 三张卡牌横排
  | 'layout-row'       // 4-5张横排
  | 'layout-grid'      // 6-9张网格
  | 'layout-celtic'    // 10张凯尔特十字

/**
 * 消息类型
 */
export type MessageType = 'success' | 'error' | ''

/**
 * 图片生成配置
 */
export interface ImageGenerationConfig {
  /** 缩放比例（提高清晰度） */
  scale: number

  /** 背景色 */
  backgroundColor: string

  /** 图片宽度 */
  width: number

  /** 图片高度 */
  height: number

  /** 是否允许跨域 */
  useCORS: boolean

  /** 是否允许污染画布 */
  allowTaint: boolean
}

/**
 * 默认图片生成配置
 */
export const DEFAULT_IMAGE_CONFIG: ImageGenerationConfig = {
  scale: 2,
  backgroundColor: '#1a0a2e',
  width: 1080,
  height: 1920,
  useCORS: true,
  allowTaint: true,
}

/**
 * 工具函数：验证卡牌数据
 */
export function validateCards(cards: TarotCard[]): boolean {
  if (!Array.isArray(cards) || cards.length === 0 || cards.length > 10) {
    console.error('卡牌数量必须在 1-10 之间')
    return false
  }

  for (const card of cards) {
    if (!card.id || !card.name || !card.imageUrl) {
      console.error('卡牌数据不完整', card)
      return false
    }
  }

  return true
}

/**
 * 工具函数：生成分享链接
 */
export function generateShareUrl(divinationId?: string): string {
  if (divinationId) {
    return `${window.location.origin}/result/${divinationId}`
  }
  return window.location.href
}

/**
 * 工具函数：截断文本
 */
export function truncateText(text: string, maxLength: number = 200): string {
  if (text.length <= maxLength) {
    return text
  }
  return text.slice(0, maxLength - 3) + '...'
}
