// frontend/src/components/CardTable.tsx
import type { Card } from '../types'

const SIGNAL_COLOURS: Record<string, string> = {
  BUY:  '#16a34a',
  EXIT: '#dc2626',
  HOLD: '#6b7280'
}

interface Props {
  cards: Card[]
  onSelectCard: (id: string) => void
}

export function CardTable({ cards, onSelectCard }: Props) {
  if (!cards.length) return <p style={{ color: '#6b7280', padding: 24 }}>No cards match the current filters.</p>

  return (
    <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 13 }}>
      <thead>
        <tr style={{ borderBottom: '1px solid #e5e7eb', textAlign: 'left' }}>
          <th style={{ padding: '8px 12px' }}>Card</th>
          <th style={{ padding: '8px 12px' }}>Set</th>
          <th style={{ padding: '8px 12px' }}>Signal</th>
          <th style={{ padding: '8px 12px' }}>Price</th>
          <th style={{ padding: '8px 12px' }}>7d Δ</th>
          <th style={{ padding: '8px 12px' }}>STR 7d</th>
          <th style={{ padding: '8px 12px' }}>STR 30d</th>
          <th style={{ padding: '8px 12px' }}>STR Δ</th>
        </tr>
      </thead>
      <tbody>
        {cards.map(card => (
          <tr
            key={card.id}
            onClick={() => onSelectCard(card.id)}
            style={{ borderBottom: '1px solid #f3f4f6', cursor: 'pointer' }}
            onMouseEnter={e => (e.currentTarget.style.background = '#f9fafb')}
            onMouseLeave={e => (e.currentTarget.style.background = '')}
          >
            <td style={{ padding: '8px 12px', fontWeight: 500 }}>{card.name}</td>
            <td style={{ padding: '8px 12px', color: '#6b7280' }}>{card.set_name}</td>
            <td style={{ padding: '8px 12px' }}>
              <span style={{
                color: SIGNAL_COLOURS[card.signal],
                fontWeight: 600,
                padding: '2px 8px',
                borderRadius: 12,
                background: card.signal === 'BUY' ? '#dcfce7' : card.signal === 'EXIT' ? '#fee2e2' : '#f3f4f6'
              }}>
                {card.signal}
              </span>
            </td>
            <td style={{ padding: '8px 12px' }}>${card.price_usd?.toFixed(2)}</td>
            <td style={{ padding: '8px 12px', color: card.price_7d_change >= 0 ? '#16a34a' : '#dc2626' }}>
              {card.price_7d_change >= 0 ? '+' : ''}{card.price_7d_change?.toFixed(1)}%
            </td>
            <td style={{ padding: '8px 12px' }}>{(card.str_7d * 100)?.toFixed(1)}%</td>
            <td style={{ padding: '8px 12px', color: '#6b7280' }}>{card.str_30d ? (card.str_30d * 100).toFixed(1) + '%' : '—'}</td>
            <td style={{ padding: '8px 12px', color: card.str_7d_delta > 0 ? '#16a34a' : '#dc2626', fontWeight: Math.abs(card.str_7d_delta) > 0.15 ? 600 : 400 }}>
              {card.str_7d_delta >= 0 ? '+' : ''}{(card.str_7d_delta * 100)?.toFixed(1)}%
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
