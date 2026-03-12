// 塔罗牌
export interface TarotCard {
  id: number
  code: string
  name_cn: string
  name_en: string
  arcana_type: 'major' | 'minor'
  suit: 'wands' | 'cups' | 'swords' | 'pentacles' | null
  number: number
  upright_meaning: CardMeaning
  reversed_meaning: CardMeaning
  element: string | null
  zodiac: string | null
  symbolism: string | null
  image_url: string | null
}

export interface CardMeaning {
  general: string
  love: string
  career: string
  keywords: string[]
}

// 牌阵
export interface Spread {
  id: number
  name: string
  display_name: string
  card_count: number
  positions: SpreadPosition[]
  description: string
  difficulty: 'easy' | 'intermediate' | 'advanced'
  best_for: string[]
}

export interface SpreadPosition {
  position: number
  meaning: string
  description: string
}

// 抽取的牌
export interface DrawnCard {
  position: number
  position_meaning: string
  card: TarotCard
  is_reversed: boolean
}

// 占卜结果
export interface Reading {
  id: string
  spread: Spread
  question: string | null
  cards: DrawnCard[]
  interpretation: Interpretation
  created_at: string
}

export interface Interpretation {
  summary: string
  card_readings: CardReading[]
  advice: string
}

export interface CardReading {
  position: number
  reading: string
}

// API 响应
export interface APIResponse<T> {
  code: number
  data: T
  message: string
}

// 动画相关类型
export interface AnimationTarget {
  x: number
  y: number
}

export interface DrawAnimationCard {
  id: number
  code: string
  name_cn: string
  image_url: string
}
