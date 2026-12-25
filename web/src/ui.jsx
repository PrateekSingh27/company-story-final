export const money = v => v == null ? 'Not available' : (v < 0 ? '-' : '') + (Math.abs(v) >= 100 ? `₹${(Math.abs(v) / 100).toFixed(2)} Cr` : `₹${Math.abs(v).toFixed(2)} L`)
export const pct = v => v == null ? 'N/A' : `${v > 0 ? '+' : ''}${v}%`
export const day = d => d ? new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) : 'Not available'
export const Section = ({ id, title, children }) => <section id={id} className="scroll-mt-14 border-t border-ink/70 pt-3 pb-7"><h2>{title}</h2>{children}</section>
export const Empty = ({ children }) => <p className="card text-sm opacity-70">{children}</p>
