// frontend/src/components/CardDetail.tsx
import { useCardDetail } from '../hooks/useCardDetail'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts'

const SIGNAL_COLOURS: Record<string, string> = { BUY: '#16a34a', EXIT: '#dc2626', HOLD: '#6b7280' }

export function CardDetail({ cardId, onClose }: { cardId: string; onClose: () => void }) {
  const { data, isLoading } = useCardDetail(cardId)

  if (isLoading) return <div style={{ padding: 24 }}>Loading...</div>
  if (!data) return null

  const { card, history } = data
  const chartData = [...history].reverse()

  return (
    <div style={{ border: '1px solid #e5e7eb', borderRadius: 12, padding: 24, marginTop: 16 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <div>
          <h2 style={{ margin: 0, fontSize: 18, fontWeight: 500 }}>{card.name}</h2>
          <span style={{ color: '#6b7280', fontSize: 13 }}>{card.set_name} · {card.rarity}</span>
        </div>
        <button onClick={onClose} style={{ background: 'none', border: 'none', cursor: 'pointer', fontSize: 20 }}>×</button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24, marginBottom: 24 }}>
        <div>
          <p style={{ fontSize: 12, color: '#6b7280', margin: '0 0 8px' }}>30-day price (USD)</p>
          <ResponsiveContainer width="100%" height={160}>
            <LineChart data={chartData}>
              <XAxis dataKey="snapshot_date" tick={{ fontSize: 10 }} tickFormatter={d => d.slice(5)} />
              <YAxis tick={{ fontSize: 10 }} />
              <Tooltip formatter={(v: unknown) => [`$${Number(v).toFixed(2)}`, 'Price']} />
              <Line type="monotone" dataKey="price_usd" stroke="#3b82f6" dot={false} strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
        <div>
          <p style={{ fontSize: 12, color: '#6b7280', margin: '0 0 8px' }}>30-day STR (%)</p>
          <ResponsiveContainer width="100%" height={160}>
            <LineChart data={chartData}>
              <XAxis dataKey="snapshot_date" tick={{ fontSize: 10 }} tickFormatter={d => d.slice(5)} />
              <YAxis tickFormatter={(v: number) => `${(v * 100).toFixed(0)}%`} tick={{ fontSize: 10 }} />
              <Tooltip formatter={(v: unknown) => [`${(Number(v) * 100).toFixed(1)}%`, 'STR']} />
              <Line type="monotone" dataKey="str_7d" stroke="#16a34a" dot={false} strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      <p style={{ fontSize: 12, color: '#6b7280', margin: '0 0 8px', fontWeight: 500 }}>Signal history</p>
      <div style={{ display: 'flex', gap: 4, flexWrap: 'wrap' }}>
        {history.slice(0, 30).map(h => (
          <span key={h.snapshot_date} title={`${h.snapshot_date}: $${h.price_usd?.toFixed(2)}`}
            style={{ padding: '2px 6px', borderRadius: 4, fontSize: 11,
              background: h.signal === 'BUY' ? '#dcfce7' : h.signal === 'EXIT' ? '#fee2e2' : '#f3f4f6',
              color: SIGNAL_COLOURS[h.signal] }}>
            {h.snapshot_date.slice(5)} {h.signal}
          </span>
        ))}
      </div>
    </div>
  )
}
