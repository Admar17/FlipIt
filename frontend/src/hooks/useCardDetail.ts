// frontend/src/hooks/useCardDetail.ts
import { useQuery } from '@tanstack/react-query'
import api from '../api/client'
import type { CardDetail } from '../types'

export function useCardDetail(cardId: string | null) {
  return useQuery<CardDetail>({
    queryKey: ['card', cardId],
    queryFn: async () => {
      const res = await api.get(`/api/cards/${cardId}`)
      return res.data
    },
    enabled: !!cardId,
    staleTime: 1000 * 60 * 5
  })
}
