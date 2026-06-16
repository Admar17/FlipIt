// frontend/src/hooks/useSummary.ts
import { useQuery } from '@tanstack/react-query'
import api from '../api/client'
import type { Summary } from '../types'

export function useSummary() {
  return useQuery<Summary>({
    queryKey: ['summary'],
    queryFn: async () => {
      const res = await api.get('/api/summary')
      return res.data
    },
    staleTime: 1000 * 60 * 5
  })
}
