import { useState, useEffect } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { StatCard, KPI } from '@/components/stat-card'
import { PageHeader, LoadingBlock, EmptyState } from '@/components/shared'
import { rupee } from '@/lib/utils'
import {
  Phone, CheckCircle, Clock, TrendingUp,
  Users, Star, XCircle, RefreshCw, IndianRupee
} from 'lucide-react'
import {
  ResponsiveContainer, ComposedChart, Bar, Line, XAxis, YAxis, Tooltip, CartesianGrid, Legend, AreaChart, Area
} from 'recharts'
import {
  Table, TableHeader, TableBody, TableHead, TableRow, TableCell
} from '@/components/ui/table'

export default function Dashboard() {
  const [stats, setStats] = useState<Record<string, unknown> | null>(null)
  const [calls, setCalls] = useState<Record<string, unknown>[]>([])
  const [campaigns, setCampaigns] = useState<Record<string, unknown>[]>([])
  const [daily, setDaily] = useState<Record<string, unknown>[]>([])
  const [agentPerf, setAgentPerf] = useState<Record<string, unknown>[]>([])
  const [loading, setLoading] = useState(true)

  const load = async () => {
    setLoading(true)
    try {
      const [s, c, a, d, cp] = await Promise.all([
        api.dashboard(), api.listCalls(6), api.agentAnalytics(), api.dailyCosts(), api.listCampaigns(),
      ])
      setStats(s.stats)
      setCalls(c.calls)
      setAgentPerf(a.agents || [])
      setDaily(d)
      setCampaigns(cp.campaigns)
    } catch (e) {
      console.error('Dashboard load error:', e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { load() }, [])

  if (loading) return <LoadingBlock rows={3} cols={4} />

  const s = stats || {}
  const todayCost = (s.today_cost_inr as number) || (s.today_cost as number) || 0
  const dailyBudget = 20 * 84
  const budgetPct = Math.min((todayCost / dailyBudget) * 100, 100)

  const trendData = daily.map((d: Record<string, unknown>) => ({
    day: d.day ? new Date(d.day as string).toLocaleDateString('en', { month: 'short', day: 'numeric' }) : '',
    telephony: (d.bland_cost as number) || 0,
    ai: (d.openai_cost as number) || 0,
  }))

  const agentData = agentPerf.map((a: Record<string, unknown>) => ({
    name: a.name as string,
    total: (a.total_calls as number) || 0,
    completed: (a.completed_calls as number) || 0,
  }))

  const chartTooltipStyle = {
    contentStyle: {
      background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', borderRadius: 8, fontSize: 12,
    },
    labelStyle: { color: 'hsl(var(--foreground))' },
    itemStyle: { color: 'hsl(var(--foreground))' },
  }

  const statusVariant = (status: string) =>
    status === 'completed' || status === 'success' ? 'success' :
    status === 'failed' || status === 'voicemail' ? 'danger' :
    status === 'running' ? 'default' :
    status === 'paused' ? 'warning' : 'neutral'

  return (
    <div className="space-y-8">
      <PageHeader
        title="Dashboard"
        description="Real-time overview of your AI telecalling operations"
        actions={[{ label: 'Refresh', icon: <RefreshCw className="h-4 w-4" />, variant: 'outline', onClick: load }]}
      />

      {/* Budget Banner */}
      <Card>
        <CardContent className="p-5">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div>
              <p className="text-sm font-medium">Daily Budget Utilization</p>
              <p className="text-xs text-muted-foreground">
                {rupee(todayCost)} of {rupee(dailyBudget)} used
              </p>
            </div>
            <div className={`text-right text-sm font-semibold ${
              budgetPct > 80 ? 'text-red-500' : budgetPct > 60 ? 'text-amber-500' : 'text-emerald-500'
            }`}>
              {budgetPct.toFixed(0)}%
            </div>
          </div>
          <div className="mt-3 h-2.5 overflow-hidden rounded-full bg-muted">
            <div
              className={`h-full rounded-full transition-all duration-500 ${
                budgetPct > 80 ? 'bg-red-500' : budgetPct > 60 ? 'bg-amber-500' : 'bg-emerald-500'
              }`}
              style={{ width: `${budgetPct}%` }}
            />
          </div>
        </CardContent>
      </Card>

      {/* Stats Grid */}
      <div className="grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-5">
        <StatCard label="Total Calls" value={String((s.total_calls as number) || 0)} icon={<Phone className="h-5 w-5" />} color="blue" />
        <StatCard label="Completed" value={String((s.completed_calls as number) || 0)} icon={<CheckCircle className="h-5 w-5" />} color="green" />
        <StatCard label="Avg Duration" value={`${(s.avg_duration as number) || 0}s`} icon={<Clock className="h-5 w-5" />} color="yellow" />
        <StatCard label="Today Spend" value={rupee(todayCost)} icon={<IndianRupee className="h-5 w-5" />} color="red" />
        <StatCard label="Monthly Spend" value={rupee((s.monthly_cost_inr as number) || (s.monthly_cost as number) || 0)} icon={<IndianRupee className="h-5 w-5" />} color="purple" />
        <StatCard label="Total Leads" value={String((s.total_leads as number) || 0)} icon={<Users className="h-5 w-5" />} color="blue" />
        <StatCard label="Interested" value={String((s.interested_leads as number) || 0)} icon={<Star className="h-5 w-5" />} color="green" />
        <StatCard label="Demos" value={String((s.demo_booked as number) || 0)} icon={<TrendingUp className="h-5 w-5" />} color="green" />
        <StatCard label="Converted" value={String((s.converted_leads as number) || 0)} icon={<TrendingUp className="h-5 w-5" />} color="purple" />
        <StatCard label="DND Suppressed" value={String((s.dnd_leads as number) || 0)} icon={<XCircle className="h-5 w-5" />} color="red" />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Cost Trend</CardTitle>
            <CardDescription>Telephony vs AI costs over last 7 days</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={260}>
              <ComposedChart data={trendData}>
                <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border)/0.5)" />
                <XAxis dataKey="day" tick={{ fill: 'hsl(var(--muted-foreground))', fontSize: 11 }} />
                <YAxis tick={{ fill: 'hsl(var(--muted-foreground))', fontSize: 11 }} />
                <Tooltip {...chartTooltipStyle} />
                <Legend wrapperStyle={{ fontSize: 12 }} />
                <Bar dataKey="telephony" fill="hsl(var(--primary))" radius={[4, 4, 0, 0]} />
                <Bar dataKey="ai" fill="#8b5cf6" radius={[4, 4, 0, 0]} />
              </ComposedChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Agent Performance</CardTitle>
            <CardDescription>Total vs completed calls per agent</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={260}>
              <AreaChart data={agentData}>
                <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border)/0.5)" />
                <XAxis dataKey="name" tick={{ fill: 'hsl(var(--muted-foreground))', fontSize: 11 }} />
                <YAxis tick={{ fill: 'hsl(var(--muted-foreground))', fontSize: 11 }} />
                <Tooltip {...chartTooltipStyle} />
                <Legend wrapperStyle={{ fontSize: 12 }} />
                <Area type="monotone" dataKey="total" fill="hsl(var(--primary)/0.2)" stroke="hsl(var(--primary))" strokeWidth={2} />
                <Area type="monotone" dataKey="completed" fill="#10b981/0.2" stroke="#10b981" strokeWidth={2} />
              </AreaChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* Recent Calls */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2">
          <Card>
            <CardHeader className="flex-row items-center justify-between space-y-0">
              <div>
                <CardTitle>Recent Calls</CardTitle>
                <CardDescription>Latest completed call activity</CardDescription>
              </div>
              <Button variant="ghost" size="sm">View all</Button>
            </CardHeader>
            <CardContent>
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Time</TableHead>
                    <TableHead>Phone</TableHead>
                    <TableHead>Lead</TableHead>
                    <TableHead>Status</TableHead>
                    <TableHead className="text-right">Duration</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {calls.length === 0 ? (
                    <TableRow><TableCell colSpan={5}><EmptyState title="No calls recorded" /></TableCell></TableRow>
                  ) : calls.map((c, i) => (
                    <TableRow key={i}>
                      <TableCell className="text-muted-foreground">
                        {c.created_at ? new Date(c.created_at as string).toLocaleString() : '-'}
                      </TableCell>
                      <TableCell className="font-mono text-xs">{(c.phone_number as string) || '-'}</TableCell>
                      <TableCell>{(c.lead_name as string) || '-'}</TableCell>
                      <TableCell><Badge variant={statusVariant(c.status as string)}>{c.status as string}</Badge></TableCell>
                      <TableCell className="text-right font-mono">{(c.duration_seconds as number) || 0}s</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </CardContent>
          </Card>
        </div>

        {/* Campaigns side panel */}
        <Card>
          <CardHeader>
            <CardTitle>Campaign Status</CardTitle>
            <CardDescription>Active and recent campaigns</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            {campaigns.length === 0 ? (
              <EmptyState title="No campaigns" description="Create a campaign to start calling" />
            ) : campaigns.slice(0, 5).map((c, i) => {
              const total = (c.total_count as number) || 0
              const done = (c.completed_count as number) || 0
              const pct = total > 0 ? Math.min((done / total) * 100, 100) : 0
              return (
                <div key={i} className="space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium truncate">{c.name as string}</span>
                    <Badge variant={statusVariant(c.status as string)}>{c.status as string}</Badge>
                  </div>
                  <div className="flex items-center gap-3">
                    <div className="h-2 flex-1 overflow-hidden rounded-full bg-muted">
                      <div className="h-full rounded-full bg-primary transition-all" style={{ width: `${pct}%` }} />
                    </div>
                    <span className="text-xs text-muted-foreground">{done}/{total}</span>
                  </div>
                </div>
              )
            })}
          </CardContent>
        </Card>
      </div>

      {/* Aux KPIs */}
      <div className="grid grid-cols-2 gap-4 sm:grid-cols-4">
        <KPI label="Outbound Calls" value={String((s.outbound_calls as number) || 0)} />
        <KPI label="Inbound Calls" value={String((s.inbound_calls as number) || 0)} />
        <KPI label="Active Campaigns" value={String((s.active_campaigns as number) || 0)} />
        <KPI label="Avg Call Duration" value={`${(s.avg_duration as number) || 0}s`} sublabel="Valid calls only" />
      </div>
    </div>
  )
}
