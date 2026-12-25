import { ResponsiveContainer, ComposedChart, BarChart, Bar, Line, XAxis, YAxis, Tooltip, Legend, CartesianGrid, Cell, ReferenceLine } from 'recharts'
import { money } from './ui.jsx'

const pc = v => `${v}%`
function Box({ title, children }) {
  return <div className="card min-w-0"><h3 className="font-semibold mb-2">{title}</h3><div className="h-64"><ResponsiveContainer>{children}</ResponsiveContainer></div></div>
}
export default function Charts({ years }) {
  const data = years.map(y => y.suspect ? { ...y, revenue: null, profit: null, margin: null } : y)
  const axes = f => [<CartesianGrid key="g" stroke="#d6d3ca" vertical={false} />, <XAxis key="x" dataKey="fy" fontSize={11} />, <YAxis key="y" width={60} fontSize={11} tickFormatter={f} />, <Tooltip key="t" formatter={v => f(v)} />, <Legend key="l" />]
  return <div className="grid lg:grid-cols-2 gap-4">
    <Box title="Revenue"><BarChart data={data}>{axes(money)}<Bar dataKey="revenue" name="Revenue" fill="#1e2833" radius={[4, 4, 0, 0]} /></BarChart></Box>
    <Box title="Profit and loss"><BarChart data={data}>{axes(money)}<ReferenceLine y={0} stroke="#1e2833" /><Bar dataKey="profit" name="Profit (red = loss)" fill="#1e2833">{data.map(y => <Cell key={y.fy} fill={y.profit < 0 ? '#8e3b32' : '#1e2833'} />)}</Bar></BarChart></Box>
    <Box title="Revenue growth"><BarChart data={data}>{axes(pc)}<Bar dataKey="revenueGrowth" name="Growth on previous year" fill="#6c7683" /></BarChart></Box>
    <Box title="Profit margin"><ComposedChart data={data}>{axes(pc)}<ReferenceLine y={0} stroke="#1e2833" /><Line dataKey="margin" name="Margin" stroke="#765c2e" strokeWidth={2} /></ComposedChart></Box>
  </div>
}
