// frontend/src/components/Filters.tsx
import type { Card } from '../types'

interface Props {
  cards: Card[]
  signal: string
  setSignal: (v: string) => void
  setFilter: (v: string) => void
  priceMax: number
  setPriceMax: (v: number) => void
}

export function Filters({ cards, signal, setSignal, setFilter, priceMax, setPriceMax }: Props) {
  const sets = ['All sets', ...Array.from(new Set(cards.map(c => c.set_name)))]

  return (
    <div style={{ display: 'flex', gap: 12, padding: '12px 0', flexWrap: 'wrap', alignItems: 'center' }}>
      <select value={signal} onChange={e => setSignal(e.target.value)}
        style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid #d1d5db', fontSize: 13 }}>
        <option value="ALL">All signals</option>
        <option value="BUY">BUY only</option>
        <option value="EXIT">EXIT only</option>
        <option value="HOLD">HOLD only</option>
      </select>

      <select onChange={e => setFilter(e.target.value)}
        style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid #d1d5db', fontSize: 13 }}>
        {sets.map(s => <option key={s} value={s}>{s}</option>)}
      </select>

      <label style={{ fontSize: 13, color: '#6b7280', display: 'flex', alignItems: 'center', gap: 6 }}>
        Max price: ${priceMax}+
        <input type="range" min={0} max={500} step={25} value={priceMax}
          onChange={e => setPriceMax(Number(e.target.value))} style={{ width: 100 }} />
      </label>
    </div>
  )
}
