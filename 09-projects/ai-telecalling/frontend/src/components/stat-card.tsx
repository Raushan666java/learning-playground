import { cn } from '@/lib/utils'
import { Card, CardContent } from '@/components/ui/card'

export function StatCard({ label, value, delta, icon, color }: {
  label: string
  value: string | number
  delta?: string
  icon?: React.ReactNode
  color?: 'blue' | 'green' | 'yellow' | 'red' | 'purple'
}) {
  const colorClasses = {
    blue: 'bg-blue-500/10 text-blue-500',
    green: 'bg-emerald-500/10 text-emerald-500',
    yellow: 'bg-amber-500/10 text-amber-500',
    red: 'bg-red-500/10 text-red-500',
    purple: 'bg-purple-500/10 text-purple-500',
  }
  return (
    <Card>
      <CardContent className="p-5">
        <div className="flex items-start justify-between">
          <div className="space-y-1.5">
            <p className="text-[13px] font-medium text-muted-foreground">{label}</p>
            <p className="text-2xl font-bold tracking-tight">{value}</p>
            {delta && <p className="text-xs font-medium text-emerald-500">{delta}</p>}
          </div>
          {icon && (
            <div className={cn('flex h-10 w-10 items-center justify-center rounded-lg', colorClasses[color || 'blue'])}>
              {icon}
            </div>
          )}
        </div>
      </CardContent>
    </Card>
  )
}

export function KPI({ label, value, sublabel }: { label: string; value: string | number; sublabel?: string }) {
  return (
    <Card>
      <CardContent className="flex flex-col p-4">
        <span className="text-[13px] font-medium text-muted-foreground">{label}</span>
        <span className="mt-1 text-xl font-bold">{value}</span>
        {sublabel && <span className="mt-0.5 text-[11px] text-muted-foreground">{sublabel}</span>}
      </CardContent>
    </Card>
  )
}
