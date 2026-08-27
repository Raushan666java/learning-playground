import { useState, useEffect } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Input, Label, Textarea, Select, Option } from '@/components/ui/input'
import { Tabs, TabsList, TabsTrigger, TabsContent } from '@/components/ui/tabs'
import { PageHeader, EmptyState, LoadingBlock } from '@/components/shared'
import {
  Table, TableHeader, TableBody, TableHead, TableRow, TableCell
} from '@/components/ui/table'
import { Plus, Zap, Eye, Building2, Package, Bot, X } from 'lucide-react'

const LANGUAGES = [
  ['en', 'English'], ['hi', 'Hindi'], ['ta', 'Tamil'], ['te', 'Telugu'], ['kn', 'Kannada'],
  ['ml', 'Malayalam'], ['mr', 'Marathi'], ['gu', 'Gujarati'], ['bn', 'Bengali'], ['pa', 'Punjabi'],
].map(([v, l]) => <Option key={v} value={v}>{l}</Option>)

export default function Agents() {
  const [agents, setAgents] = useState<Record<string, unknown>[]>([])
  const [companies, setCompanies] = useState<Record<string, unknown>[]>([])
  const [products, setProducts] = useState<Record<string, unknown>[]>([])
  const [showCreate, setShowCreate] = useState(false)
  const [showDetail, setShowDetail] = useState<Record<string, unknown> | null>(null)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [notice, setNotice] = useState<{ type: 'ok' | 'err'; msg: string } | null>(null)
  const [activeTab, setActiveTab] = useState('agents')
  const [form, setForm] = useState({
    name: '', company_id: '', product_id: '', language: 'en', tone: 'professional',
    opening_script: '', questions: '', objection_handling: '', closing_script: '', rules: '', bland_voice: 'maya',
  })
  const [companyForm, setCompanyForm] = useState({ name: '', description: '', website: '' })
  const [productForm, setProductForm] = useState({ company_id: '', name: '', description: '', features: '', pricing: '', benefits: '' })

  const load = async () => {
    setLoading(true)
    try {
      const [a, c, p] = await Promise.all([api.listAgents(), api.listCompanies(), api.listProducts()])
      setAgents(a.agents); setCompanies(c.companies); setProducts(p.products)
    } catch (e) { console.error(e) } finally { setLoading(false) }
  }

  useEffect(() => { load() }, [])

  const handleCreate = async () => {
    if (!form.name.trim()) { setNotice({ type: 'err', msg: 'Agent name is required' }); return }
    setSaving(true); setNotice(null)
    try {
      await api.createAgent({
        name: form.name, company_id: parseInt(form.company_id || String(companies[0]?.id) || '1'),
        product_id: form.product_id ? parseInt(form.product_id) : undefined,
        language: form.language, tone: form.tone, opening_script: form.opening_script,
        questions: form.questions, objection_handling: form.objection_handling,
        closing_script: form.closing_script, rules: form.rules, bland_voice: form.bland_voice,
      })
      setShowCreate(false); setForm({ name: '', company_id: '', product_id: '', language: 'en', tone: 'professional', opening_script: '', questions: '', objection_handling: '', closing_script: '', rules: '', bland_voice: 'maya' })
      setNotice({ type: 'ok', msg: 'Agent created successfully' })
      load()
    } catch (e: unknown) { setNotice({ type: 'err', msg: e instanceof Error ? e.message : 'Create failed' }) }
    finally { setSaving(false) }
  }

  const handleAutoGenerate = async (companyId: number, productId: number) => {
    setNotice(null)
    try {
      const res = await api.autoGenerateAgent({ company_id: companyId, product_id: productId })
      setNotice({ type: 'ok', msg: `Auto-generated agent #${res.id}` })
      load()
    } catch (e: unknown) { setNotice({ type: 'err', msg: e instanceof Error ? e.message : 'Auto-generate failed' }) }
  }

  const handleCreateCompany = async () => {
    if (!companyForm.name.trim()) return
    try {
      await api.createCompany(companyForm)
      setCompanyForm({ name: '', description: '', website: '' })
      load()
    } catch (e) { console.error(e) }
  }

  const handleCreateProduct = async () => {
    if (!productForm.name.trim()) return
    try {
      await api.createProduct({
        company_id: parseInt(productForm.company_id || String(companies[0]?.id) || '1'),
        name: productForm.name, description: productForm.description, features: productForm.features, pricing: productForm.pricing,
      })
      setProductForm({ company_id: '', name: '', description: '', features: '', pricing: '', benefits: '' })
      load()
    } catch (e) { console.error(e) }
  }

  return (
    <div className="space-y-8">
      <PageHeader
        title="AI Agents"
        description="Configure your virtual sales representatives"
        actions={[{ label: 'New Agent', icon: <Plus className="h-4 w-4" />, onClick: () => { setActiveTab('create'); setShowCreate(true) } }]}
      />

      {notice && (
        <div className={`rounded-lg border px-4 py-3 text-sm animate-fade-in ${
          notice.type === 'ok' ? 'border-emerald-500/30 bg-emerald-500/10 text-emerald-400' : 'border-red-500/30 bg-red-500/10 text-red-400'
        }`}>
          {notice.msg}
          <button className="float-right opacity-70 hover:opacity-100" onClick={() => setNotice(null)}>✕</button>
        </div>
      )}

      <Tabs value={activeTab} onValueChange={setActiveTab}>
        <TabsList>
          <TabsTrigger value="agents"><Bot className="mr-2 h-4 w-4" />Agents</TabsTrigger>
          <TabsTrigger value="create" disabled={!showCreate}><Plus className="mr-2 h-4 w-4" />Create</TabsTrigger>
          <TabsTrigger value="companies"><Building2 className="mr-2 h-4 w-4" />Companies</TabsTrigger>
          <TabsTrigger value="products"><Package className="mr-2 h-4 w-4" />Products</TabsTrigger>
        </TabsList>

        {/* Agents List */}
        <TabsContent value="agents">
          {loading ? <LoadingBlock rows={4} cols={6} /> : (
            <Card>
              <CardContent className="p-0">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Agent</TableHead><TableHead>Language</TableHead><TableHead>Tone</TableHead>
                      <TableHead>Voice</TableHead><TableHead>Company</TableHead><TableHead className="text-right">Actions</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {agents.length === 0 ? (
                      <TableRow><TableCell colSpan={6}>
                        <EmptyState title="No agents yet" description="Create an agent to configure its sales script" action={<Button onClick={() => setShowCreate(true)}><Plus className="h-4 w-4" /> New Agent</Button>} />
                      </TableCell></TableRow>
                    ) : agents.map((a, i) => (
                      <TableRow key={i}>
                        <TableCell>
                          <div className="flex items-center gap-3">
                            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-primary to-primary/70 text-sm font-bold text-primary-foreground">
                              {(a.name as string)?.[0]?.toUpperCase()}
                            </div>
                            <div><p className="font-medium">{a.name as string}</p><p className="text-xs text-muted-foreground">#{String(a.id)}</p></div>
                          </div>
                        </TableCell>
                        <TableCell><Badge variant="neutral">{(a.language as string)?.toUpperCase() || 'EN'}</Badge></TableCell>
                        <TableCell className="capitalize">{a.tone as string}</TableCell>
                        <TableCell className="font-mono text-xs">{(a.bland_voice as string) || 'maya'}</TableCell>
                        <TableCell className="text-muted-foreground">{(a.company_name as string) || `#${String(a.company_id)}`}</TableCell>
                        <TableCell>
                          <div className="flex justify-end gap-1">
                            <Button variant="ghost" size="icon" title="View" onClick={() => setShowDetail(a)}><Eye className="h-4 w-4" /></Button>
                            {Boolean(a.company_id) && Boolean(a.product_id) && (
                              <Button variant="ghost" size="icon" title="Auto-generate" onClick={() => handleAutoGenerate(a.company_id as number, a.product_id as number)}>
                                <Zap className="h-4 w-4 text-amber-500" />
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
        </TabsContent>

        {/* Create Agent */}
        <TabsContent value="create">
          {showCreate && <CreateAgentForm
            companies={companies} products={products} form={form} setForm={setForm}
            onSave={handleCreate} onCancel={() => { setShowCreate(false); setActiveTab('agents') }} saving={saving}
          />}
        </TabsContent>

        {/* Companies */}
        <TabsContent value="companies">
          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            <Card>
              <CardHeader><CardTitle>Companies</CardTitle><CardDescription>Business entities your agents represent</CardDescription></CardHeader>
              <CardContent className="space-y-2">
                {companies.length === 0 ? <p className="text-sm text-muted-foreground">No companies yet</p> :
                  companies.map((c, i) => (
                    <div key={i} className="flex items-center justify-between rounded-lg border border-border/60 p-3">
                      <div><p className="font-medium">{c.name as string}</p><p className="text-xs text-muted-foreground">{c.description as string}</p></div>
                    </div>
                  ))}
              </CardContent>
            </Card>
            <Card>
              <CardHeader><CardTitle>Add Company</CardTitle></CardHeader>
              <CardContent className="space-y-3">
                <div className="space-y-1.5"><Label>Company Name *</Label><Input value={companyForm.name} onChange={e => setCompanyForm(p => ({ ...p, name: e.target.value }))} /></div>
                <div className="space-y-1.5"><Label>Description</Label><Input value={companyForm.description} onChange={e => setCompanyForm(p => ({ ...p, description: e.target.value }))} /></div>
                <div className="space-y-1.5"><Label>Website</Label><Input value={companyForm.website} onChange={e => setCompanyForm(p => ({ ...p, website: e.target.value }))} /></div>
                <Button onClick={handleCreateCompany} className="w-full">Add Company</Button>
              </CardContent>
            </Card>
          </div>
        </TabsContent>

        {/* Products */}
        <TabsContent value="products">
          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            <Card>
              <CardHeader><CardTitle>Products</CardTitle><CardDescription>Offerings agents pitch to leads</CardDescription></CardHeader>
              <CardContent className="space-y-2">
                {products.length === 0 ? <p className="text-sm text-muted-foreground">No products yet</p> :
                  products.map((p, i) => (
                    <div key={i} className="rounded-lg border border-border/60 p-3">
                      <div className="flex items-center justify-between">
                        <p className="font-medium">{p.name as string}</p>
                        {Boolean(p.pricing) && <Badge variant="neutral">{p.pricing as string}</Badge>}
                      </div>
                      {Boolean(p.description) && <p className="mt-1 text-xs text-muted-foreground">{p.description as string}</p>}
                    </div>
                  ))}
              </CardContent>
            </Card>
            <Card>
              <CardHeader><CardTitle>Add Product</CardTitle></CardHeader>
              <CardContent className="space-y-3">
                <div className="space-y-1.5">
                  <Label>Company</Label>
                  <Select value={productForm.company_id} onChange={e => setProductForm(p => ({ ...p, company_id: e.target.value }))}>
                    {companies.map(c => <Option key={String(c.id)} value={String(c.id)}>{c.name as string}</Option>)}
                  </Select>
                </div>
                <div className="space-y-1.5"><Label>Product Name *</Label><Input value={productForm.name} onChange={e => setProductForm(p => ({ ...p, name: e.target.value }))} /></div>
                <div className="space-y-1.5"><Label>Description</Label><Input value={productForm.description} onChange={e => setProductForm(p => ({ ...p, description: e.target.value }))} /></div>
                <div className="space-y-1.5"><Label>Features</Label><Textarea rows={2} value={productForm.features} onChange={e => setProductForm(p => ({ ...p, features: e.target.value }))} /></div>
                <div className="space-y-1.5"><Label>Pricing</Label><Input value={productForm.pricing} onChange={e => setProductForm(p => ({ ...p, pricing: e.target.value }))} /></div>
                <Button onClick={handleCreateProduct} className="w-full">Add Product</Button>
              </CardContent>
            </Card>
          </div>
        </TabsContent>
      </Tabs>

      {/* Detail Modal */}
      {showDetail && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={() => setShowDetail(null)} />
          <Card className="relative z-10 w-full max-w-2xl animate-fade-in">
            <CardHeader className="flex-row items-start justify-between space-y-0">
              <div className="flex items-center gap-3">
                <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-gradient-to-br from-primary to-primary/70 text-lg font-bold text-primary-foreground">
                  {(showDetail.name as string)?.[0]?.toUpperCase()}
                </div>
                <div>
                  <CardTitle>{showDetail.name as string}</CardTitle>
                  <CardDescription>Agent configuration</CardDescription>
                </div>
              </div>
              <Button variant="ghost" size="icon" onClick={() => setShowDetail(null)}><X className="h-4 w-4" /></Button>
            </CardHeader>
            <CardContent>
              <div className="flex flex-wrap gap-2 mb-4">
                <Badge variant="neutral">Language: {(showDetail.language as string)?.toUpperCase()}</Badge>
                <Badge variant="neutral">Tone: {showDetail.tone as string}</Badge>
                <Badge variant="neutral">Voice: {(showDetail.bland_voice as string) || 'maya'}</Badge>
              </div>
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                {([
                  ['OPENING SCRIPT', showDetail.opening_script],
                  ['QUESTIONS', showDetail.questions],
                  ['OBJECTION HANDLING', showDetail.objection_handling],
                  ['CLOSING SCRIPT', showDetail.closing_script],
                  ['RULES', showDetail.rules],
                ] as [string, unknown][]).map(([label, val]) =>
                  val ? (
                    <div key={label} className={label === 'RULES' ? 'rounded-lg bg-accent/50 p-3 col-span-2' : 'rounded-lg bg-accent/50 p-3'}>
                      <p className="text-[11px] font-semibold text-muted-foreground">{label}</p>
                      <p className="mt-1 text-sm whitespace-pre-wrap">{String(val)}</p>
                    </div>
                  ) : null
                )}
              </div>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  )
}

function CreateAgentForm({ companies, products, form, setForm, onSave, onCancel, saving }: {
  companies: Record<string, unknown>[]; products: Record<string, unknown>[]
  form: { name: string; company_id: string; product_id: string; language: string; tone: string; opening_script: string; questions: string; objection_handling: string; closing_script: string; rules: string; bland_voice: string }
  setForm: React.Dispatch<React.SetStateAction<{ name: string; company_id: string; product_id: string; language: string; tone: string; opening_script: string; questions: string; objection_handling: string; closing_script: string; rules: string; bland_voice: string }>>
  onSave: () => void; onCancel: () => void; saving: boolean
}) {
  return (
    <Card className="animate-fade-in">
      <CardHeader>
        <CardTitle>Create AI Agent</CardTitle>
        <CardDescription>Define the sales personality and conversation flow</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <div className="space-y-1.5"><Label>Agent Name *</Label><Input value={form.name} onChange={e => setForm({ ...form, name: e.target.value })} /></div>
          <div className="space-y-1.5"><Label>Company</Label>
            <Select value={form.company_id} onChange={e => setForm({ ...form, company_id: e.target.value })}>
              {companies.map(c => <Option key={String(c.id)} value={String(c.id)}>{c.name as string}</Option>)}
            </Select>
          </div>
          <div className="space-y-1.5"><Label>Product</Label>
            <Select value={form.product_id} onChange={e => setForm({ ...form, product_id: e.target.value })}>
              <Option value="">None</Option>
              {products.map(p => <Option key={String(p.id)} value={String(p.id)}>{p.name as string}</Option>)}
            </Select>
          </div>
          <div className="space-y-1.5"><Label>Language</Label>
            <Select value={form.language} onChange={e => setForm({ ...form, language: e.target.value })}>{LANGUAGES}</Select>
          </div>
          <div className="space-y-1.5"><Label>Tone</Label>
            <Select value={form.tone} onChange={e => setForm({ ...form, tone: e.target.value })}>
              <Option value="professional">Professional</Option><Option value="friendly">Friendly</Option><Option value="assertive">Assertive</Option>
            </Select>
          </div>
          <div className="space-y-1.5"><Label>Voice</Label><Input value={form.bland_voice} onChange={e => setForm({ ...form, bland_voice: e.target.value })} /></div>
        </div>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div className="space-y-1.5"><Label>Opening Script</Label><Textarea rows={3} value={form.opening_script} onChange={e => setForm({ ...form, opening_script: e.target.value })} /></div>
          <div className="space-y-1.5"><Label>Questions</Label><Textarea rows={3} value={form.questions} onChange={e => setForm({ ...form, questions: e.target.value })} /></div>
          <div className="space-y-1.5"><Label>Objection Handling</Label><Textarea rows={3} value={form.objection_handling} onChange={e => setForm({ ...form, objection_handling: e.target.value })} /></div>
          <div className="space-y-1.5"><Label>Closing Script</Label><Textarea rows={3} value={form.closing_script} onChange={e => setForm({ ...form, closing_script: e.target.value })} /></div>
        </div>
        <div className="flex justify-end gap-2">
          <Button variant="ghost" onClick={onCancel}>Cancel</Button>
          <Button onClick={onSave} loading={saving}><Plus className="h-4 w-4" /> Create Agent</Button>
        </div>
      </CardContent>
    </Card>
  )
}
