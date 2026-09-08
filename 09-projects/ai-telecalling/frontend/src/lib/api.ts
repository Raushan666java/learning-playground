const BASE = '/api'

async function request<T>(path: string, opts?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...opts?.headers },
    ...opts,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error(err.detail || `HTTP ${res.status}`)
  }
  return res.json()
}

async function upload<T>(path: string, file: File): Promise<T> {
  const fd = new FormData()
  fd.append('file', file)
  const res = await fetch(`${BASE}${path}`, { method: 'POST', body: fd })
  if (!res.ok) throw new Error(`Upload failed: ${res.status}`)
  return res.json()
}

export const api = {
  // Dashboard
  dashboard: () => request<{ stats: Record<string, unknown> }>('/dashboard'),
  costAnalytics: () => request<Record<string, unknown>[]>('/analytics/costs'),
  agentAnalytics: () => request<{ agents: Record<string, unknown>[] }>('/analytics/agents'),
  dailyCosts: () => request<Record<string, unknown>[]>('/analytics/daily'),

  // Agents
  listAgents: (companyId?: number) =>
    request<{ agents: Record<string, unknown>[] }>(`/agents${companyId ? `?company_id=${companyId}` : ''}`),
  getAgent: (id: number) => request<Record<string, unknown>>(`/agents/${id}`),
  createAgent: (data: Record<string, unknown>) =>
    request<{ id: number; status: string }>('/agents', { method: 'POST', body: JSON.stringify(data) }),
  autoGenerateAgent: (params: {
    company_id: number; product_id: number;
    target_customer_id?: number; language?: string; tone?: string;
  }) => request<{ id: number; config: Record<string, unknown> }>('/agents/auto-generate?' + new URLSearchParams(
    Object.entries(params).map(([k, v]) => [k, String(v)])
  ), { method: 'POST' }),

  // Companies
  listCompanies: () => request<{ companies: Record<string, unknown>[] }>('/companies'),
  createCompany: (data: Record<string, unknown>) =>
    request<{ id: number; status: string }>('/companies', { method: 'POST', body: JSON.stringify(data) }),

  // Products
  listProducts: (companyId?: number) =>
    request<{ products: Record<string, unknown>[] }>(`/products${companyId ? `?company_id=${companyId}` : ''}`),
  createProduct: (data: Record<string, unknown>) =>
    request<{ id: number; status: string }>('/products', { method: 'POST', body: JSON.stringify(data) }),

  // Leads
  listLeads: (params?: { status?: string; limit?: number; offset?: number }) => {
    const q = new URLSearchParams()
    if (params?.status) q.set('status', params.status)
    if (params?.limit) q.set('limit', String(params.limit))
    if (params?.offset) q.set('offset', String(params.offset))
    return request<{ leads: Record<string, unknown>[]; count: number }>(`/leads?${q}`)
  },
  createLead: (data: Record<string, unknown>) =>
    request<{ id: number; status: string }>('/leads', { method: 'POST', body: JSON.stringify(data) }),
  updateLead: (phone: string, data: Record<string, unknown>) =>
    request<{ status: string }>(`/leads/${encodeURIComponent(phone)}`, { method: 'PUT', body: JSON.stringify(data) }),
  importLeads: (file: File) => upload<{ total_rows: number; inserted: number }>('/leads/import', file),

  // Campaigns
  listCampaigns: () => request<{ campaigns: Record<string, unknown>[] }>('/campaigns'),
  getCampaign: (id: number) => request<Record<string, unknown>>(`/campaigns/${id}`),
  createCampaign: (data: Record<string, unknown>) =>
    request<{ id: number; status: string; total: number }>('/campaigns', { method: 'POST', body: JSON.stringify(data) }),
  startCampaign: (id: number) => request<{ status: string }>(`/campaigns/${id}/start`, { method: 'POST' }),
  pauseCampaign: (id: number) => request<{ status: string }>(`/campaigns/${id}/pause`, { method: 'POST' }),
  resumeCampaign: (id: number) => request<{ status: string }>(`/campaigns/${id}/resume`, { method: 'POST' }),

  // Calls
  listCalls: (limit = 50, offset = 0) =>
    request<{ calls: Record<string, unknown>[]; count: number }>(`/calls?limit=${limit}&offset=${offset}`),
  getCall: (callId: string) => request<{ call: Record<string, unknown>; result: Record<string, unknown> | null }>(`/calls/${callId}`),
  makeCall: (data: Record<string, unknown>) =>
    request<{ call_id: string; status: string; message: string }>('/calls', { method: 'POST', body: JSON.stringify(data) }),
  recording: (callId: string) => `${BASE}/recordings/${callId}`,

  // Chat
  chat: (data: Record<string, unknown>) =>
    request<{ reply: string; current_state: string; lead_score: number; tools_called: string[] }>('/chat', {
      method: 'POST', body: JSON.stringify(data),
    }),

  // Knowledge
  listKnowledge: (agentConfigId: number) =>
    request<{ entries: Record<string, unknown>[]; count: number }>(`/knowledge?agent_config_id=${agentConfigId}`),
  createKnowledge: (data: Record<string, unknown>) =>
    request<{ id: number; status: string }>('/knowledge', { method: 'POST', body: JSON.stringify(data) }),

  // Health
  health: () => request<Record<string, unknown>>('/health'),
}
