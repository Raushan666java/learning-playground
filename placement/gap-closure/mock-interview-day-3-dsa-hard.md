# Mock Interview Day 3 - DSA Hard Mode (Google-Style Grind)

> Session: 3 hard problems, 45 min each, 135 min total. This is a self-torture session, not a
> confidence session. Record the whole thing. The interviewer script below is meant to be read
> aloud by a partner, or recorded as audio prompts you play back. Do NOT read ahead to the hints
> before attempting each problem - the hints hierarchy only exists because interviewers do this
> in real life. Expected baseline: you should fail Problem 1 without hints. That is the point.

---

## Session setup

| Item | Value |
|------|-------|
| Total duration | 135 min (3 problems x 45 min) |
| Problems | Burst Balloons (DP), Alien Dictionary (graphs), Sliding Window Median (heap hybrid) |
| Tools | One editor tab, paper + pen for math, recorder |
| Roles | Interviewer (partner or audio prompt), Candidate (you), Timekeeper (the clock) |
| Difficulty | LeetCode Hard x 3, Google L3-L4 phone screen to onsite level |
| Score target | >= 7/10 average on the rubric below before real interviews |

Ground rules for the interviewer: give NO hints in the first 15 minutes of each problem.
After minute 15, offer Hint 1 only if the candidate is truly stuck or silent for 3+ minutes.
Never offer all three hints - a candidate who needed all three scored the "testing" and
"optimization" dimensions low, and that must show up in the score.

---

## Problem 1 - Burst Balloons (Interval DP Optimization)

### Interviewer script (minutes 0-5)

> "Let's start with a warmup that isn't one. You are given n balloons, indexed 0 to n-1, each
> with a number on it: nums[i]. You may burst balloons in any order. When you burst balloon i,
> you collect nums[left] x nums[i] x nums[right], where left and right are the nearest balloons
> still alive to the left and right of i. If a neighbor does not exist, treat it as 1. You may
> assume nums[i] is between 0 and 100, and n is up to 300. What is the maximum coins you can
> collect? Take a moment, ask whatever you need, then give me your approach before you code."

### Clarifying questions the candidate should ask (each worth points)

- "Can a balloon have value 0?" - yes, and the answer strategy changes slightly (burst zeros first).
- "When you say nearest still alive - does the array shrink after every burst?" - yes, neighbors update.
- "Is n really up to 300?" - yes, and this should immediately kill any factorial/exponential idea.
- "Are negative values possible?" - no, 0 to 100.
- "Should I print the order of bursts or just the max value?" - just the value.

### Hints hierarchy (offer only from minute 15, one level at a time)

- Hint 1 (framework): "Think about which balloon is burst LAST, not first. If balloon k is the
  last one alive, what does the interval left of k and the interval right of k look like, and
  are they independent of each other?"
- Hint 2 (DP shape): "Define dp[i][j] = max coins from bursting all balloons strictly between
  positions i and j, assuming i and j are alive. What is the recurrence if k is the last
  balloon burst in (i, j)?"
- Hint 3 (base cases): "Your base case is an empty interval: dp[i][i+1] = 0. Iterate by
  interval length from 2 up to n. Why does interval-length ordering beat left-to-right?"

### Brute force path (minutes 5-15, expected)

Candidate states: try every burst order - n! permutations, O(n!) time, impossible at n = 300.
Follow-up the interviewer should ask: "What is the naive cost at n = 20, in seconds?" - answer:
20! is about 2.4 x 10^18 operations, roughly 10,000 years at 10^7 ops/sec. This kills brute force.

### Optimal path (minutes 15-30, expected)

- Insight: decide the LAST balloon to burst in an interval, not the first.
- When k is the last balloon in (i, j), both i and k, and k and j, are adjacent at burst time,
  so the coins from k alone are nums[i] x nums[k] x nums[j] regardless of burst order inside.
- Recurrence: dp[i][j] = max over k in (i, j) of dp[i][k] + nums[i] x nums[k] x nums[j] + dp[k][j].
- Order of filling: by interval length (j - i from 2 to n), because subproblems are strictly
  shorter intervals.
- Complexity: O(n^3) time, O(n^2) space. At n = 300 this is 27 million states, fine.

### Complexity analysis the candidate must state unprompted

Time O(n^3) (interval lengths n x start positions n x k choices n), space O(n^2) for the table.
Why not O(n^2) time: every k in the interval must be tried because the last-burst balloon is
unknown. Lower bound intuition: any algorithm must at least inspect all n^2 subintervals.

### Edge cases to probe (minutes 40-45)

- n = 1: single balloon, answer is nums[0] x 1 x 1.
- All zeros: answer 0, and the zero-burst-first strategy is optimal.
- Array of all ones: answer is n - 1? No - check: all ones with n = 3 gives 5 coins. Recompute.
- Max values (100 everywhere): does any intermediate multiplication overflow 32-bit ints?
  100 x 100 x 100 = 10^6 per burst, n = 300 bursts, total ~3 x 10^8, fits in int but say it.

### Follow-up probes after the code

> "Could you do this with O(n) space?" - no, the full 2D table is required, but you can argue
> only the current length row matters - that is false here, say so and prove why with one
> counterexample interval.
> "Which real problem does this pattern generalize to?" - matrix chain multiplication,
> optimal BST, and any interval-scheduling-with-multiplication cost problem.

### Sample exchange - weak vs strong (minute 20)

> "Where are you in the code?"

Weak: "I'm setting up the dp array... I think I need to iterate left to right, so I'll do
i from 0 to n and j from i+1 to n. Wait, but then dp[i][k] might not be ready yet." (Long
pause, no fix.)

Strong: "I'm at the loop ordering decision. The recurrence needs shorter intervals first,
so I iterate by length: for len in 2..n, then for i in 0..n-len, with j = i+len. That
guarantees every dp[i][k] and dp[k][j] is already computed before I use it. The naive
i-j nesting breaks because dp[k][j] for j > i+len is not ready."

Interviewer reads both answers in playback and scores the gap: the strong version states
the invariant (interval length ordering) and why the alternative breaks, in 20 seconds.

### What a strong candidate does in this problem

- Asks whether 0 values exist before coding.
- Says "n = 300 means I need polynomial" out loud within 30 seconds.
- Draws the interval (i, j) picture on paper before writing the recurrence.
- Verifies the recurrence on n = 3 by hand before coding.
- States O(n^3) before typing the nested loops.

---

## Problem 2 - Alien Dictionary (Graph / Topological Sort)

### Interviewer script (minutes 0-5)

> "Next one. There is a new alien language that uses the same lowercase English letters, but
> the letter order is unknown. You are given a list of words from the dictionary, sorted
> lexicographically by the rules of this language. Derive the order of letters in the language.
> If a valid order does not exist, return an empty string. You may assume the dictionary is
> valid as far as content is concerned, but you must tell me what 'invalid' means for the
> order. Words can be up to 100, and the list up to 100 words. Same deal - ask questions first."

### Clarifying questions the candidate should ask

- "Does the standard English alphabet order apply to characters within a word?" - no, only
  position-by-position comparison, same as English lexicographic comparison rules.
- "Is the dictionary guaranteed consistent?" - no, and finding the inconsistency is part of
  the test.
- "Can there be multiple valid orders?" - yes, any valid topological order is accepted.
- "How do I compare two words when one is a prefix of the other?" - if word A is a prefix of
  word B, then A must come before B; if B is a prefix of A, the input is invalid.

### Hints hierarchy

- Hint 1 (reduction): "You have a set of pairwise precedence constraints. What data structure
  represents precedence relations between letters? What algorithm gives you a valid total
  order from partial constraints?"
- Hint 2 (the catch): "The order is defined by the first differing character between two
  adjacent words in the list. Why adjacent words only - why not words two apart?"
- Hint 3 (invalidity): "Two ways to fail: a cycle in the precedence graph, and the prefix
  violation where a longer word appears before its prefix. Where does the cycle show up in
  the algorithm you chose?"

### Brute force path

Candidate states: try all 26! letter permutations until one satisfies every adjacent-word
comparison - 26! is about 4 x 10^26, clearly impossible, so this is a reduction problem, not
a search problem. The interviewer expects this dismissal in under 2 minutes.

### Optimal path

- Build a graph: for each adjacent pair (w1, w2), find first index where characters differ,
  add edge from w1[i] to w2[i] with indegree increment. If w2 is a prefix of w1, return empty.
- Run Kahn's algorithm (BFS with indegree 0 nodes) or DFS with a visited/visiting state.
- Cycle detection: if visited nodes count is less than the number of distinct characters,
  there is a cycle, return empty.
- With 26 possible letters the alphabet set is tiny - include only letters that appear.
- Complexity: O(V + E) where V <= 26 and E <= number of adjacent comparisons <= n - 1.
  Effectively linear in input size.

### Complexity analysis to state

O(C) where C is total characters across all words, since each adjacent pair compares at most
the length of the shorter word. Space O(V + E) for adjacency and indegree arrays, bounded by
O(26 + n).

### Edge cases to probe

- Single word: any order of its letters (graph has no edges), output any valid topo order.
- "abc", "ab": invalid because "ab" is a prefix of "abc" but appears later.
- Cycle: ["z", "x", "z"] - z before x from pair 1, x before z from pair 2.
- Empty list or single-character words: degenerate, graph with no edges.
- All words identical: no constraints at all, valid order is any permutation of distinct chars.

### Follow-up probes

> "What if there are 10,000 words with length up to 1,000 - does your complexity still hold?"
> - yes, still linear in total characters, at most 10^7 comparisons.
> "Can you solve it without explicitly building the graph?" - practically no; the edge set IS
> the constraint set, you just represent it with two arrays instead of adjacency lists since
> the alphabet is fixed at 26.
> "How would you return the order if the alien alphabet had Unicode letters?" - same algorithm,
> but you need a map for letter to index instead of a 26-slot array.

### Sample exchange - weak vs strong (minute 10)

> "So what's your plan?"

Weak: "I'll compare all pairs of words, find where they differ, and build some ordering.
Like, for each pair I add a relationship and then... sort? Something like that." (No named
algorithm, no data structure.)

Strong: "This is topological sort. I build a directed graph where an edge from a to b
means a comes before b. Edges come only from adjacent word pairs, from the first
differing character. Then Kahn's algorithm: track indegrees, process zero-indegree
letters in BFS order, and if the number of processed letters is less than the number of
distinct letters, there's a cycle and I return empty. I also check the prefix violation:
if a word is a prefix of the next word, that's valid, but if the next word is a prefix of
the current one, the dictionary is invalid."

The strong version names the pattern in the first sentence - pattern recognition is the
single biggest scoring lever on hard graph problems.

### What a strong candidate does in this problem

- Names the pattern ("topological sort") within a minute of the clarifying questions.
- Mentions the prefix-violation case before the interviewer asks.
- Runs Kahn's algorithm on the sample and explains the tie-breaking when multiple letters
  have indegree 0.
- Tests the cycle case with the given "z, x, z" example and shows the visited-count check.

---

## Problem 3 - Sliding Window Median (Sliding Window + Heap Hybrid)

### Interviewer script (minutes 0-5)

> "Last one, and the one most people choke on. You are given an array of n integers and a
> window size k. For every contiguous window of size k, compute the median - for even window
> sizes, the median is the average of the two middle values. Return a list of n - k + 1 medians.
> n can be up to 100,000 and k up to 50,000. Values can be negative and up to 10^5 in
> magnitude. Ask your questions, then design before you code."

### Clarifying questions the candidate should ask

- "Is k fixed or can it vary per call?" - fixed for this run.
- "For even k, average of the two middles - should I return it as a double?" - yes.
- "Can I use a balanced BST if available?" - in Google-style interviews you may assume a
  language's built-in containers, but be ready to implement the two-heap alternative.
- "Duplicate values?" - allowed, and they must be handled without a set.

### Hints hierarchy

- Hint 1 (structure): "You need both the lower half and the upper half of the window, and you
  need the median instantly. What structure gives you the max of a set and the min of another
  set in O(log k)?"
- Hint 2 (the hard part): "When the window slides, one element leaves and one enters. Heaps
  do not support arbitrary deletion. How do you simulate deletion lazily? What do you track
  to know a heap top is stale?"
- Hint 3 (balancing): "Keep the lower heap's size equal to the upper heap's size or one
  bigger. After each insertion and each lazy removal, rebalance by moving tops between heaps.
  The median is the lower heap's top, or the average of the two tops."

### Brute force path

Candidate states: for each of n - k + 1 windows, sort the window in O(k log k) and pick the
middle - total O(n x k log k), at n = 10^5 and k = 5 x 10^4 that is about 10^10 operations,
minutes to hours. Must reject immediately.

### Optimal path

- Maintain two heaps: max-heap (lower half) and min-heap (upper half). Max-heap size is
  ceil(k/2), min-heap is floor(k/2).
- Insert each new element: push to the appropriate half based on the current median, then
  rebalance so size invariant holds.
- Lazy deletion: push outgoing elements into a map of "pending deletions". Before reading a
  heap top, pop it if it is marked pending. Each element is deleted at most once, so total
  amortized work is O(log k) per operation.
- Median: if k is odd, lower heap top; if even, average of both tops.
- Complexity: O(n log k) time, O(k) space. Lazy deletion means heap tops may be stale, so the
  clean-up pop loop is amortized O(1) per window.

### Complexity analysis to state

Time O(n log k): n insertions, n removals (lazy), each O(log k). Space O(k) for heaps plus
O(k) for the pending map in the worst case.

### Edge cases to probe

- k = 1: result is the array itself, medians are integers.
- k = n: single window, whole array median.
- All equal values: lazy deletion must not remove the fresh copy - explain the pending-count
  map, not a set.
- Even k with two distinct middles: return exact average (use doubles, say 2.5 not 2).
- Negative and large-magnitude values: no overflow when summing two ints up to 10^5.

### Follow-up probes

> "Why not a single balanced BST like std::multiset?" - it also works in O(n log k), and you
> should be able to defend either; the two-heap version avoids a language dependency, and you
> must handle duplicate removal with counts either way.
> "Can you do better than O(log k) per window?" - the lower bound for median under insertions
> and deletions is O(log k); mention that segment trees over value compression also work at
> O(log V) but need the value domain.
> "What happens to your answer if k is odd but the window contains duplicates?" - duplicates
> are fine, the median is still the k/2-th order statistic.

### Sample exchange - weak vs strong (minute 5)

> "What's your approach?"

Weak: "I'll sort each window... no wait, that's too slow. Maybe I can use a priority
queue? Like, keep the window sorted with a tree or something. I'm not sure about the
deletions." (Reveals the deletion problem but proposes no mechanism.)

Strong: "Two heaps with lazy deletion: a max-heap for the lower half and a min-heap for
the upper half, sizes differ by at most one. Inserting a new element is O(log k). For the
outgoing element, heaps can't delete arbitrary elements, so I keep a pending-deletion
counter map and pop stale tops before reading them. Each element is marked and removed
exactly once, so the clean-up is amortized O(log k) per operation, giving O(n log k)
total. Median is the max-heap top for odd k, the average of both tops for even k."

The strong version answers the follow-up before it is asked - that is what the "testing"
dimension rewards.

### What a strong candidate does in this problem

- Draws the two-heap diagram with the size invariant written out before coding.
- Explains lazy deletion (pending map with counts) before the interviewer asks.
- Walks one full slide cycle on a 5-element example with k = 3 by hand.
- States O(n log k) and the amortized deletion argument unprompted.

---

## Evaluation rubric (0-10 per dimension, per problem)

| Dimension | What is measured | Weight | P1 score | P2 score | P3 score |
|-----------|------------------|--------|----------|----------|----------|
| Communication | Restates problem, thinks aloud, no long silences, structured answers | 20% | | | |
| Correctness | Code compiles and passes brute-force randomized tests mentally, no logic holes | 30% | | | |
| Optimization | Rejects brute force fast, reaches optimal complexity, states it unprompted | 30% | | | |
| Testing | Edge cases enumerated, dry-run on small example, validates base cases | 20% | | | |

Score per problem = weighted sum. Target: >= 7.0 average across the three problems. Anything
below 5.0 in a dimension means that specific skill becomes tomorrow's dsa-daily-schedule.md
focus, not a general "do more DSA" resolution.

## Self-score sheet (1-5, honest, right after recording)

| Dimension | Score (1-5) | Notes on what actually happened |
|-----------|-------------|----------------------------------|
| Paused to restate problem in my own words | | |
| Asked clarifying questions before coding | | |
| Rejected brute force with a complexity number | | |
| Stated optimal complexity unprompted | | |
| Used hints: how many of the 3 levels | | |
| Dry-ran a small case before finalizing code | | |
| Named edge cases without being asked | | |
| Kept talking through the hard part, no silence > 30s | | |
| Used paper for the DP/graph picture | | |
| Handled a follow-up probe without freezing | | |

## What a strong candidate does - across all three problems

- Spends the first 5 minutes on clarification and restatement, never coding immediately.
- Says the complexity of every idea out loud before writing it, including the bad ones.
- Draws or diagrams on paper: intervals for DP, graph for topo sort, two heaps for the median.
- Dry-runs the sample input by hand before declaring the code finished.
- When stuck, narrates what is blocking them ("I know I need a max and a min, but deletion
  is the issue") - this invites hints instead of silence.
- Answers follow-up probes with structure: "The trade-off is X, and the reason is Y."

## Post-session debrief (10 min after the recording ends)

1. Score all three problems on the 0-10 rubric immediately, while the recording is fresh.
2. List every hint you took - each hint is a named concept gap, add it to tomorrow's study.
3. Rewatch only the moments where you went silent for 30+ seconds; note what triggered it.
4. Re-attempt the problem you scored lowest on, untimed, the same evening, and beat it.
5. Do not move to the next mock day until Problem 1 is solved without any hints.

---

## Between-problem transitions (the interviewer's script)

After Problem 1:

> "That's time on problem one. Whether you finished or not, we move on. If you did not
> finish, keep the note of where you got stuck - that's the homework. Problem two is a
> graph problem. Different pattern, fresh clock."

After Problem 2:

> "Problem two done. One more. This one is a hybrid - it combines two patterns you've
> seen separately. The trap is that each pattern is easy alone; together they interact in
> a way people miss. Remember to design before you code."

These transitions test recovery: the candidate who is still mentally stuck on problem one
while problem two runs, scores low on communication. Practice the two-second reset -
stand, breathe, restate the new problem out loud.

## Silence drill (run as a separate 10-min warmup before this mock)

1. Set a 3-minute timer. Speak continuously about ANY of the three problems' solutions
   without planning the next sentence.
2. The rule: if you stop talking, you lose the drill - restart from minute 1.
3. Do this once before the session. It converts "thinking" pauses into structured
   narration ("the next question is whether...") - which is exactly what hard-mode
   interviews punish or reward.

## Repetition protocol (the reason these three problems specifically)

| Problem | Retest day | Pass condition |
|---------|-----------|----------------|
| Burst Balloons | Day 3 evening, untimed | Solved without any hint |
| Alien Dictionary | Day 4 | Solved in 25 min, states topo sort in first minute |
| Sliding Window Median | Day 5 | Solved in 30 min, lazy deletion explained unprompted |
| All three combined | Day 6, timed 135 min | Avg >= 7.0 on the rubric |

---

## Recap of the three problems for revision

| Problem | Pattern | Optimal complexity | One-line takeaway |
|---------|---------|--------------------|--------------------|
| Burst Balloons | Interval DP, last-element decision | O(n^3) time, O(n^2) space | Decide the last burst, subintervals become independent |
| Alien Dictionary | Graph reduction + Kahn's topo sort | O(C) time, O(26 + n) space | First differing char of adjacent words builds the graph |
| Sliding Window Median | Two heaps + lazy deletion | O(n log k) time, O(k) space | Heaps give order statistics; pending counts give deletion |
