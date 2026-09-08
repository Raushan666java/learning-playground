import { useState, useRef, useEffect } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Input, Label, Textarea, Select, Option } from '@/components/ui/input'
import { PageHeader, EmptyState, LoadingBlock } from '@/components/shared'
import {
  Table, TableHeader, TableBody, TableHead, TableRow, TableCell
} from '@/components/ui/table'
import { Upload, Search, Plus, UserMinus, Download, Filter } from 'lucide-react'

const STATUS_OPTIONS = [
  { value: '', label: 'All Statuses' },
  { value: 'new', label: 'New' },
  { value: 'contacted', label: 'Contacted' },
  { value: 'interested', label: 'Interested' },
  { value: 'demo_booked', label: 'Demo Booked' },
  { value: 'converted', label: 'Converted' },
  { value: 'not_interested', label: 'Not Interested' },
]

const statusVariant = (status: string) =>
  status === 'converted' || status === 'demo_booked' || status === 'interested' ? 'success' :
  status === 'not_interested' || status === 'dnd' ? 'danger' :
  status === 'contacted' ? 'default' : 'neutral'

export default function Leads() {
  const [leads, setLeads] = useState<Record<string, unknown>[]>([])
  const [count, setCount] = useState(0)
  const [status, setStatus] = useState('')
  const [loading, setLoading] = useState(true)
  const [search, setSearch] = useState('')
  const [importing, setImporting] = useState(false)
  const [notice, setNotice] = useState<{ type: 'ok' | 'err'; msg: string } | null>(null)
  const [showAdd, setShowAdd] = useState(false)
  const [form, setForm] = useState({ name: '', phone_number: '', email: '', company_name: '', language: 'en' })
  const [saving, setSaving] = useState(false)
  const fileRef = useRef<HTMLInputElement>(null)

  const loadLeads = async () => {
    setLoading(true)
    try {
      const res = await api.listLeads({ status: status || undefined, limit: 200 })
      setLeads(res.leads)
      setCount(res.count)
    } catch (e) { console.error(e) } finally { setLoading(false) }
  }

  useEffect(() => { loadLeads() }, [])

  const handleUpload = async (file: File) => {
    setImporting(true)
    setNotice(null)
    try {
      const res = await api.importLeads(file)
      setNotice({ type: 'ok', msg: `Imported ${res.inserted} of ${res.total_rows} leads` })
      loadLeads()
    } catch (e: unknown) {
      setNotice({ type: 'err', msg: e instanceof Error ? e.message : 'Upload failed' })
    } finally { setImporting(false) }
  }

  const handleAdd = async () => {
    if (!form.name.trim() || !form.phone_number.trim()) {
      setNotice({ type: 'err', msg: 'Name and phone are required' })
      return
    }
    setSaving(true)
    setNotice(null)
    try {
      await api.createLead(form)
      setShowAdd(false)
      setForm({ name: '', phone_number: '', email: '', company_name: '', language: 'en' })
      setNotice({ type: 'ok', msg: 'Lead created successfully' })
      loadLeads()
    } catch (e: unknown) {
      setNotice({ type: 'err', msg: e instanceof Error ? e.message : 'Create failed' })
    } finally { setSaving(false) }
  }

  const handleDND = async (phone: string) => {
    try {
      await api.updateLead(phone, { dnd: true, dnd_reason: 'Manual DND' })
      loadLeads()
    } catch (e) { console.error(e) }
  }

  const filtered = leads.filter(l => {
    if (!search) return true
    const q = search.toLowerCase()
    return ((l.name as string) || '').toLowerCase().includes(q) ||
           ((l.phone_number as string) || '').toLowerCase().includes(q) ||
           ((l.email as string) || '').toLowerCase().includes(q) ||
           ((l.company_name as string) || '').toLowerCase().includes(q)
  })

  const scoreColor = (score: number) =>
    score >= 70 ? 'text-emerald-500' : score >= 40 ? 'text-amber-500' : 'text-red-500'

  return (
    <div className="space-y-8">
      <PageHeader
        title="Leads"
        description={`${count} leads in your pipeline`}
        actions={[
          { label: 'Import CSV', icon: <Upload className="h-4 w-4" />, variant: 'outline', onClick: () => fileRef.current?.click(), disabled: importing },
          { label: 'Add Lead', icon: <Plus className="h-4 w-4" />, onClick: () => setShowAdd(true) },
        ]}
      />

      <input ref={fileRef} type="file" accept=".csv" className="hidden"
        onChange={e => e.target.files?.[0] && handleUpload(e.target.files[0])} />

      {notice && (
        <div className={`rounded-lg border px-4 py-3 text-sm animate-fade-in ${
          notice.type === 'ok'
            ? 'border-emerald-500/30 bg-emerald-500/10 text-emerald-400'
            : 'border-red-500/30 bg-red-500/10 text-red-400'
        }`}>
          {notice.msg}
          <button className="float-right opacity-70 hover:opacity-100" onClick={() => setNotice(null)}>✕</button>
        </div>
      )}

      {/* Add Lead Form */}
      {showAdd && (
        <Card className="animate-fade-in">
          <CardContent className="p-6">
            <h3 className="mb-4 text-base font-semibold">Add New Lead</h3>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
              <div className="space-y-1.5"><Label>Name *</Label><Input value={form.name} onChange={e => setForm(p => ({ ...p, name: e.target.value }))} /></div>
              <div className="space-y-1.5"><Label>Phone *</Label><Input value={form.phone_number} onChange={e => setForm(p => ({ ...p, phone_number: e.target.value }))} placeholder="+91..." /></div>
              <div className="space-y-1.5"><Label>Email</Label><Input value={form.email} onChange={e => setForm(p => ({ ...p, email: e.target.value }))} /></div>
              <div className="space-y-1.5"><Label>Company</Label><Input value={form.company_name} onChange={e => setForm(p => ({ ...p, company_name: e.target.value }))} /></div>
              <div className="space-y-1.5">
                <Label>Language</Label>
                <Select value={form.language} onChange={e => setForm(p => ({ ...p, language: e.target.value }))}>
                  <Option value="en">English</Option><Option value="hi">Hindi</Option><Option value="ta">Tamil</Option>
                  <Option value="te">Telugu</Option><Option value="kn">Kannada</Option><Option value="ml">Malayalam</Option>
                  <Option value="mr">Marathi</Option><Option value="gu">Gujarati</Option><Option value="bn">Bengali</Option>
                </Select>
              </div>
            </div>
            <div className="mt-5 flex gap-2">
              <Button onClick={handleAdd} loading={saving}>Create Lead</Button>
              <Button variant="ghost" onClick={() => setShowAdd(false)}>Cancel</Button>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Filters */}
      <div className="flex flex-col gap-3 sm:flex-row sm:items-center">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
          <Input
            value={search}
            onChange={e => setSearch(e.target.value)}
            placeholder="Search by name, phone, email, company..."
            className="pl-9"
          />
        </div>
        <div className="flex items-center gap-2">
          <Filter className="h-4 w-4 text-muted-foreground" />
          <Select value={status} onChange={e => setStatus(e.target.value)} className="w-44" onBlur={() => status !== undefined && setTimeout(loadLeads, 0)}>
            {STATUS_OPTIONS.map(o => <Option key={o.value} value={o.value}>{o.label}</Option>)}
          </Select>
          <Button variant="outline" onClick={loadLeads}>Apply</Button>
        </div>
      </div>

      {/* Table */}
      {loading ? (
        <LoadingBlock rows={5} cols={6} />
      ) : (
        <Card>
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Lead</TableHead>
                  <TableHead>Contact</TableHead>
                  <TableHead>Language</TableHead>
                  <TableHead>Status</TableHead>
                  <TableHead>Score</TableHead>
                  <TableHead>Calls</TableHead>
                  <TableHead className="text-right">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filtered.length === 0 ? (
                  <TableRow><TableCell colSpan={7}><EmptyState title="No leads found" description="Try adjusting filters or import a CSV" /></TableCell></TableRow>
                ) : filtered.map((l, i) => (
                  <TableRow key={i}>
                    <TableCell>
                      <div className="flex items-center gap-3">
                        <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-muted text-sm font-semibold">
                          {((l.name as string) || '?')[0]?.toUpperCase()}
                        </div>
                        <div>
                          <p className="font-medium">{(l.name as string) || 'Unnamed'}</p>
                          {Boolean(l.company_name) && <p className="text-xs text-muted-foreground">{l.company_name as string}</p>}
                        </div>
                      </div>
                    </TableCell>
                    <TableCell>
                      <p className="font-mono text-xs">{(l.phone_number as string) || '-'}</p>
                      {Boolean(l.email) && <p className="text-xs text-muted-foreground">{l.email as string}</p>}
                    </TableCell>
                    <TableCell><Badge variant="neutral">{(l.language as string)?.toUpperCase() || 'EN'}</Badge></TableCell>
                    <TableCell><Badge variant={statusVariant((l.status as string) || 'new')}>{(l.status as string) || 'new'}</Badge></TableCell>
                    <TableCell>
                      <span className={`font-mono font-semibold ${scoreColor((l.lead_score as number) || 0)}`}>
                        {(l.lead_score as number) || 0}
                      </span>
                    </TableCell>
                    <TableCell className="text-muted-foreground">{(l.call_count as number) || 0}</TableCell>
                    <TableCell>
                      <div className="flex justify-end gap-1">
                        {!l.dnd && (
                          <Button variant="ghost" size="icon" title="Mark DND" onClick={() => handleDND(l.phone_number as string)}>
                            <UserMinus className="h-4 w-4" />
                          </Button>
                        )}
                      </div>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
