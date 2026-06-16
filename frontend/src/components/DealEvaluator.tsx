// frontend/src/components/DealEvaluator.tsx
import { useState } from 'react'
import axios from 'axios'
import api from '../api/client'
import type { EvaluatorResult } from '../types'

const SCORE_COLOURS = { PASS: '#dc2626', THIN: '#f59e0b', GOOD: '#3b82f6', STRONG: '#16a34a' }

export function DealEvaluator() {
  const [form, setForm] = useState({ card_name: '', asking_price: '', ebay_nm_price: '', condition: 'NM', channel: 'ebay' })
  const [result, setResult] = useState<EvaluatorResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async () => {
    setLoading(true)
    setError(null)
    try {
      const res = await api.post('/api/evaluate', {
        ...form,
        asking_price:  parseFloat(form.asking_price),
        ebay_nm_price: parseFloat(form.ebay_nm_price)
      })
      setResult(res.data)
    } catch (e) {
      const data = axios.isAxiosError(e) ? (e.response?.data as { description?: string } | undefined) : undefined
      setError(data?.description || 'Evaluation failed')
    } finally {
      setLoading(false)
    }
  }

  const inputStyle = { padding: '8px 10px', borderRadius: 6, border: '1px solid #d1d5db', fontSize: 13, width: '100%' }

  return (
    <div style={{ maxWidth: 560 }}>
      <h2 style={{ fontSize: 16, fontWeight: 500, marginBottom: 16 }}>Local deal evaluator</h2>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginBottom: 12 }}>
        <div><label style={{ fontSize: 12, color: '#6b7280' }}>Card name</label>
          <input style={inputStyle} value={form.card_name} onChange={e => setForm(f => ({ ...f, card_name: e.target.value }))} placeholder="Charizard ex" /></div>
        <div><label style={{ fontSize: 12, color: '#6b7280' }}>Asking price ($)</label>
          <input style={inputStyle} type="number" value={form.asking_price} onChange={e => setForm(f => ({ ...f, asking_price: e.target.value }))} placeholder="65" /></div>
        <div><label style={{ fontSize: 12, color: '#6b7280' }}>eBay NM price ($)</label>
          <input style={inputStyle} type="number" value={form.ebay_nm_price} onChange={e => setForm(f => ({ ...f, ebay_nm_price: e.target.value }))} placeholder="89.99" /></div>
        <div><label style={{ fontSize: 12, color: '#6b7280' }}>Condition</label>
          <select style={inputStyle} value={form.condition} onChange={e => setForm(f => ({ ...f, condition: e.target.value }))}>
            {['NM','LP','MP','HP','DMG'].map(c => <option key={c}>{c}</option>)}
          </select></div>
        <div><label style={{ fontSize: 12, color: '#6b7280' }}>Exit channel</label>
          <select style={inputStyle} value={form.channel} onChange={e => setForm(f => ({ ...f, channel: e.target.value }))}>
            <option value="ebay">eBay</option>
            <option value="tcgplayer">TCGPlayer</option>
            <option value="local">Local cash</option>
          </select></div>
      </div>

      <button onClick={handleSubmit} disabled={loading}
        style={{ padding: '9px 20px', background: '#1a1a1a', color: '#fff', border: 'none', borderRadius: 8, cursor: 'pointer', fontSize: 13 }}>
        {loading ? 'Calculating…' : 'Evaluate deal'}
      </button>

      {error && <p style={{ color: '#dc2626', fontSize: 13, marginTop: 12 }}>{error}</p>}

      {result && (
        <div style={{ marginTop: 20, padding: 16, background: '#f9fafb', borderRadius: 8 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 12 }}>
            <span style={{ fontSize: 14, fontWeight: 500 }}>{result.card_name}</span>
            <span style={{ fontWeight: 700, fontSize: 16, color: SCORE_COLOURS[result.deal_score] }}>{result.deal_score}</span>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8, fontSize: 13, marginBottom: 12 }}>
            <span style={{ color: '#6b7280' }}>eBay NM price</span><span>${result.ebay_nm_price.toFixed(2)}</span>
            <span style={{ color: '#6b7280' }}>Seller's true eBay net</span><span>${result.seller_true_net.toFixed(2)}</span>
            <span style={{ color: '#6b7280' }}>Your margin at asking</span><span style={{ color: result.margin_pct > 0 ? '#16a34a' : '#dc2626' }}>{result.margin_pct.toFixed(1)}%</span>
            <span style={{ color: '#6b7280' }}>Recommended max offer</span><span style={{ fontWeight: 600 }}>${result.recommended_offer.toFixed(2)}</span>
          </div>
          <div style={{ background: '#fff', border: '1px solid #e5e7eb', borderRadius: 6, padding: 12, fontSize: 12, color: '#374151', fontStyle: 'italic' }}>
            {result.negotiation_script}
          </div>
        </div>
      )}
    </div>
  )
}
