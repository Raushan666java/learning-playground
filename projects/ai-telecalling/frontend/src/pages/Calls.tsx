import { useState, useEffect } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { PageHeader, EmptyState, LoadingBlock } from '@/components/shared'
import {
  Table, TableHeader, TableBody, TableHead, TableRow, TableCell
} from '@/components/ui/table'
import { Play, Download, ChevronLeft, ChevronRight, PhoneCall, MessageSquare, CheckCircle2, XCircle } from 'lucide-react'
import { cn } from '@/lib/utils'

const statusVariant = (status: string) =>
  status === 'completed' ? 'success' : status === 'failed' ? 'danger' : status === 'voicemail' ? 'warning' : 'neutral'

const LIMIT = 20

export default function Calls() {
  const [calls, setCalls] = useState<Record<string, unknown>[]>([])
  const [loading, setLoading] = useState(true)
  const [offset, setOffset] = useState(0)
  const [total, setTotal] = useState(0)
  const [selected, setSelected] = useState<Record<string, unknown> | null>(null)
  const [result, setResult] = useState<Record<string, unknown> | null>(null)
  const [detailLoading, setDetailLoading] = useState(false)

  const load = async (off = offset) => {
    setLoading(true)
    try {
      const res = await api.listCalls(LIMIT, off)
      setCalls(res.calls); setTotal(res.count)
      setSelected(prev => {
        if (prev) {
          const match = res.calls.find(c => c.call_id === prev.call_id)
          return match || prev
        }
        return prev
      })
    } catch (e) { console.error(e) } finally { setLoading(false) }
  }

  useEffect(() => { load() }, [offset])

  const viewCall = async (call: Record<string, unknown>) => {
    setSelected(call); setDetailLoading(true)
    try {
      const res = await api.getCall(call.call_id as string)
      setResult(res.result)
    } catch (e) { console.error(e) } finally { setDetailLoading(false) }
  }

  const playRecording = (callId: string) => { new Audio(api.recording(callId)).play() }
  const downloadRecording = (callId: string) => window.open(api.recording(callId), '_blank')

  const scoreColor = (score: number) => score >= 70 ? 'text-emerald-500' : score >= 40 ? 'text-amber-500' : 'text-red-500'

  return (
    <div className="space-y-8">
      <PageHeader
        title="Call History"
        description={`${total} total calls recorded`}
        actions={[
          { label: `${offset + 1}-${Math.min(offset + LIMIT, total)}`, variant: 'outline', disabled: true, onClick: () => {} },
        ]}
      />

      {/* Pagination */}
      <div className="flex items-center justify-between">
        <p className="text-sm text-muted-foreground">Showing {calls.length} most recent calls</p>
        <div className="flex items-center gap-1">
          <Button variant="outline" size="icon" onClick={() => setOffset(0)} disabled={offset === 0}>«</Button>
          <Button variant="outline" size="icon" onClick={() => setOffset(Math.max(0, offset - LIMIT))} disabled={offset === 0}>
            <ChevronLeft className="h-4 w-4" />
          </Button>
          <Button variant="outline" size="icon" onClick={() => setOffset(offset + LIMIT)} disabled={offset + LIMIT >= total}>
            <ChevronRight className="h-4 w-4" />
          </Button>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        {/* Calls table */}
        <div className="lg:col-span-2">
          {loading ? <LoadingBlock rows={6} cols={6} /> : (
            <Card>
              <CardContent className="p-0">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Time</TableHead><TableHead>Lead</TableHead><TableHead>Status</TableHead>
                      <TableHead>Duration</TableHead><TableHead>Cost</TableHead><TableHead className="text-right">Audio</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {calls.length === 0 ? (
                      <TableRow><TableCell colSpan={6}><EmptyState title="No calls yet" description="Campaigns and test calls will appear here" /></TableCell></TableRow>
                    ) : calls.map((c, i) => (
                      <TableRow
                        key={i}
                        className="cursor-pointer"
                        data-state={selected?.call_id === c.call_id ? 'selected' : undefined}
                        onClick={() => viewCall(c)}
                      >
                        <TableCell className="whitespace-nowrap text-muted-foreground">
                          {c.created_at ? new Date(c.created_at as string).toLocaleString() : '-'}
                        </TableCell>
                        <TableCell>
                          <div>
                            <p className="font-medium">{(c.lead_name as string) || 'Unnamed'}</p>
                            <p className="font-mono text-xs text-muted-foreground">{(c.phone_number as string) || '-'}</p>
                          </div>
                        </TableCell>
                        <TableCell><Badge variant={statusVariant(c.status as string)}>{c.status as string}</Badge></TableCell>
                        <TableCell className="font-mono">{(c.duration_seconds as number) || 0}s</TableCell>
                        <TableCell className="font-mono text-xs">${((c.bland_cost as number) || 0).toFixed(4)}</TableCell>
                        <TableCell>
                          <div className="flex justify-end gap-1">
                            {Boolean(c.recording_local_path || c.recording_url) && (
                              <>
                                <Button variant="ghost" size="icon" title="Play" onClick={e => { e.stopPropagation(); playRecording(c.call_id as string) }}>
                                  <Play className="h-4 w-4" />
                                </Button>
                                <Button variant="ghost" size="icon" title="Download" onClick={e => { e.stopPropagation(); downloadRecording(c.call_id as string) }}>
                                  <Download className="h-4 w-4" />
                                </Button>
                              </>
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

        {/* Detail panel */}
        <div>
          <Card className="sticky top-20">
            <CardHeader>
              <CardTitle className="flex items-center gap-2"><PhoneCall className="h-4 w-4 text-primary" />Call Details</CardTitle>
              <CardDescription>{selected ? 'Call analysis and outcome' : 'Select a call to inspect'}</CardDescription>
            </CardHeader>
            <CardContent>
              {detailLoading ? <LoadingBlock rows={4} cols={2} /> : selected ? (
                <div className="space-y-4">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-medium text-muted-foreground">STATUS</span>
                    <Badge variant={statusVariant(selected.status as string)}>{selected.status as string}</Badge>
                  </div>
                  <div className="grid grid-cols-2 gap-3">
                    {[
                      ['Duration', `${(selected.duration_seconds as number) || 0}s`],
                      ['Direction', (selected.direction as string) || 'outbound'],
                      ['Cost', `$${((selected.bland_cost as number) || 0).toFixed(4)}`],
                      ['Agent', (selected.agent_name as string) || '—'],
                    ].map(([k, v]) => (
                      <div className="rounded-lg bg-accent/50 p-3">
                        <p className="text-[11px] font-medium text-muted-foreground uppercase">{k}</p>
                        <p className="mt-0.5 text-sm font-semibold">{v}</p>
                      </div>
                    ))}
                  </div>

                  {result && (
                    <div className="border-t border-border/60 pt-4 space-y-4">
                      <div className="flex items-center gap-2">
                        <MessageSquare className="h-4 w-4 text-primary" />
                        <span className="text-sm font-semibold">AI Analysis</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-xs text-muted-foreground">Lead Status</span>
                        <Badge variant={result.lead_status === 'interested' || result.lead_status === 'demo_booked' ? 'success' : 'neutral'}>
                          {String(result.lead_status || '—')}
                        </Badge>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-xs text-muted-foreground">Interest</span>
                        <span className="text-sm font-medium capitalize">{String(result.interest_level || '—')}</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-xs text-muted-foreground">Sentiment</span>
                        <span className="text-sm font-medium capitalize">{String(result.sentiment || '—')}</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-xs text-muted-foreground">Lead Score</span>
                        <span className={cn('font-mono text-lg font-bold', scoreColor((result.lead_score as number) || 0))}>{(result.lead_score as number) || 0}</span>
                      </div>
                      {Boolean(result.demo_requested) && (
                        <div className="flex items-center gap-2 rounded-lg bg-emerald-500/10 p-3 text-sm text-emerald-400">
                          <CheckCircle2 className="h-4 w-4" /> Demo requested
                        </div>
                      )}
                      {Boolean(result.callback_required) && (
                        <div className="flex items-center gap-2 rounded-lg bg-amber-500/10 p-3 text-sm text-amber-400">
                          <XCircle className="h-4 w-4" /> Callback required
                        </div>
                      )}
                      {Boolean(result.summary) && (
                        <div className="rounded-lg bg-accent/50 p-3">
                          <p className="text-[11px] font-medium text-muted-foreground uppercase">Summary</p>
                          <p className="mt-1 text-sm leading-relaxed">{String(result.summary)}</p>
                        </div>
                      )}
                      {Boolean(result.pain_points) && (result.pain_points as string[]).length > 0 && (
                        <div>
                          <p className="mb-1.5 text-[11px] font-medium text-muted-foreground uppercase">Pain Points</p>
                          <ul className="space-y-1">
                            {(result.pain_points as string[]).map((p, i) => (
                              <li key={i} className="flex items-start gap-2 text-sm">
                                <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-primary" />{p}
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                  )}
                </div>
              ) : (
                <EmptyState title="Nothing selected" description="Click a call on the left to view its analysis" />
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}
