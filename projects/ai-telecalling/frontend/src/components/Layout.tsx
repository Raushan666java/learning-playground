import { useState } from 'react'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import { cn } from '@/lib/utils'
import {
  LayoutDashboard, MessageSquare, Users, Megaphone,
  Bot, Phone, Settings, Activity, Command, Menu, X
} from 'lucide-react'
import { Button } from '@/components/ui/button'
import { ThemeToggle } from '@/components/theme-toggle'

const NAV_GROUPS = [
  {
    title: 'Overview',
    items: [
      { to: '/', label: 'Dashboard', icon: LayoutDashboard, end: true },
      { to: '/chat', label: 'Live Chat', icon: MessageSquare },
      { to: '/calls', label: 'Calls', icon: Phone },
    ],
  },
  {
    title: 'Sales Operations',
    items: [
      { to: '/leads', label: 'Leads', icon: Users },
      { to: '/campaigns', label: 'Campaigns', icon: Megaphone },
      { to: '/agents', label: 'AI Agents', icon: Bot },
    ],
  },
  {
    title: 'System',
    items: [
      { to: '/settings', label: 'Settings', icon: Settings },
    ],
  },
]

export default function Layout() {
  const [mobileOpen, setMobileOpen] = useState(false)
  const location = useLocation()

  // Page title from current route
  const currentItem = NAV_GROUPS.flatMap(g => g.items).find(i => i.end ? location.pathname === i.to : location.pathname.startsWith(i.to))
  const pageTitle = currentItem?.label || 'AI Telecalling'

  const Sidebar = (
    <div className="flex h-full w-64 flex-col border-r border-border bg-card/40">
      {/* Logo */}
      <div className="flex h-16 items-center gap-3 border-b border-border/60 px-5">
        <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-primary to-primary/70 shadow-lg shadow-primary/20">
          <Activity className="h-5 w-5 text-primary-foreground" />
        </div>
        <div className="flex flex-col">
          <span className="text-sm font-semibold tracking-tight leading-none">TeleCall AI</span>
          <span className="text-[11px] text-muted-foreground mt-0.5">Sales Automation Platform</span>
        </div>
      </div>

      {/* Nav */}
      <nav className="flex-1 overflow-y-auto px-3 py-4 space-y-6">
        {NAV_GROUPS.map(group => (
          <div key={group.title}>
            <div className="px-3 mb-2 text-[11px] font-semibold uppercase tracking-widest text-muted-foreground/70">
              {group.title}
            </div>
            <div className="space-y-1">
              {group.items.map(item => (
                <NavLink
                  key={item.to}
                  to={item.to}
                  end={item.end}
                  className={({ isActive }) =>
                    cn(
                      'group flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-all',
                      isActive
                        ? 'bg-primary/10 text-primary shadow-sm'
                        : 'text-muted-foreground hover:bg-accent/50 hover:text-foreground'
                    )
                  }
                >
                  {({ isActive }) => (
                    <>
                      <item.icon className={cn('h-4 w-4', isActive ? 'text-primary' : 'text-muted-foreground group-hover:text-foreground')} />
                      {item.label}
                      {isActive && <div className="ml-auto h-1.5 w-1.5 rounded-full bg-primary" />}
                    </>
                  )}
                </NavLink>
              ))}
            </div>
          </div>
        ))}
      </nav>

      {/* Footer */}
      <div className="border-t border-border/60 p-3">
        <div className="rounded-lg bg-accent/40 p-3">
          <div className="flex items-center gap-2 text-sm font-medium">
            <span className="relative flex h-2 w-2">
              <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75" />
              <span className="relative inline-flex h-2 w-2 rounded-full bg-emerald-500" />
            </span>
            <span>System Online</span>
          </div>
          <p className="mt-1.5 text-[11px] text-muted-foreground">v2.0.0 · Self-hosted stack</p>
        </div>
      </div>
    </div>
  )

  return (
    <div className="flex h-screen overflow-hidden bg-background">
      {/* Desktop sidebar */}
      <aside className="hidden md:block">{Sidebar}</aside>

      {/* Mobile sidebar */}
      {mobileOpen && (
        <div className="fixed inset-0 z-50 md:hidden">
          <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={() => setMobileOpen(false)} />
          <div className="absolute left-0 top-0 h-full animate-slide-in-right">
            {Sidebar}
            <button
              onClick={() => setMobileOpen(false)}
              className="absolute right-3 top-4 rounded-lg p-1.5 text-muted-foreground hover:bg-accent"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>
      )}

      {/* Main */}
      <div className="flex min-w-0 flex-1 flex-col">
        {/* Top bar */}
        <header className="sticky top-0 z-30 flex h-16 items-center gap-4 border-b border-border/60 bg-background/80 px-4 sm:px-6 backdrop-blur-md">
          <button onClick={() => setMobileOpen(true)} className="md:hidden rounded-lg p-2 text-muted-foreground hover:bg-accent">
            <Menu className="h-5 w-5" />
          </button>

          {/* Breadcrumb / page title */}
          <div className="flex items-center gap-1.5 text-sm">
            <span className="hidden sm:inline text-muted-foreground">TeleCall AI</span>
            <span className="hidden sm:inline text-muted-foreground/50">/</span>
            <h1 className="font-semibold flex items-center gap-2">
              <Command className="h-4 w-4 text-primary" />
              {pageTitle}
            </h1>
          </div>

          {/* Right side */}
          <div className="ml-auto flex items-center gap-2 sm:gap-3">
            <ThemeToggle />
            <div className="flex items-center gap-2 rounded-full border border-border bg-card/50 py-1 pl-1 pr-3 shadow-sm">
              <div className="flex h-7 w-7 items-center justify-center rounded-full bg-gradient-to-br from-primary to-primary/70 text-xs font-semibold text-primary-foreground">
                OP
              </div>
              <div className="hidden sm:flex flex-col leading-tight">
                <span className="text-xs font-medium">Operator</span>
                <span className="text-[10px] text-muted-foreground">Admin</span>
              </div>
            </div>
          </div>
        </header>

        {/* Content */}
        <main className="flex-1 overflow-y-auto bg-gradient-to-b from-background via-background to-background/95">
          <div className="mx-auto max-w-7xl p-6 animate-fade-in" key={location.pathname}>
            <Outlet />
          </div>
        </main>
      </div>
    </div>
  )
}
