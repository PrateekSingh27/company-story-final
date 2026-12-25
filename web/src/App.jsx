import { lazy, Suspense, useEffect, useState } from 'react'
import { AlertTriangle, AlertCircle, Info } from 'lucide-react'
const Charts = lazy(() => import('./Charts.jsx'))
import { money, pct, day, Section, Empty } from './ui.jsx'

const NAV = [['overview', 'The founders'], ['summary', 'In brief'], ['story', 'The years'], ['money', 'The numbers'], ['notice', 'Worth noticing'], ['people', 'The people'], ['filings', 'The record']]
const SEV = { High: [AlertTriangle, 'text-loss'], Medium: [AlertCircle, 'text-warn'], Low: [Info, 'text-brand'] }

export default function App() {
  const [d, setD] = useState(null), [error, setError] = useState(false)
  const [year, setYear] = useState(null), [type, setType] = useState('All'), [sev, setSev] = useState('All')
  const load = () => { setError(false); fetch('story.json').then(r => { if (!r.ok) throw 0; return r.json() }).then(j => { if (!['directors', 'years', 'timeline', 'filings', 'findings', 'summary', 'missingReturns'].every(k => Array.isArray(j?.[k]))) throw 0; setD(j) }).catch(() => setError(true)) }
  useEffect(load, [])
  if (error) return <div className="p-8"><p>Company data could not be loaded. Run “npm run data”, then retry.</p><button className="card mt-3" onClick={load}>Retry</button></div>
  if (!d) return <p className="p-8 animate-pulse">Loading company story…</p>

  const current = d.directors.filter(p => !p.left)
  const latest = [...d.years].reverse().find(y => y.revenue != null && !y.suspect)
  const founders = d.directors.filter(p => p.basis === 'Named at incorporation')
  const initials = n => n.split(' ').map(w => w[0]).slice(0, 2).join('')
  const active = d.timeline.find(t => t.fy === year) || d.timeline.findLast(t => d.years.some(y => y.fy === t.fy && y.revenue != null && !y.suspect)) || d.timeline.at(-1)
  const fin = d.years.find(y => y.fy === active?.fy)
  const types = ['All', ...new Set(d.filings.map(f => f.form))]
  const list = d.filings.filter(f => type === 'All' || f.form === type)
  const finds = d.findings.filter(f => sev === 'All' || f.severity === sev)
  const chip = on => `shrink-0 rounded-full border px-3 py-1.5 text-sm transition-colors ${on ? 'bg-brand border-brand text-white' : 'bg-white border-line'}`

  return <>
    <a href="#overview" className="sr-only focus:not-sr-only">Skip to content</a>
    <header id="overview" className="bg-ink text-paper"><div className="max-w-6xl mx-auto px-4 py-8 grid gap-6 lg:grid-cols-[1.4fr_1fr] lg:items-end">
      <div className="min-w-0 break-words">
        <h1 className="text-4xl md:text-6xl leading-tight">{d.name || 'Company name not available'}</h1>
        <p className="mt-3 font-serif text-xl">A company biography, drawn from its filings.</p>
        <p className="mt-3 max-w-xl">{founders.length ? `Our story opens with ${founders.map(p => p.name).join(' and ')}, the directors named when the company’s incorporation was filed on ${day(d.incorporated)}.` : 'The founding directors are not named in these records.'}</p>
        {d.note && <p className="mt-3 text-sm opacity-75">Sample data: {d.note}</p>}
      </div>
      <ul className="grid sm:grid-cols-2 gap-3">{founders.map(p => <li key={p.name} className="border border-paper/30 p-4">
        <span aria-hidden="true" className="grid place-items-center size-16 rounded-full bg-paper text-ink font-serif text-2xl">{initials(p.name)}</span>
        <h3 className="text-2xl mt-3">{p.name}</h3><p className="text-sm opacity-80">Founding director. {p.left ? `Exit filed ${day(p.left)}.` : 'On the board in these records.'}</p></li>)}</ul>
    </div></header>
    <nav aria-label="Chapters" className="sticky top-0 z-10 bg-white border-b border-line"><div className="max-w-6xl mx-auto px-4 flex gap-6 overflow-x-auto">
      {NAV.map(([id, label]) => <a key={id} href={'#' + id} className="py-3 font-serif whitespace-nowrap hover:text-brand">{label}</a>)}
    </div></nav>
    <main className="break-words max-w-6xl mx-auto px-4 pt-5 pb-8">
      <dl className="grid grid-cols-2 md:grid-cols-4 gap-px bg-line border border-line mb-6">
        {[['Latest revenue', money(latest?.revenue)], ['Latest profit', money(latest?.profit)], ['Figures for', latest?.fy || 'Not available'], ['Directors now', current.map(p => p.name).join(', ') || 'None recorded']].map(([k, v]) => <div key={k} className="bg-white p-3"><dt className="text-sm opacity-70">{k}</dt><dd className="font-serif text-2xl leading-tight">{v}</dd></div>)}
      </dl>
      <Section id="summary" title="The story in brief">
        {d.summary.length ? <div className="md:columns-2 gap-8">{d.summary.map(x => <div key={x.q} className="break-inside-avoid mb-3"><h3 className="text-xl text-brand">{x.q}</h3><p>{x.a}</p></div>)}</div> : <Empty>Not enough data for a summary.</Empty>}
        <p className="text-sm opacity-70">CIN, company status, registered office and business category are not in the data.</p>
      </Section>
      <Section id="story" title="Chapter by chapter">
        <div className="flex gap-2 overflow-x-auto pb-3">{d.timeline.map(t => <button key={t.fy} aria-pressed={t === active} onClick={() => setYear(t.fy)} className={chip(t === active)}>{t.fy}</button>)}</div>
        {active ? <div className="card">
          <p className="font-medium">{fin?.revenue == null ? 'No accounts available for this financial year.' : `Revenue ${money(fin.revenue)}. ${fin.profit < 0 ? 'Loss' : 'Profit'} ${money(fin.profit == null ? null : Math.abs(fin.profit))}.${fin.suspect ? ' These figures look doubtful.' : ''}`}</p>
          <ul className="mt-3 border-l-2 border-brand pl-4 space-y-3">{active.events.map((e, i) => <li key={i}><div className="text-xs opacity-60">{day(e.date)}</div>{e.text}</li>)}{!active.events.length && <li>No filings dated in this year.</li>}</ul>
        </div> : <Empty>No dated filings.</Empty>}
      </Section>
      <Section id="money" title="Financial performance">
        {d.years.length ? <><Suspense fallback={<p className="card animate-pulse">Loading charts…</p>}><Charts years={d.years} /></Suspense>
          <p className="sm:hidden text-xs mt-3">Swipe the table sideways to see every column.</p><div tabIndex={0} role="region" aria-label="Yearly comparison" className="card mt-2 overflow-x-auto"><table className="w-full text-sm text-right whitespace-nowrap"><thead><tr>{['Year', 'Revenue', 'Profit', 'Margin', 'Revenue growth', 'Profit change'].map(h => <th key={h} className="p-2 first:text-left">{h}</th>)}</tr></thead>
            <tbody>{d.years.map(y => <tr key={y.fy} className={`border-t border-line ${y.suspect ? 'text-warn' : ''}`}><td className="p-2 text-left">{y.fy}{y.suspect && ' (check unit)'}{y.revised && ' (revised)'}</td><td className="p-2">{money(y.revenue)}</td><td className={`p-2 ${y.profit < 0 ? 'text-loss' : ''}`}>{money(y.profit)}</td><td className="p-2">{y.margin == null ? 'N/A' : `${y.margin}%`}</td><td className="p-2">{pct(y.revenueGrowth)}</td><td className="p-2">{money(y.profitChange)}</td></tr>)}</tbody></table></div></> : <Empty>No accounts filed.</Empty>}
      </Section>
      <Section id="notice" title="Things worth noticing">
        <div className="flex gap-2 mb-3 overflow-x-auto">{['All', 'High', 'Medium', 'Low'].map(s => <button key={s} aria-pressed={s === sev} onClick={() => setSev(s)} className={chip(s === sev)}>{s}</button>)}</div>
        <div className="grid md:grid-cols-2 gap-3">{finds.map((f, i) => { const [Icon, tone] = SEV[f.severity]; return <article key={sev + i} className="card">
          <div className={`flex items-center gap-2 text-sm ${tone}`}><Icon size={16} />{f.severity} priority, {f.kind.toLowerCase()}</div>
          <h3 className="font-semibold mt-2">{f.title}</h3><p className="text-xs opacity-60">{f.fy || 'Not tied to a year'}</p><p className="mt-2 text-sm">{f.what}</p>
          <details className="mt-2 text-sm"><summary className="cursor-pointer text-brand">Why it matters</summary><p className="mt-1">{f.why}</p><p className="mt-1">How we handled it: {f.handled}</p>{f.sources.length > 0 && <p className="opacity-60">Source: {f.sources.join(', ')}</p>}</details>
        </article> })}{!finds.length && <Empty>No findings at this level.</Empty>}</div>
      </Section>
      <Section id="people" title="The people">
        <ul className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">{d.directors.map(p => <li key={p.name} className="card flex gap-3">
          <span aria-hidden="true" className="grid place-items-center shrink-0 size-11 rounded-full bg-ink text-paper font-serif">{initials(p.name)}</span>
          <div className="min-w-0"><h3 className="text-xl">{p.name}</h3><p className="text-sm">{p.left ? 'Former director' : 'Director, as per these records'}. {p.basis}.</p><p className="text-sm opacity-70">Joining filed {day(p.joined)}{p.left && `; exit filed ${day(p.left)}`}</p></div></li>)}</ul>
        {!d.directors.length && <Empty>No director records.</Empty>}
      </Section>
      <Section id="filings" title="Filing history">
        {d.missingReturns.length > 0 && <p className="card mb-3 text-sm text-loss">Annual returns not found for: {d.missingReturns.join(', ')}.</p>}
        <label className="text-sm">Filing type <select value={type} onChange={e => setType(e.target.value)} className="bg-white border border-line rounded-lg p-2 ml-2">{types.map(t => <option key={t}>{t}</option>)}</select></label>
        {!list.length && <Empty>No filings to show.</Empty>}<ul className="card mt-3 divide-y divide-line">{list.map((f, i) => <li key={i} className="py-3 text-sm md:grid md:grid-cols-[8rem_10rem_6rem_1fr] gap-3"><div>{day(f.filed)}</div><div className="font-medium">{f.form}</div><div>{f.financial_year || <span className="opacity-50">No year</span>}</div><div>{f.text} <span className="opacity-50">{f.id}</span></div></li>)}</ul>
      </Section>
    </main>
  </>
}
