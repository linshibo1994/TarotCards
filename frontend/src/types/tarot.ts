export interface TarotCard {
  id: number;
  name: string;
  nameEn: string;
  image: string;
  description?: string;
  meaningUp?: string; // 正位释义
  meaningRev?: string; // 逆位释义
  positionMeaning?: string; // 牌位含义
  isReversed?: boolean; // 是否逆位
}

export interface SpreadPosition {
  id: number;
  name: string;
  description: string;
  x: number; // 相对坐标 x (0-100)
  y: number; // 相对坐标 y (0-100)
}

export interface Spread {
  id: string;
  apiId?: number;         // 后端牌阵 ID
  apiName?: string;       // 后端牌阵标识
  displayName?: string;   // 展示名称（兼容后端 display_name）
  name: string;
  description: string;
  cardCount: number;
  positions: SpreadPosition[];
}

export interface ReadingResult {
  id: string;
  date: Date;
  spreadId: string;
  question: string;
  cards: TarotCard[];
  aiInterpretation: string;
  interpretationDetail?: {
    summary?: string;
    card_readings?: { position: number; reading: string }[];
    advice?: string;
    is_fallback?: boolean;
  };
}

export type ReadingPhase = 'intro' | 'shuffle' | 'draw' | 'reveal' | 'interpreting' | 'completed';
