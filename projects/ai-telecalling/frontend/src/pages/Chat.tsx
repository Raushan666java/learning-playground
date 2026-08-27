import { useState, useEffect, useRef } from 'react'
import { api } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { PageHeader, EmptyState, Skeleton } from '@/components/shared'
import { Send, Bot, User, Trash2, Sparkles, Loader2 } from 'lucide-react'
import { cn } from '@/lib/utils'

interface ChatMsg {
  role: 'user' | 'assistant'
  content: string
  state?: string
  score?: number
  tools?: string[]
}

export default function ChatPage() {
  const [agents, setAgents] = useState<Record<string, unknown>[]>([])
  const [agentId, setAgentId] = useState<string>('')
  const [messages, setMessages] = useState<ChatMsg[]>([])
  const [input, setInput] = useState('')
  const [sending, setSending] = useState(false)
  const [loadingAgents, setLoadingAgents] = useState(true)
  const bottomRef = useRef<HTMLDivElement>(null)

  const currentAgent = agents.find(a => String(a.id) === agentId)

  useEffect(() => {
    api.listAgents().then(d => {
      setAgents(d.agents)
      if (d.agents.length) setAgentId(String(d.agents[0].id))
    }).catch(console.error).finally(() => setLoadingAgents(false))
  }, [])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, sending])

  const send = async () => {
    if (!input.trim() || !agentId || sending) return
    const text = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', content: text }])
    setSending(true)

    try {
      const allMessages = [...messages, { role: 'user', content: text }].map(m => ({
        role: m.role, content: m.content,
      }))
      const res = await api.chat({
        agent_config_id: parseInt(agentId),
        messages: allMessages,
        customer_name: 'Test User',
      })
      setMessages(prev => [...prev, {
        role: 'assistant', content: res.reply,
        state: res.current_state, score: res.lead_score, tools: res.tools_called,
      }])
    } catch (e: unknown) {
      setMessages(prev => [...prev, {
        role: 'assistant', content: `Error: ${e instanceof Error ? e.message : 'Unknown error'}`,
      }])
    } finally {
      setSending(false)
    }
  }

  if (loadingAgents) return <Skeleton className="h-[60vh]" />

  return (
    <div className="space-y-8">
      <PageHeader
        title="Live Chat Test"
        description="Interact with your AI agents and watch the conversation state machine"
        actions={[
          { label: 'Clear', icon: <Trash2 className="h-4 w-4" />, variant: 'outline', onClick: () => setMessages([]), disabled: messages.length === 0 },
        ]}
      />

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        {/* Main chat */}
        <Card className="lg:col-span-2 flex h-[calc(100vh-220px)] min-h-[480px] flex-col">
          {/* Chat header with agent selector */}
          <CardHeader className="border-b border-border/60 pb-3">
            <div className="flex flex-wrap items-center gap-3">
              <select
                value={agentId}
                onChange={e => { setAgentId(e.target.value); setMessages([]) }}
                className="h-9 rounded-lg border border-border bg-background px-3 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-primary/40"
              >
                {agents.length === 0 && <option value="">No agents — create one first</option>}
                {agents.map(a => (
                  <option key={String(a.id)} value={String(a.id)}>{a.name as string} ({a.language as string})</option>
                ))}
              </select>
              <div className="ml-auto flex items-center gap-2 text-xs text-muted-foreground">
                <Sparkles className="h-3.5 w-3.5 text-primary" />
                9-state conversation machine
              </div>
            </div>
          </CardHeader>

          {/* Messages */}
          <div className="flex-1 overflow-y-auto p-5 space-y-4">
            {messages.length === 0 ? (
              <div className="flex flex-col items-center justify-center h-full text-center">
                <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-primary/10">
                  <Bot className="h-8 w-8 text-primary" />
                </div>
                <p className="font-medium text-muted-foreground">Start a conversation</p>
                <p className="mt-1 max-w-xs text-sm text-muted-foreground/70">
                  The agent will guide the call through introduction, discovery, qualification and closing states.
                </p>
              </div>
            ) : messages.map((m, i) => (
              <div key={i} className={cn('flex gap-3 animate-fade-in', m.role === 'user' ? 'justify-end' : 'justify-start')}>
                {m.role === 'assistant' && (
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-primary/10 text-primary">
                    <Bot className="h-4 w-4" />
                  </div>
                )}
                <div className={cn('max-w-[75%] rounded-xl px-4 py-3', 
                  m.role === 'user' ? 'bg-primary text-primary-foreground rounded-br-sm' : 'bg-accent text-foreground rounded-bl-sm'
                )}>
                  <p className="text-sm whitespace-pre-wrap leading-relaxed">{m.content}</p>
                  {m.state && (
                    <div className={cn('mt-2 flex flex-wrap items-center gap-2 text-xs',
                      m.role === 'user' ? 'text-primary-foreground/80' : 'text-muted-foreground')}>
                      <Badge variant={m.role === 'user' ? 'outline' : 'default'}>{m.state}</Badge>
                      <span>Score: {m.score}</span>
                      {m.tools && m.tools.length > 0 && (
                        <span className="text-[11px]">⚡ {m.tools.join(', ')}</span>
                      )}
                    </div>
                  )}
                </div>
                {m.role === 'user' && (
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-muted text-muted-foreground">
                    <User className="h-4 w-4" />
                  </div>
                )}
              </div>
            ))}
            {sending && (
              <div className="flex gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary/10 text-primary">
                  <Bot className="h-4 w-4" />
                </div>
                <div className="rounded-xl bg-accent px-4 py-3">
                  <div className="flex items-center gap-2 text-xs text-muted-foreground">
                    <Loader2 className="h-3.5 w-3.5 animate-spin" />
                    Agent is thinking...
                  </div>
                </div>
              </div>
            )}
            <div ref={bottomRef} />
          </div>

          {/* Input */}
          <div className="border-t border-border/60 p-4">
            <div className="flex gap-2">
              <input
                value={input}
                onChange={e => setInput(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && send()}
                placeholder={agentId ? 'Type a message...' : 'Select an agent first'}
                disabled={!agentId || sending}
                className="flex-1 rounded-lg border border-border bg-background px-4 py-2.5 text-sm transition-colors focus:outline-none focus:ring-2 focus:ring-primary/40 disabled:opacity-50"
              />
              <Button onClick={send} disabled={!input.trim() || !agentId || sending} className="px-4">
                {sending ? <Loader2 className="h-4 w-4 animate-spin" /> : <Send className="h-4 w-4" />}
                <span className="hidden sm:inline">Send</span>
              </Button>
            </div>
          </div>
        </Card>

        {/* Agent details panel */}
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Active Agent</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              {currentAgent ? (
                <>
                  <div className="flex items-center gap-3">
                    <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-gradient-to-br from-primary to-primary/70 text-lg font-bold text-primary-foreground">
                      {(currentAgent.name as string)?.[0]?.toUpperCase() || 'A'}
                    </div>
                    <div>
                      <p className="font-semibold">{currentAgent.name as string}</p>
                      <p className="text-xs text-muted-foreground">{(currentAgent.tone as string) || 'professional'} tone</p>
                    </div>
                  </div>
                  <div className="flex flex-wrap gap-2">
                    <Badge variant="neutral">{(currentAgent.language as string) || 'en'}</Badge>
                    <Badge variant="neutral">Voice: {(currentAgent.bland_voice as string) || 'maya'}</Badge>
                  </div>
                  {currentAgent.opening_script && (
                    <div className="rounded-lg bg-accent/50 p-3">
                      <p className="text-xs font-semibold text-muted-foreground mb-1">OPENING SCRIPT</p>
                      <p className="text-sm">{currentAgent.opening_script as string}</p>
                    </div>
                  )}
                </>
              ) : (
                <EmptyState title="No agent selected" description="Select an agent to view its configuration" />
              )}
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Conversation States</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-1.5 text-sm">
                {['INTRODUCTION', 'IDENTIFY_CUSTOMER', 'DISCOVER_NEED', 'QUALIFY', 'HANDLE_OBJECTION', 'BOOK_DEMO', 'CALL_ENDED'].map((st, i) => (
                  <div key={st} className="flex items-center gap-2 rounded-lg px-2 py-1.5 hover:bg-accent/50">
                    <span className="flex h-5 w-5 items-center justify-center rounded-full bg-muted text-[10px] font-semibold text-muted-foreground">{i + 1}</span>
                    <span className="font-mono text-xs">{st}</span>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}
