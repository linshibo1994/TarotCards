import api from './index'
import type { Reading, APIResponse } from '@/types'

/**
 * 创建占卜请求参数
 */
export interface CreateReadingRequest {
  spread_id: number
  question?: string
}

/**
 * 创建新的占卜
 * @param data 占卜请求数据
 */
export const createReading = (data: CreateReadingRequest) => {
  return api.post<any, APIResponse<Reading>>('/readings', data)
}

/**
 * 根据ID获取占卜结果
 * @param readingId 占卜记录ID
 */
export const getReadingById = (readingId: string) => {
  return api.get<any, APIResponse<Reading>>(`/readings/${readingId}`)
}

/**
 * 获取用户的占卜历史
 * @param userId 用户ID（可选，未来功能）
 */
export const getReadingHistory = (userId?: number) => {
  return api.get<any, APIResponse<Reading[]>>('/readings', {
    params: userId ? { user_id: userId } : {}
  })
}
