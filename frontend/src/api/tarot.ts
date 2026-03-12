// 后端 API 基础 URL
const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

export interface InterpretationRequest {
  spreadId: number;
  question?: string;
}

export interface BackendCardSimple {
  id: number;
  code: string;
  name_cn: string;
  name_en: string;
  arcana_type: string;
  number: number;
  image_url?: string;
}

export interface BackendDrawnCard {
  position: number;
  position_meaning: string;
  card: BackendCardSimple;
  is_reversed: boolean;
}

export interface BackendInterpretation {
  summary?: string;
  card_readings?: { position: number; reading: string }[];
  advice?: string;
  is_fallback?: boolean;
}

export interface BackendReading {
  id: string;
  spread: { id: number; name: string; display_name: string; card_count: number; positions: any[] };
  question?: string | null;
  cards: BackendDrawnCard[];
  interpretation?: BackendInterpretation;
  created_at: string;
}

export interface InterpretationResponse {
  id: string;
  content: string;
  reading: BackendReading;
}

export interface ConversationMessage {
  role: 'user' | 'assistant';
  content: string;
  timestamp: string;
}

export interface FollowUpResponse {
  reading_id: string;
  question: string;
  answer: string;
  conversation_history: ConversationMessage[];
}

export const tarotApi = {
  /**
   * 获取 AI 解读
   * @param data 请求数据
   * @returns 解读结果
   */
  async getInterpretation(data: InterpretationRequest): Promise<InterpretationResponse> {
    try {
      const response = await fetch(`${API_BASE}/readings`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          spread_id: data.spreadId,
          question: data.question || null
        })
      });

      if (!response.ok) {
        throw new Error(`API 请求失败: ${response.status}`);
      }

      const result = await response.json();
      const reading: BackendReading = result.data;
      const interpretation: BackendInterpretation | undefined = reading.interpretation;
      const content = buildInterpretationContent(interpretation);

      return {
        id: reading.id,
        content,
        reading
      };
    } catch (error) {
      console.error('获取解读失败，使用模拟数据:', error);
      // 降级到模拟数据
      return {
        id: `mock-${Date.now()}`,
        content: `**问题回顾**：${data.question || '（用户未指定问题）'}\n\n**综合解读**：\n这是一段模拟的 AI 解读文本，后端暂不可用。\n\n**指引建议**：\n建议您保持开放的心态，聆听内心的声音。`,
        reading: {
          id: `mock-${Date.now()}`,
          spread: { id: data.spreadId, name: 'single', display_name: '单张牌', card_count: 1, positions: [] },
          question: data.question,
          cards: [],
          interpretation: undefined,
          created_at: new Date().toISOString()
        }
      };
    }
  },

  /**
   * 发送追问
   * @param readingId 占卜记录 ID
   * @param question 追问内容
   * @returns 追问响应
   */
  async sendFollowUp(readingId: string, question: string): Promise<FollowUpResponse> {
    try {
      const response = await fetch(`${API_BASE}/readings/${readingId}/followup`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question })
      });

      if (!response.ok) {
        throw new Error(`API 请求失败: ${response.status}`);
      }

      const result = await response.json();
      return result.data;
    } catch (error) {
      console.error('追问请求失败，使用模拟数据:', error);
      // 降级到模拟数据
      return {
        reading_id: readingId,
        question,
        answer: `感谢您的追问。关于"${question}"，结合您刚才抽取的牌面来看，这个问题的答案需要从多个角度来理解。牌面显示的能量指引您保持耐心，相信过程中的每一步都有其意义。建议您在做决定前，多倾听内心的声音，不要急于求成。`,
        conversation_history: []
      };
    }
  },

  /**
   * 获取对话历史
   * @param readingId 占卜记录 ID
   * @returns 对话历史
   */
  async getConversation(readingId: string): Promise<ConversationMessage[]> {
    try {
      const response = await fetch(`${API_BASE}/readings/${readingId}/conversation`);

      if (!response.ok) {
        throw new Error(`API 请求失败: ${response.status}`);
      }

      const result = await response.json();
      return result.data || [];
    } catch (error) {
      console.error('获取对话历史失败:', error);
      return [];
    }
  }
};

function buildInterpretationContent(interpretation?: BackendInterpretation): string {
  if (!interpretation) return '解读生成中，请稍候...';

  let content = '';
  if (interpretation.summary) {
    content += `**综合解读**：\n${interpretation.summary}\n\n`;
  }

  if (interpretation.card_readings?.length) {
    content += '**各牌位解读**：\n';
    for (const cr of interpretation.card_readings) {
      content += `- 位置${cr.position}：${cr.reading}\n`;
    }
    content += '\n';
  }

  if (interpretation.advice) {
    content += `**指引建议**：\n${interpretation.advice}`;
  }

  return content || '解读生成中，请稍候...';
}
