// frontend/src/App.tsx
import { useState } from 'react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { useCards } from './hooks/useCards'
import { SummaryBar } from './components/SummaryBar'
import { CardTable } from './components/CardTable'
import { CardDetail } from './components/CardDetail'
import { Filters } from './components/Filters'
import { DealEvaluator } from './components/DealEvaluator'
import { OnboardingBanner } from './components/OnboardingBanner'

const queryClient = new QueryClient()

function Dashboard() {
  const [tab, setTab]           = useState<'dashboard' | 'evaluator'>('dashboard')
  const [signal, setSignal]     = useState('ALL')
  const [setFilter, setSetFilter] = useState('All sets')
  const [priceMax, setPriceMax] = useState(500)
  const [selectedId, setSelectedId] = useState<string | null>(null)

  const { data: cards = [], isLoading } = useCards(signal !== 'ALL' ? signal : undefined)

  const filtered = cards.filter(c => {
    const setOk   = setFilter === 'All sets' || c.set_name === setFilter
    const priceOk = c.price_usd <= priceMax || priceMax === 500
    return setOk && priceOk
  })

  const tabStyle = (t: string) => ({
    padding: '8px 16px', cursor: 'pointer', fontWeight: 500, fontSize: 14,
    background: 'none', borderTop: 'none', borderLeft: 'none', borderRight: 'none',
    borderBottom: tab === t ? '2px solid #1a1a1a' : '2px solid transparent',
    color: tab === t ? '#1a1a1a' : '#6b7280'
  })

  return (
    <div style={{ maxWidth: 1200, margin: '0 auto', padding: '24px 16px', fontFamily: 'system-ui, sans-serif' }}>
      <div style={{ marginBottom: 20 }}>
        <h1 style={{ margin: 0, fontSize: 20, fontWeight: 600 }}>TCG Intelligence Dashboard</h1>
        <p style={{ margin: '4px 0 0', color: '#6b7280', fontSize: 13 }}>Admar Intel · Pokémon card velocity signals</p>
      </div>

      <SummaryBar />

      <div style={{ display: 'flex', gap: 4, margin: '16px 0', borderBottom: '1px solid #e5e7eb' }}>
        <button style={tabStyle('dashboard')} onClick={() => setTab('dashboard')}>STR Dashboard</button>
        <button style={tabStyle('evaluator')} onClick={() => setTab('evaluator')}>Deal Evaluator</button>
      </div>

      {tab === 'dashboard' && (
        <>
          <OnboardingBanner />
          <Filters cards={cards} signal={signal} setSignal={setSignal}
            setFilter={setSetFilter} priceMax={priceMax} setPriceMax={setPriceMax} />
          {isLoading
            ? <p style={{ color: '#6b7280' }}>Loading cards...</p>
            : <CardTable cards={filtered} onSelectCard={setSelectedId} />}
          {selectedId && (
            <CardDetail cardId={selectedId} onClose={() => setSelectedId(null)} />
          )}
        </>
      )}

      {tab === 'evaluator' && <DealEvaluator />}
    </div>
  )
}

export default function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Dashboard />
    </QueryClientProvider>
  )
}
