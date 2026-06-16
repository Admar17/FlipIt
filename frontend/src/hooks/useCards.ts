// frontend/src/hooks/useCards.ts
import { useQuery } from '@tanstack/react-query'
import api from '../api/client'
import type { Card } from '../types'

export function useCards(signal?: string) {
  return useQuery<Card[]>({
    queryKey: ['cards', signal],
    queryFn: async () => {
      const params = signal && signal !== 'ALL' ? { signal } : {}
      const res = await api.get('/api/cards', { params })
      return res.data
    },
    staleTime: 1000 * 60 * 5
  })
}
