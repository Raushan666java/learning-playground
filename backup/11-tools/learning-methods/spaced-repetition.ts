// SM-2 Algorithm — Spaced Repetition Scheduler
// Based on the algorithm behind Anki
// Run: npx ts-node learning-methods/spaced-repetition.ts
// Uses file-based storage (localStorage not available in Node.js)

import * as fs from 'fs'
import * as path from 'path'

const DATA_FILE = path.join(__dirname, '..', 'tracker', 'spaced-rep-data.json')

interface Card {
    id: string
    question: string
    answer: string
    topic: string
    ease: number        // 1.3 - 2.5 (higher = easier)
    interval: number    // days until next review
    repetitions: number // times answered correctly in a row
    nextReview: Date    // when to review next
    lastRating: number  // 0-5 (SM-2 rating)
}

interface ReviewSession {
    date: Date
    cardsDue: Card[]
    cardsReviewed: { cardId: string; rating: number }[]
}

class SpacedRepetition {
    private cards: Map<string, Card> = new Map()
    private sessions: ReviewSession[] = []
    private storageKey = 'lr_spaced_repetition'

    constructor() {
        this.load()
    }

    addCard(question: string, answer: string, topic: string): Card {
        const card: Card = {
            id: crypto.randomUUID ? crypto.randomUUID() : `${Date.now()}_${Math.random()}`,
            question,
            answer,
            topic,
            ease: 2.5,
            interval: 0,
            repetitions: 0,
            nextReview: new Date(),
            lastRating: 0
        }
        this.cards.set(card.id, card)
        this.save()
        return card
    }

    getDueCards(topic?: string): Card[] {
        const now = new Date()
        return Array.from(this.cards.values())
            .filter(c => c.nextReview <= now)
            .filter(c => !topic || c.topic === topic)
            .sort((a, b) => a.nextReview.getTime() - b.nextReview.getTime())
    }

    getCardsByTopic(topic: string): Card[] {
        return Array.from(this.cards.values()).filter(c => c.topic === topic)
    }

    // SM-2 Rating:
    // 0 = forgot, 1 = barely remember, 2 = difficult, 3 = moderate, 4 = easy, 5 = perfect
    reviewCard(cardId: string, rating: number): Card {
        const card = this.cards.get(cardId)
        if (!card) throw new Error(`Card ${cardId} not found`)

        card.lastRating = rating

        if (rating < 3) {
            // Failed — reset
            card.repetitions = 0
            card.interval = 1
        } else {
            // Passed
            switch (card.repetitions) {
                case 0: card.interval = 1; break
                case 1: card.interval = 6; break
                default: card.interval = Math.round(card.interval * card.ease); break
            }
            card.repetitions++
        }

        // SM-2 ease factor adjustment
        card.ease = Math.max(1.3,
            card.ease + (0.1 - (5 - rating) * (0.08 + (5 - rating) * 0.02))
        )

        const nextDate = new Date()
        nextDate.setDate(nextDate.getDate() + card.interval)
        card.nextReview = nextDate

        this.save()
        return card
    }

    startSession(): ReviewSession {
        const session: ReviewSession = {
            date: new Date(),
            cardsDue: this.getDueCards(),
            cardsReviewed: []
        }
        this.sessions.push(session)
        return session
    }

    getStats(): { totalCards: number; dueToday: number; avgEase: number; topics: Record<string, number> } {
        const cards = Array.from(this.cards.values())
        const topics: Record<string, number> = {}
        for (const c of cards) {
            topics[c.topic] = (topics[c.topic] || 0) + 1
        }
        return {
            totalCards: cards.length,
            dueToday: this.getDueCards().length,
            avgEase: cards.reduce((s, c) => s + c.ease, 0) / (cards.length || 1),
            topics
        }
    }

    private load(): void {
        try {
            if (fs.existsSync(DATA_FILE)) {
                const raw = fs.readFileSync(DATA_FILE, 'utf-8')
                const parsed = JSON.parse(raw)
                this.cards = new Map(Object.entries(parsed.cards || {}))
                for (const card of this.cards.values()) {
                    card.nextReview = new Date(card.nextReview)
                }
            }
        } catch { /* fresh start */ }
    }

    private save(): void {
        try {
            const dir = path.dirname(DATA_FILE)
            if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true })
            const data = { cards: Object.fromEntries(this.cards) }
            fs.writeFileSync(DATA_FILE, JSON.stringify(data, null, 2), 'utf-8')
        } catch (e) {
            console.error('Save failed:', e)
        }
    }
}

// Example usage
const sr = new SpacedRepetition()

// Add cards
sr.addCard('What is the SM-2 algorithm?', 'Spaced repetition algorithm that schedules reviews based on performance ratings (0-5)', 'Learning Methods')
sr.addCard('What is active recall?', 'Forcing your brain to retrieve information instead of passively re-reading', 'Learning Methods')
sr.addCard('What is the OODA loop?', 'Observe, Orient, Decide, Act — a decision-making cycle for learning', 'Learning Methods')
sr.addCard('What is gradient descent?', 'Optimization algorithm that iteratively adjusts parameters to minimize loss', 'Machine Learning')
sr.addCard('What is a transformer?', 'Neural architecture using self-attention, encoder-decoder with multi-head attention', 'Deep Learning')

// Review session
const session = sr.startSession()
console.log(`\n📚 Review Session — ${session.date.toDateString()}`)
console.log(`Cards due: ${session.cardsDue.length}\n`)

// Simulate reviewing
for (const card of session.cardsDue) {
    const rating = Math.floor(Math.random() * 3) + 3 // Simulate rating 3-5
    const updated = sr.reviewCard(card.id, rating)
    console.log(`  ${card.question}`)
    console.log(`  → Rating: ${rating}/5, Next review: ${updated.nextReview.toDateString()}\n`)
}

// Stats
const stats = sr.getStats()
console.log('📊 Stats:')
console.log(`  Total cards: ${stats.totalCards}`)
console.log(`  Due today: ${stats.dueToday}`)
console.log(`  Avg ease: ${stats.avgEase.toFixed(2)}`)
console.log(`  Topics: ${JSON.stringify(stats.topics)}`)
