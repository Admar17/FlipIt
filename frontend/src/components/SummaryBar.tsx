// frontend/src/components/SummaryBar.tsx
import { useSummary } from '../hooks/useSummary'

export function SummaryBar() {
  const { data } = useSummary()
  if (!data) return null

  const refresh = data.last_refresh
    ? new Date(data.last_refresh).toLocaleString()
    : 'Never'

  return (
    <div style={{ display: 'flex', gap: 24, padding: '12px 0', borderBottom: '1px solid #eee', fontSize: 14 }}>
      <span style={{ color: '#16a34a', fontWeight: 500 }}>🟢 {data.buy_count} BUY</span>
      <span style={{ color: '#dc2626', fontWeight: 500 }}>🔴 {data.exit_count} EXIT</span>
      <span style={{ color: '#6b7280' }}>⚪ {data.hold_count} HOLD</span>
      <span style={{ color: '#6b7280', marginLeft: 'auto' }}>{data.total_cards} cards · Updated {refresh}</span>
    </div>
  )
}
