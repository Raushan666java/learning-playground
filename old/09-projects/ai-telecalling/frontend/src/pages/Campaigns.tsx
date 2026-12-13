import { useState, useEffect } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Input, Label, Textarea, Select, Option } from '@/components/ui/input'
import { PageHeader, EmptyState, LoadingBlock } from '@/components/shared'
import {
  Table, TableHeader, TableBody, TableHead, TableRow, TableCell
} from '@/components/ui/table'
import { Plus, Play, Pause, X, Calendar, Clock, Repeat, Globe } from 'lucide-react'

const statusVariant = (status: string) =>
  status === 'completed' ? 'success' : status === 'running' ? 'default' : status === 'paused' ? 'warning' : 'neutral'

export default function Campaigns() {
  const [campaigns, setCampaigns] = useState<Record<string, unknown>[]>([])
  const [agents, setAgents] = useState<Record<string, unknown>[]>([])
  const [loading, setLoading] = useState(true)
  const [showCreate, setShowCreate] = useState(false)
  const [creating, setCreating] = useState(false)
  const [notice, setNotice] = useState<{ type: 'ok' | 'err'; msg: string } | null>(null)
  const [selected, setSelected] = useState<Record<string, unknown> | null>(null)
  const [form, setForm] = useState({
    name: '', agent_config_id: '', description: '', calling_hours_start: '10:00',
    calling_hours_end: '18:00', max_calls_per_day: '150', delay_between_calls: '5',
    max_attempts_per_lead: '3', language: 'en', calling_days: '',
  })
  const [csvText, setCsvText] = useState('')

  const load = async () => {
    setLoading(true)
    try {
      const [c, a] = await Promise.all([api.listCampaigns(), api.listAgents()])
      setCampaigns(c.campaigns)
      setAgents(a.agents)
    } catch (e) { console.error(e) } finally { setLoading(false) }
  }

  useEffect(() => { load() }, [])

  const handleCreate = async () => {
    const phoneList = csvText.split('\n').filter(Boolean).map(line => {
      const [phone, name] = line.split(',').map(s => s.trim())
      return { phone, name: name || 'the customer' }
    }).filter(e => e.phone)

    if (!form.name.trim() || !form.agent_config_id) {
      setNotice({ type: 'err', msg: 'Name and agent are required' })
      return
    }
    if (phoneList.length === 0) {
      setNotice({ type: 'err', msg: 'Add at least one phone number' })
      return
    }
    setCreating(true)
    setNotice(null)
    try {
      await api.createCampaign({
        name: form.name,
        agent_config_id: parseInt(form.agent_config_id),
        description: form.description,
        phone_list: phoneList,
        calling_hours_start: form.calling_hours_start,
        calling_hours_end: form.calling_hours_end,
        max_calls_per_day: parseInt(form.max_calls_per_day || '150'),
        max_attempts_per_lead: parseInt(form.max_attempts_per_lead || '3'),
        delay_between_calls: parseInt(form.delay_between_calls || '5'),
        language: form.language,
        calling_days: form.calling_days ? form.calling_days.split(',').map(d => d.trim()) : undefined,
      })
      setShowCreate(false)
      setCsvText('')
      setNotice({ type: 'ok', msg: 'Campaign created — ready to launch' })
      load()
    } catch (e: unknown) {
      setNotice({ type: 'err', msg: e instanceof Error ? e.message : 'Create failed' })
    } finally { setCreating(false) }
  }

  const handleAction = async (id: number, action: 'start' | 'pause' | 'resume') => {
    try {
      if (action === 'start') await api.startCampaign(id)
      else if (action === 'pause') await api.pauseCampaign(id)
      else await api.resumeCampaign(id)
      load()
    } catch (e: unknown) {
      setNotice({ type: 'err', msg: e instanceof Error ? e.message : 'Action failed' })
    }
  }

  return (
    <div className="space-y-8">
      <PageHeader
        title="Campaigns"
        description="Schedule and run outbound calling campaigns"
        actions={[
          { label: 'New Campaign', icon: <Plus className="h-4 w-4" />, onClick: () => setShowCreate(true) },
        ]}
      />

      {notice && (
        <div className={`rounded-lg border px-4 py-3 text-sm animate-fade-in ${
          notice.type === 'ok' ? 'border-emerald-500/30 bg-emerald-500/10 text-emerald-400' : 'border-red-500/30 bg-red-500/10 text-red-400'
        }`}>
          {notice.msg}
          <button className="float-right opacity-70 hover:opacity-100" onClick={() => setNotice(null)}>✕</button>
        </div>
      )}

      {/* Create Form */}
      {showCreate && (
        <Card className="animate-fade-in">
          <CardHeader className="flex-row items-start justify-between space-y-0">
            <div>
              <CardTitle>Launch New Campaign</CardTitle>
              <CardDescription>Configure calling parameters and phone list</CardDescription>
            </div>
            <Button variant="ghost" size="icon" onClick={() => setShowCreate(false)}><X className="h-4 w-4" /></Button>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">
              <div className="space-y-4">
                <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                  <div className="space-y-1.5"><Label>Campaign Name *</Label><Input value={form.name} onChange={e => setForm(p => ({ ...p, name: e.target.value }))} /></div>
                  <div className="space-y-1.5">
                    <Label>AI Agent *</Label>
                    <Select value={form.agent_config_id} onChange={e => setForm(p => ({ ...p, agent_config_id: e.target.value }))}>
                      <Option value="">Select agent...</Option>
                      {agents.map(a => <Option key={String(a.id)} value={String(a.id)}>{a.name as string} ({a.language as string})</Option>)}
                    </Select>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-4 sm:grid-cols-3">
                  <div className="space-y-1.5">
                    <Label><Clock className="mr-1 inline h-3 w-3" />Start</Label>
                    <Input type="time" value={form.calling_hours_start} onChange={e => setForm(p => ({ ...p, calling_hours_start: e.target.value }))} />
                  </div>
                  <div className="space-y-1.5">
                    <Label><Clock className="mr-1 inline h-3 w-3" />End</Label>
                    <Input type="time" value={form.calling_hours_end} onChange={e => setForm(p => ({ ...p, calling_hours_end: e.target.value }))} />
                  </div>
                  <div className="space-y-1.5">
                    <Label><Globe className="mr-1 inline h-3 w-3" />Language</Label>
                    <Select value={form.language} onChange={e => setForm(p => ({ ...p, language: e.target.value }))}>
                      <Option value="en">English</Option><Option value="hi">Hindi</Option><Option value="ta">Tamil</Option>
                      <Option value="te">Telugu</Option><Option value="kn">Kannada</Option><Option value="ml">Malayalam</Option>
                      <Option value="mr">Marathi</Option><Option value="gu">Gujarati</Option><Option value="bn">Bengali</Option>
                    </Select>
                  </div>
                  <div className="space-y-1.5">
                    <Label><Repeat className="mr-1 inline h-3 w-3" />Max Calls/Day</Label>
                    <Input type="number" value={form.max_calls_per_day} onChange={e => setForm(p => ({ ...p, max_calls_per_day: e.target.value }))} />
                  </div>
                  <div className="space-y-1.5">
                    <Label>Max Attempts/Lead</Label>
                    <Input type="number" value={form.max_attempts_per_lead} onChange={e => setForm(p => ({ ...p, max_attempts_per_lead: e.target.value }))} />
                  </div>
                  <div className="space-y-1.5">
                    <Label>Delay Between (sec)</Label>
                    <Input type="number" value={form.delay_between_calls} onChange={e => setForm(p => ({ ...p, delay_between_calls: e.target.value }))} />
                  </div>
                </div>

                <div className="space-y-1.5">
                  <Label><Calendar className="mr-1 inline h-3 w-3" />Calling Days (comma-separated)</Label>
                  <Input value={form.calling_days} onChange={e => setForm(p => ({ ...p, calling_days: e.target.value }))} placeholder="mon,tue,wed,thu,fri,sat" />
                </div>

                <div className="space-y-1.5">
                  <Label>Description</Label>
                  <Textarea rows={2} value={form.description} onChange={e => setForm(p => ({ ...p, description: e.target.value }))} placeholder="Optional campaign notes..." />
                </div>
              </div>

              {/* Phone list */}
              <div>
                <Label>Phone List <span className="text-muted-foreground">(CSV: phone,name per line)</span></Label>
                <Textarea
                  rows={9}
                  value={csvText}
                  onChange={e => setCsvText(e.target.value)}
                  placeholder={"+919876543210,Rahul\n+919876543211,Priya"}
                  className="mt-1.5 font-mono"
                />
                <div className="mt-2 text-xs text-muted-foreground">
                  {csvText.split('\n').filter(Boolean).filter(l => l.trim()).length} number(s) parsed
                </div>
              </div>
            </div>

            <div className="mt-6 flex justify-end gap-2">
              <Button variant="ghost" onClick={() => setShowCreate(false)}>Cancel</Button>
              <Button onClick={handleCreate} loading={creating}>
                <Play className="h-4 w-4" /> Create Campaign
              </Button>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Campaigns */}
      {loading ? (
        <LoadingBlock rows={4} cols={6} />
      ) : campaigns.length === 0 ? (
        <EmptyState
          title="No campaigns yet"
          description="Create your first campaign to start AI-driven calling"
          action={<Button onClick={() => setShowCreate(true)}><Plus className="h-4 w-4" /> New Campaign</Button>}
        />
      ) : (
        <Card>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Campaign</TableHead>
                  <TableHead>Agent</TableHead>
                  <TableHead>Progress</TableHead>
                  <TableHead>Interested</TableHead>
                  <TableHead>Status</TableHead>
                  <TableHead className="text-right">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {campaigns.map((c, i) => {
                  const total = (c.total_count as number) || 0
                  const done = (c.completed_count as number) || 0
                  const pct = total > 0 ? Math.min((done / total) * 100, 100) : 0
                  return (
                    <TableRow key={i} className="cursor-pointer" onClick={() => setSelected(c)}>
                      <TableCell>
                        <p className="font-medium">{c.name as string}</p>
                        {Boolean(c.description) && <p className="text-xs text-muted-foreground truncate max-w-[200px]">{c.description as string}</p>}
                      </TableCell>
                      <TableCell className="text-muted-foreground">{(c.agent_name as string) || `Agent #${String(c.agent_config_id)}`}</TableCell>
                      <TableCell>
                        <div className="flex items-center gap-3 min-w-[140px]">
                          <div className="h-2 flex-1 overflow-hidden rounded-full bg-muted">
                            <div className="h-full rounded-full bg-primary transition-all" style={{ width: `${pct}%` }} />
                          </div>
                          <span className="font-mono text-xs text-muted-foreground">{done}/{total}</span>
                        </div>
                      </TableCell>
                      <TableCell><span className="font-medium text-emerald-500">{(c.interested_count as number) || 0}</span></TableCell>
                      <TableCell><Badge variant={statusVariant(c.status as string)}>{c.status as string}</Badge></TableCell>
                      <TableCell>
                        <div className="flex justify-end gap-1">
                          {(c.status === 'draft' || c.status === 'paused') && (
                            <Button variant="ghost" size="icon" title="Start" onClick={e => { e.stopPropagation(); handleAction(c.id as number, 'start') }}>
                              <Play className="h-4 w-4 text-emerald-500" />
                            </Button>
                          )}
                          {c.status === 'running' && (
                            <Button variant="ghost" size="icon" title="Pause" onClick={e => { e.stopPropagation(); handleAction(c.id as number, 'pause') }}>
                              <Pause className="h-4 w-4 text-amber-500" />
                            </Button>
                          )}
                        </div>
                      </TableCell>
                    </TableRow>
                  )
                })}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
