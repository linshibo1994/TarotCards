import api from './index'
import type { TarotCard, APIResponse } from '@/types'

/**
 * 获取所有塔罗牌列表
 */
export const getAllCards = () => {
  return api.get<any, APIResponse<{ total: number; items: TarotCard[] }>>('/cards')
}

/**
 * 获取单张牌详情
 * @param cardId 牌的ID
 */
export const getCardById = (cardId: number) => {
  return api.get<any, APIResponse<TarotCard>>(`/cards/${cardId}`)
}

/**
 * 根据牌组类型获取牌
 * @param arcanaType 'major' | 'minor'
 */
export const getCardsByType = (arcanaType: 'major' | 'minor') => {
  return api.get<any, APIResponse<TarotCard[]>>('/cards', {
    params: { arcana_type: arcanaType }
  })
}
