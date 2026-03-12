import api from './index'
import type { Spread, APIResponse } from '@/types'

/**
 * 获取所有牌阵列表
 */
export const getAllSpreads = () => {
  return api.get<any, APIResponse<Spread[]>>('/spreads')
}

/**
 * 根据牌阵名称获取详情
 * @param spreadName 牌阵名称 (如 'single', 'three_card')
 */
export const getSpreadByName = (spreadName: string) => {
  return api.get<any, APIResponse<Spread>>(`/spreads/${spreadName}`)
}

/**
 * 根据难度筛选牌阵
 * @param difficulty 'easy' | 'intermediate' | 'advanced'
 */
export const getSpreadsByDifficulty = (difficulty: string) => {
  return api.get<any, APIResponse<Spread[]>>('/spreads', {
    params: { difficulty }
  })
}
