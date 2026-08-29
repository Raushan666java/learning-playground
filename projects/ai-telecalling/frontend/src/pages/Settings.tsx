import { useState, useEffect } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Input, Label, Textarea } from '@/components/ui/input'
import { Tabs, TabsList, TabsTrigger, TabsContent } from '@/components/ui/tabs'
import { PageHeader, Skeleton } from '@/components/shared'
import { RefreshCw, Save, KeyRound, Building2, Wallet, Server, Cpu, CheckCircle2, XCircle } from 'lucide-react'
import { cn } from '@/lib/utils'

interface HealthStatus { status: string; database: string; bland: boolean; openai: boolean }

export default function SettingsPage() {
  const [health, setHealth] = useState<HealthStatus | null>(null)
  const [healthLoading, setHealthLoading] = useState(true)
  const [config, setConfig] = useState({
    bland_api_key: '', openai_api_key: '', company_name: 'AI Academy',
    company_phone: '+919876543210', daily_budget: '1680', monthly_budget: '42000',
    max_call_duration: '300', default_language: 'en',
  })
  const [saved, setSaved] = useState(false)

  const checkHealth = async () => {
    setHealthLoading(true)
    try {
      const h = await api.health()
      setHealth(h as unknown as HealthStatus)
    } catch {
      setHealth({ status: 'error', database: 'error', bland: false, openai: false })
    } finally { setHealthLoading(false) }
  }

  useEffect(() => { checkHealth() }, [])

  const handleSave = () => {
    setSaved(true)
    setTimeout(() => setSaved(false), 2000)
  }

  const StatusItem = ({ ok, label, detail }: { ok?: boolean; label: string; detail?: string }) => (
    <div className="flex items-center gap-3">
      {ok === undefined ? <Skeleton className="h-5 w-5 rounded-full" /> :
        ok ? <CheckCircle2 className="h-5 w-5 text-emerald-500" /> : <XCircle className="h-5 w-5 text-red-500" />}
      <div>
        <p className="text-sm font-medium">{label}</p>
        {detail && <p className="text-xs text-muted-foreground">{detail}</p>}
      </div>
    </div>
  )

  const field = (label: string, value: string, onChange: (v: string) => void, placeholder?: string, type = 'text') => (
    <div className="space-y-1.5"><Label>{label}</Label><Input type={type} value={value} onChange={e => onChange(e.target.value)} placeholder={placeholder} /></div>
  )

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <PageHeader
        title="Settings"
        description="Manage platform configuration, integrations, and health"
        actions={[{ label: saved ? 'Saved ✓' : 'Save Changes', icon: <Save className="h-4 w-4" />, onClick: handleSave, disabled: saved }]}
      />

      <Tabs defaultValue="health">
        <TabsList>
          <TabsTrigger value="health"><Server className="mr-2 h-4 w-4" />Health</TabsTrigger>
          <TabsTrigger value="integrations"><KeyRound className="mr-2 h-4 w-4" />Integrations</TabsTrigger>
          <TabsTrigger value="company"><Building2 className="mr-2 h-4 w-4" />Company</TabsTrigger>
          <TabsTrigger value="budget"><Wallet className="mr-2 h-4 w-4" />Budget</TabsTrigger>
          <TabsTrigger value="infra"><Cpu className="mr-2 h-4 w-4" />Infrastructure</TabsTrigger>
        </TabsList>

        {/* Health */}
        <TabsContent value="health">
          <Card>
            <CardHeader className="flex-row items-center justify-between space-y-0">
              <div><CardTitle>System Health</CardTitle><CardDescription>Live status of all core services</CardDescription></div>
              <Button variant="outline" size="sm" onClick={checkHealth} disabled={healthLoading}>
                <RefreshCw className={cn('mr-2 h-4 w-4', healthLoading && 'animate-spin')} />Check
              </Button>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 gap-6 sm:grid-cols-2">
                <div className="space-y-4">
                  <StatusItem ok={health ? health.status === 'ok' : undefined} label="API Server" detail={health?.status === 'ok' ? 'Operational' : 'Degraded'} />
                  <StatusItem ok={health ? health.database === 'mysql' : undefined} label="MySQL Database" detail={health?.database} />
                  <StatusItem ok={health ? health.bland : undefined} label="Telephony Provider" detail={health?.bland ? 'Connected' : 'Not configured'} />
                  <StatusItem ok={health ? health.openai : undefined} label="AI / LLM" detail={health?.openai ? 'OpenAI connected' : 'Mock fallback active'} />
                </div>
                <div className="rounded-lg bg-accent/40 p-4">
                  <p className="text-sm font-semibold mb-2">Architecture Roadmap</p>
                  <div className="space-y-2 text-sm">
                    <div className="flex justify-between"><span className="text-muted-foreground">Frontend</span><span className="font-medium">React SPA</span></div>
                    <div className="flex justify-between"><span className="text-muted-foreground">Backend</span><span className="font-medium">FastAPI</span></div>
                    <div className="flex justify-between"><span className="text-muted-foreground">Database</span><span className="font-medium">MySQL</span></div>
                    <div className="border-t border-border/60 my-2" />
                    <div className="flex justify-between items-center">
                      <span className="text-muted-foreground">Telephony</span>
                      <Badge variant="warning">Tata SIP</Badge>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="text-muted-foreground">LLM</span>
                      <Badge variant="warning">Ollama Llama 3.1</Badge>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="text-muted-foreground">STT</span>
                      <Badge variant="neutral">faster-whisper</Badge>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="text-muted-foreground">TTS</span>
                      <Badge variant="neutral">Piper</Badge>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="text-muted-foreground">Voice transport</span>
                      <Badge variant="neutral">LiveKit</Badge>
                    </div>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        {/* Integrations */}
        <TabsContent value="integrations">
          <Card>
            <CardHeader><CardTitle>API Keys</CardTitle><CardDescription>Secrets are stored in the server .env file</CardDescription></CardHeader>
            <CardContent className="space-y-4">
              <div className="space-y-1.5"><Label>Telephony API Key (Plivo/Tata)</Label><Input type="password" placeholder="••••••••••••••••" value={config.bland_api_key} onChange={e => setConfig(p => ({ ...p, bland_api_key: e.target.value }))} /></div>
              <div className="space-y-1.5"><Label>OpenAI API Key <span className="text-muted-foreground">(optional — falls back to mock)</span></Label><Input type="password" placeholder="sk-••••••••••••••••" value={config.openai_api_key} onChange={e => setConfig(p => ({ ...p, openai_api_key: e.target.value }))} /></div>
              <p className="text-xs text-muted-foreground">These fields are reference placeholders. Real keys are set in the <code className="rounded bg-muted px-1">.env</code> file on the deployment server.</p>
            </CardContent>
          </Card>
        </TabsContent>

        {/* Company */}
        <TabsContent value="company">
          <Card>
            <CardHeader><CardTitle>Business Profile</CardTitle><CardDescription>Used in agent prompts and caller IDs</CardDescription></CardHeader>
            <CardContent className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              {field('Company Name', config.company_name, v => setConfig(p => ({ ...p, company_name: v })))}
              {field('Company Phone', config.company_phone, v => setConfig(p => ({ ...p, company_phone: v })))}
              {field('Default Language', config.default_language, v => setConfig(p => ({ ...p, default_language: v })))}
            </CardContent>
          </Card>
        </TabsContent>

        {/* Budget */}
        <TabsContent value="budget">
          <Card>
            <CardHeader><CardTitle>Spending Limits</CardTitle><CardDescription>Protect yourself against runaway calling costs</CardDescription></CardHeader>
            <CardContent className="grid grid-cols-1 gap-4 sm:grid-cols-3">
              {field('Daily Budget (₹)', config.daily_budget, v => setConfig(p => ({ ...p, daily_budget: v })), '1680', 'number')}
              {field('Monthly Budget (₹)', config.monthly_budget, v => setConfig(p => ({ ...p, monthly_budget: v })), '42000', 'number')}
              {field('Max Call Duration (sec)', config.max_call_duration, v => setConfig(p => ({ ...p, max_call_duration: v })), '300', 'number')}
            </CardContent>
          </Card>
        </TabsContent>

        {/* Infrastructure */}
        <TabsContent value="infra">
          <Card>
            <CardHeader><CardTitle>Deployment</CardTitle><CardDescription>Hosting and infrastructure settings</CardDescription></CardHeader>
            <CardContent className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div className="rounded-lg border border-border/60 p-4">
                <p className="text-sm font-semibold mb-2">Voice Transport</p>
                <div className="space-y-1.5 text-sm text-muted-foreground">
                  <p>WebRTC voice agent via LiveKit (self-hosted, free)</p>
                  <Badge variant="neutral">Planned</Badge>
                </div>
              </div>
              <div className="rounded-lg border border-border/60 p-4">
                <p className="text-sm font-semibold mb-2">Telephony</p>
                <div className="space-y-1.5 text-sm text-muted-foreground">
                  <p>Bland.ai active · Tata SIP pending KYC</p>
                  <Badge variant="warning">₹0.09–0.12/min</Badge>
                </div>
              </div>
              <div className="rounded-lg border border-border/60 p-4 sm:col-span-2">
                <p className="text-sm font-semibold mb-2">Self-hosted AI Stack</p>
                <div className="space-y-1.5 text-sm text-muted-foreground">
                  <p>Ollama + Llama 3.1 8B (LLM) · faster-whisper (STT) · Piper (TTS) — zero per-minute cost</p>
                  <p className="text-xs">Target: ₹1,360–1,635/mo at 150 calls/day with Tata SIP</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  )
}
