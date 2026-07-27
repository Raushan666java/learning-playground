// Pattern: Min-Heap (Top k Recent Tweets)
// Problem: Design Twitter (LeetCode 355)

class Twitter {
    private tweets: Map<number, [number, number][]> // userId -> [timestamp, tweetId][]
    private follows: Map<number, Set<number>>      // userId -> Set<followeeId>
    private time: number

    constructor() {
        this.tweets = new Map()
        this.follows = new Map()
        this.time = 0
    }

    postTweet(userId: number, tweetId: number): void {
        if (!this.tweets.has(userId)) this.tweets.set(userId, [])
        this.tweets.get(userId)!.unshift([this.time++, tweetId])
    }

    getNewsFeed(userId: number): number[] {
        const heap: [number, number, number, number][] = [] // [-timestamp, tweetId, userId, index]
        function push(item: [number, number, number, number]): void {
            heap.push(item)
            let i = heap.length - 1
            while (i > 0) {
                const p = (i - 1) >> 1
                if (heap[p][0] <= heap[i][0]) break
                ;[heap[p], heap[i]] = [heap[i], heap[p]]
                i = p
            }
        }
        function pop(): [number, number, number, number] {
            const top = heap[0]
            const last = heap.pop()!
            if (heap.length) {
                heap[0] = last
                let i = 0
                const n = heap.length
                while (true) {
                    let s = i
                    const l = 2 * i + 1
                    const r = 2 * i + 2
                    if (l < n && heap[l][0] < heap[s][0]) s = l
                    if (r < n && heap[r][0] < heap[s][0]) s = r
                    if (s === i) break
                    ;[heap[i], heap[s]] = [heap[s], heap[i]]
                    i = s
                }
            }
            return top
        }
        const users = new Set<number>([userId])
        const followSet = this.follows.get(userId)
        if (followSet) for (const id of followSet) users.add(id)
        for (const uid of users) {
            const userTweets = this.tweets.get(uid)
            if (userTweets && userTweets.length) {
                push([-userTweets[0][0], userTweets[0][1], uid, 0])
            }
        }
        const result: number[] = []
        while (heap.length && result.length < 10) {
            const [, tweetId, uid, idx] = pop()
            result.push(tweetId)
            const userTweets = this.tweets.get(uid)!
            if (idx + 1 < userTweets.length) {
                push([-userTweets[idx + 1][0], userTweets[idx + 1][1], uid, idx + 1])
            }
        }
        return result
    }

    follow(followerId: number, followeeId: number): void {
        if (followerId === followeeId) return
        if (!this.follows.has(followerId)) this.follows.set(followerId, new Set())
        this.follows.get(followerId)!.add(followeeId)
    }

    unfollow(followerId: number, followeeId: number): void {
        const set = this.follows.get(followerId)
        if (set) set.delete(followeeId)
    }
}

// Time: O(k log k) per getNewsFeed where k = number of users to merge
// Space: O(tweets + follows)

const tw = new Twitter()
tw.postTweet(1, 5)
console.log(tw.getNewsFeed(1)) // [5]
tw.follow(1, 2)
tw.postTweet(2, 6)
console.log(tw.getNewsFeed(1)) // [6, 5]
tw.unfollow(1, 2)
console.log(tw.getNewsFeed(1)) // [5]
