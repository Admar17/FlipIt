// frontend/src/components/OnboardingBanner.tsx
import { useState } from 'react'

export function OnboardingBanner() {
  const [dismissed, setDismissed] = useState(false)
  if (dismissed) return null

  return (
    <div style={{ background: '#eff6ff', border: '1px solid #bfdbfe', borderRadius: 8, padding: '10px 14px', marginBottom: 16, display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
      <span>
        <strong>BUY</strong> = demand rising before price reacts. &nbsp;
        <strong>EXIT</strong> = price up, demand falling. &nbsp;
        STR = sold listings ÷ total listings over 7 days.
        <strong style={{ marginLeft: 8 }}>Start with the BUY filter.</strong>
      </span>
      <button onClick={() => setDismissed(true)} style={{ background: 'none', border: 'none', cursor: 'pointer', color: '#6b7280' }}>✕</button>
    </div>
  )
}
