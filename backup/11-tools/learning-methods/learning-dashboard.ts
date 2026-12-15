// Learning Dashboard — Full System Tracker
// Run: npx ts-node learning-methods/learning-dashboard.ts
// Uses file-based storage (localStorage not available in Node.js)

import * as fs from 'fs'
import * as path from 'path'

const DATA_FILE = path.join(__dirname, '..', 'tracker', 'dashboard-data.json')

interface DailyEntry {
    date: string
    theoryModule: string
    theoryChapter: string
    codeFolder: string
    codeDescription: string
    dsaProblem: string
    dsaPattern: string
    dsaSolved: boolean
    deepWorkHours: number
    totalHours: number
    energyAvg: number
    focusAvg: number
    activeRecallDone: boolean
    spacedReviewDone: boolean
    interruptions: number
}

interface WeeklySummary {
    weekStart: string
    totalHours: number
    deepHours: number
    chaptersCompleted: number
    dsaSolved: number
    avgEnergy: number
    streakDays: number
}

class LearningDashboard {
    private entries: DailyEntry[] = []
    private storageKey = 'lr_dashboard'

    constructor() {
        this.load()
    }

    addEntry(entry: DailyEntry): void {
        const existing = this.entries.findIndex(e => e.date === entry.date)
        if (existing >= 0) {
            this.entries[existing] = entry
        } else {
            this.entries.push(entry)
        }
        this.entries.sort((a, b) => a.date.localeCompare(b.date))
        this.save()
    }

    getToday(): DailyEntry | undefined {
        const today = new Date().toISOString().split('T')[0]
        return this.entries.find(e => e.date === today)
    }

    getStreak(): number {
        if (this.entries.length === 0) return 0
        let streak = 0
        const today = new Date()
        for (let i = this.entries.length - 1; i >= 0; i--) {
            const entryDate = new Date(this.entries[i].date)
            const diff = Math.round((today.getTime() - entryDate.getTime()) / 86400000)
            if (diff === streak || diff === streak + 1) {
                streak++
            } else if (diff > streak + 1) {
                break
            }
        }
        return streak
    }

    getWeeklySummary(): WeeklySummary {
        const today = new Date()
        const weekAgo = new Date(today)
        weekAgo.setDate(weekAgo.getDate() - 7)
        const weekEntries = this.entries.filter(e => {
            const d = new Date(e.date)
            return d >= weekAgo && d <= today
        })

        return {
            weekStart: weekAgo.toISOString().split('T')[0],
            totalHours: weekEntries.reduce((s, e) => s + e.totalHours, 0),
            deepHours: weekEntries.reduce((s, e) => s + e.deepWorkHours, 0),
            chaptersCompleted: weekEntries.filter(e => e.theoryChapter).length,
            dsaSolved: weekEntries.filter(e => e.dsaSolved).length,
            avgEnergy: weekEntries.length > 0
                ? Math.round(weekEntries.reduce((s, e) => s + e.energyAvg, 0) / weekEntries.length * 10) / 10
                : 0,
            streakDays: this.getStreak()
        }
    }

    getModuleProgress(): Record<string, Set<string>> {
        const progress: Record<string, Set<string>> = {}
        for (const entry of this.entries) {
            if (entry.theoryModule) {
                if (!progress[entry.theoryModule]) progress[entry.theoryModule] = new Set()
                progress[entry.theoryModule].add(entry.theoryChapter)
            }
        }
        return progress
    }

    getDSAByPattern(): Record<string, { solved: number; total: number }> {
        const patternStats: Record<string, { solved: number; total: number }> = {}
        for (const entry of this.entries) {
            if (entry.dsaPattern) {
                if (!patternStats[entry.dsaPattern]) patternStats[entry.dsaPattern] = { solved: 0, total: 0 }
                patternStats[entry.dsaPattern].total++
                if (entry.dsaSolved) patternStats[entry.dsaPattern].solved++
            }
        }
        return patternStats
    }

    printDashboard(): void {
        console.clear()
        console.log('╔══════════════════════════════════════════════╗')
        console.log('║        🧠 LEARNING DASHBOARD                ║')
        console.log('╚══════════════════════════════════════════════╝')
        console.log()

        const streak = this.getStreak()
        const weekly = this.getWeeklySummary()

        // Streak
        const streakBar = '█'.repeat(Math.min(streak, 30)) + '░'.repeat(Math.max(0, 30 - streak))
        console.log(`🔥 Streak: ${streak} days`)
        if (streak >= 7) console.log(`   ${streakBar} 🏆`)
        console.log()

        // Weekly stats
        console.log(`📊 This Week (since ${weekly.weekStart}):`)
        console.log(`   Hours studied:    ${weekly.totalHours.toFixed(1)}`)
        console.log(`   Deep work hours:  ${weekly.deepHours.toFixed(1)}`)
        console.log(`   Chapters done:    ${weekly.chaptersCompleted}`)
        console.log(`   DSA problems:     ${weekly.dsaSolved}`)
        console.log(`   Avg energy:       ${weekly.avgEnergy}/5`)

        // Deep work bar
        const deepBar = '█'.repeat(Math.min(Math.round(weekly.deepHours), 20))
        console.log(`   Deep work:        [${deepBar.padEnd(20, '░')}] ${weekly.deepHours.toFixed(1)}h`)
        console.log()

        // Module progress
        const moduleProgress = this.getModuleProgress()
        const totalModules = Object.keys(moduleProgress).length
        console.log(`📚 Modules touched: ${totalModules}`)
        for (const [mod, chapters] of Object.entries(moduleProgress)) {
            const count = chapters.size
            const bar = '█'.repeat(Math.min(count, 20))
            console.log(`   ${mod}: [${bar.padEnd(20, '░')}] ${count} chapters`)
        }
        console.log()

        // DSA by pattern
        const dsaStats = this.getDSAByPattern()
        if (Object.keys(dsaStats).length > 0) {
            console.log('💻 DSA by Pattern:')
            for (const [pattern, stats] of Object.entries(dsaStats)) {
                const pct = stats.total > 0 ? Math.round(stats.solved / stats.total * 100) : 0
                const bar = '█'.repeat(Math.min(Math.round(pct / 5), 20))
                console.log(`   ${pattern.padEnd(20)} [${bar.padEnd(20, '░')}] ${stats.solved}/${stats.total} (${pct}%)`)
            }
            console.log()
        }

        // Today check
        const today = this.getToday()
        console.log('📋 Today:')
        if (today) {
            console.log(`   Module:     ${today.theoryModule || '—'}`)
            console.log(`   Chapter:    ${today.theoryChapter || '—'}`)
            console.log(`   Code:       ${today.codeDescription || '—'}`)
            console.log(`   DSA:        ${today.dsaProblem || '—'} ${today.dsaSolved ? '✅' : '❌'}`)
            console.log(`   Hours:      ${today.totalHours}`)
            console.log(`   Active rec: ${today.activeRecallDone ? '✅' : '❌'}`)
            console.log(`   Spaced rep: ${today.spacedReviewDone ? '✅' : '❌'}`)
        } else {
            console.log('   No entry yet today')
        }
        console.log()

        // Tips
        console.log('💡 Tips:')
        if (streak > 0 && streak % 7 === 0) console.log('   🎉 Milestone! Do a weekly review.')
        if (weekly.deepHours < 10) console.log('   ⚡ Aim for 10+ deep work hours this week.')
        if (weekly.dsaSolved < 5) console.log('   📝 Solve at least 5 DSA problems this week.')
        console.log()

        console.log('╔══════════════════════════════════════════════╗')
        console.log('║  Run this daily to track progress!          ║')
        console.log('╚══════════════════════════════════════════════╝')
    }

    private load(): void {
        try {
            if (fs.existsSync(DATA_FILE)) {
                const raw = fs.readFileSync(DATA_FILE, 'utf-8')
                this.entries = JSON.parse(raw)
            }
        } catch { /* fresh start */ }
    }

    private save(): void {
        try {
            const dir = path.dirname(DATA_FILE)
            if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true })
            fs.writeFileSync(DATA_FILE, JSON.stringify(this.entries, null, 2), 'utf-8')
        } catch (e) {
            console.error('Save failed:', e)
        }
    }
}

// Example usage
const dashboard = new LearningDashboard()

// Add today's entry
dashboard.addEntry({
    date: new Date().toISOString().split('T')[0],
    theoryModule: '01',
    theoryChapter: '01-python-basics',
    codeFolder: 'languages/python',
    codeDescription: 'Wrote variables, loops, functions, classes from scratch',
    dsaProblem: 'Two Sum',
    dsaPattern: 'Arrays',
    dsaSolved: true,
    deepWorkHours: 2.5,
    totalHours: 4,
    energyAvg: 4,
    focusAvg: 3,
    activeRecallDone: true,
    spacedReviewDone: true,
    interruptions: 2
})

// Simulate a few past entries
const simDates = ['2026-07-19', '2026-07-18', '2026-07-17', '2026-07-16']
for (let i = 0; i < simDates.length; i++) {
    dashboard.addEntry({
        date: simDates[i],
        theoryModule: '01',
        theoryChapter: `chapter-${i + 1}`,
        codeFolder: 'languages/python',
        codeDescription: 'Practice exercises',
        dsaProblem: ['Two Sum', 'Valid Parentheses', 'Max Subarray', 'Contains Duplicate'][i],
        dsaPattern: ['Arrays', 'Stacks', 'DP', 'Hashing'][i],
        dsaSolved: i < 3,
        deepWorkHours: [2, 3, 1.5, 2.5][i],
        totalHours: [3.5, 4, 2.5, 3][i],
        energyAvg: [4, 3, 3, 4][i],
        focusAvg: [3, 4, 2, 3][i],
        activeRecallDone: i % 2 === 0,
        spacedReviewDone: i % 3 === 0,
        interruptions: [1, 3, 0, 2][i]
    })
}

// Show dashboard
dashboard.printDashboard()
