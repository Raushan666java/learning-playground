# Mock Interview Day 4 - ML System Design (Recommendation System)

> Session: one 50-minute ML system design interview, scripted end to end. The case mirrors
> Case 2 in `ml-system-design-cases.md` - go read that file's framework skeleton first, then
> run this session. The interviewer drives the timeline with the lines below; the candidate
> must be the one producing requirements, math, and trade-offs. Record it. A strong pass is
> a candidate who owns at least 30 of the 40 interview minutes - if the interviewer is doing
> more talking than you, that is a fail no matter how correct the content is.

---

## Session setup

| Item | Value |
|------|-------|
| Total duration | 50 min |
| Case | Design a recommendation system for a video streaming platform |
| Tools | Paper + pen (whiteboard simulation), recorder, timer |
| Roles | Interviewer (script below), Candidate (you), Timekeeper |
| Evaluation | 0-10 per phase, weighted rubric at the end |
| Success bar | Phase anchors hit in 5 of 7 phases, math present, trade-offs named |

Timeline contract: the interviewer advances phases on schedule even if the candidate is still
talking - that is what real interviewers do. Practice finishing a phase within its budget.

## Phase timeline at a glance

| Phase | Time box | Deliverable |
|-------|----------|-------------|
| 1. Requirements gathering | 0-8 min | 3 use cases, 2 metrics, 1 constraint |
| 2. Data | 8-15 min | Sources, volumes, schema sketch, storage |
| 3. Features | 15-22 min | Feature families + one engineered feature, fully specified |
| 4. Model | 22-30 min | Model choice, candidate generation + ranking split |
| 5. Training & eval | 30-38 min | Offline metrics, data splits, leakage guards |
| 6. Serving | 38-45 min | Latency budget, caching, cold start |
| 7. Monitoring | 45-50 min | Drift signals, feedback loops, rollback plan |

---

## Phase 1 - Requirements gathering (0-8 min)

Interviewer script:

> "We are building the recommendation system for a video streaming platform with 200 million
> monthly active users and a catalog of about 50,000 titles. Users open the app, see a home
> feed, and watch something or leave. Start by telling me what we are actually building -
> what does the product need, who is it for, and how will we know it works. Ask me whatever
> you need before proposing anything."

What a strong candidate does (anchor points):

- States the goal as a business outcome: increase watch time and session starts, not "build a
  model".
- Names user segments: new users (cold start), returning users (personalization), binge
  users (session continuity).
- Picks ONE primary metric with justification, e.g. watch time per user per week, and one
  guardrail metric, e.g. churn or content diversity.
- Asks explicitly: "Is this home feed ranking or also search and notifications?" - answer:
  home feed only, ranked list of 50 slots.
- Establishes scale constraints from the numbers given: 200M MAU, ~40% daily active, ~10
  requests per day per user -> about 800M rank requests/day, peak ~15,000 QPS.

Interviewer follow-up probes:

> "One metric - why watch time and not click-through rate?"
> Expected: CTR rewards clickbait and headline matching; watch time correlates with
> satisfaction, but you should concede CTR is a good proxy when watch time data is sparse.
> "What is the latency budget you will design to?"
> Expected: p99 under 200 ms for the ranked feed, which constrains model depth and
> feature fetch.

---

## Phase 2 - Data (8-15 min)

Interviewer script:

> "Good. Now where does this system get its data? Walk me through the sources, the rough
> volumes, how we store them, and what is missing that we will need to build."

What a strong candidate does (anchor points):

- Lists sources: explicit signals (ratings, likes, add-to-list, search queries), implicit
  signals (watch events with duration, pause/rewind, completion rate), catalog metadata
  (genre, cast, release year), user profile data (age, language, device, region).
- Estimates volumes with numbers: 200M users x ~20 watch events/day -> ~4B events/day,
  stored raw as an append-only event log, partitioned by day.
- Names the storage split: event log in a data lake (Parquet, partition by day), aggregates
  in a feature store for online serving, item metadata in a content DB.
- Flags the missing data explicitly: cold-start users with zero events, and item-side
  recency (new titles with no interaction history).
- Says "raw events, not aggregates, are the source of truth" and justifies replayability.

Interviewer follow-up probes:

> "A user watches 2 minutes of a 40-minute video. Is that a watch or a skip?"
> Expected: define completion-rate thresholds, treat short views as negative signals, and
> say the threshold is a tunable parameter, not a fixed constant.
> "Why a feature store? Why not query the event log at request time?"
> Expected: 15,000 QPS with p99 200 ms cannot join against billions of events per request;
> the feature store precomputes features and serves them with microsecond to millisecond
> latency; mention point-in-time correctness for training consistency.

---

## Phase 3 - Features (15-22 min)

Interviewer script:

> "What features does this model consume? Give me the families, then go deep on exactly one
> engineered feature - the full specification: inputs, computation, and why it predicts
> watch time."

What a strong candidate does (anchor points):

- Names 4 families: user features (watch history embeddings, preferred genres, session
  features), item features (metadata, popularity, freshness), interaction features
  (co-watch counts, user-item affinity), context features (time of day, device, network).
- Goes deep on ONE feature, e.g. "user-item affinity via recent N interactions": the last
  50 watch events, each weighted by a time-decay function, aggregated into a genre
  preference vector; state the decay constant and why.
- Mentions embedding features: learn item embeddings from co-watch co-occurrence (like
  item2vec over sequences), and user embeddings by averaging recent item embeddings.
- Avoids hand-waving: for every feature, states the source table, the aggregation window,
  and the null policy (what the value is for a new user with no history).

Interviewer follow-up probes:

> "Which features would you drop first if you had to cut 20%?"
> Expected: anything computed from events older than 90 days for users with short
> histories; high-cardinality raw IDs over aggregated embeddings; features with > 30%
> null rate.
> "How do you prevent a popularity feature from dominating personalization?"
> Expected: normalize popularity into buckets or log-scale it, or train with a diversity
> term in the loss; the candidate should acknowledge the popularity bias problem by name.

---

## Phase 4 - Model (22-30 min)

Interviewer script:

> "Two-stage system or end-to-end? Defend your choice. Then tell me what the two stages
> actually compute, and where the machine learning lives in each."

What a strong candidate does (anchor points):

- Proposes two-stage: candidate generation + ranking. Candidate generation must be cheap
  and recall-oriented; ranking must be accurate and latency-bounded.
- Candidate generation options, with trade-offs: matrix factorization / two-tower neural
  retrieval (embedding similarity over 50,000 items), plus rules-based sources (new
  releases, trending, genre match) for coverage. Two-tower wins: scalable, fast
  approximate nearest neighbor lookup (see HNSW, workbook D23).
- Ranking: gradient boosted trees or a small DNN over the features from Phase 3;
  learns a score approximating expected watch time, not click probability - say why
  (watch time is the business metric).
- Defends the split with the recall/latency math: two-tower ANN search on 50k items in a
  few milliseconds; full ranking over 500 candidates in tens of milliseconds. Both fit in
  the 200 ms budget.
- Names the failure mode of the pure two-tower: it optimizes the inner product, so
  position and context features are hard to include - that is the ranking stage's job.

Interviewer follow-up probes:

> "Why not one big end-to-end model?"
> Expected: end-to-end over 50k items is a softmax over 50k classes per user - expensive
> at 15,000 QPS and hard to train; two-stage decomposes recall from precision and matches
> the serving latency budget.
> "Where does the diversity trade-off live?"
> Expected: in the ranking loss or a post-ranker that enforces genre/category diversity
> guarantees; the candidate should say it cannot be fixed purely in candidate generation.

---

## Phase 5 - Training & evaluation (30-38 min)

Interviewer script:

> "How do we know the model is good before it ships? Walk me through your data splits,
> the offline metrics, and the traps you have to design around."

What a strong candidate does (anchor points):

- Splits by time, not by user randomly: train on weeks 1-10, validate on week 11, test on
  week 12. Random splits leak future information into training.
- States offline metrics: ranking metrics (NDCG@50, MAP), plus watch-time prediction
  metrics (log loss on binned watch time), and cohort metrics to check the model works
  for new users and niche genres.
- Names leakage traps without prompting: using the target event (the watched item) as a
  feature; feature values computed from the same event being predicted; user statistics
  computed on the test period.
- Mentions point-in-time feature correctness: features in training must be computed as of
  the prediction timestamp, matching serving - otherwise train/serve skew.
- Explains why offline metrics are not the final word: they do not capture position bias,
  exposure, or the fact that the recommender changes what gets seen.

Interviewer follow-up probes:

> "What if offline NDCG goes up but a small A/B test shows watch time going down?"
> Expected: trust the A/B test; name the classic cause - offline metrics assume fixed
> exposure, the live system changes exposure and the model can amplify its own bias.
> "How many candidates does the ranker see, and how do you pick that number?"
> Expected: a parameter; start around 300-500, measure the recall of the top-50 versus
> the candidate pool size, and grow the pool until marginal recall gain is negligible.

---

## Phase 6 - Serving (38-45 min)

Interviewer script:

> "The model works offline. Now it has to serve 15,000 requests per second with a p99
> under 200 ms, and a brand new user with zero history just signed up. Walk me through
> the serving path and the cold-start story."

What a strong candidate does (anchor points):

- Lays out the request path: request -> fetch user context and features from feature
  store (cache hit ~1 ms) -> candidate generation (ANN over 50k items, ~5-10 ms) ->
  ranking over ~500 candidates (batch inference, tens of ms) -> diversity/post-rules
  pass -> serve top 50. Total well under the 200 ms budget.
- Caching: features cached per user in memory (LRU); popular-item candidate pools cached;
  full ranked results cached for 1-5 minutes for returning users with no new events.
- Cold start, with tiers: new users get popularity + trending + genre-agnostic
  recommendations with exploration; when they log the first few events, switch to
  embedding-based personalization; explain the exploration/exploitation trade-off and
  mention bandits or randomized exploration at low traffic.
- Item cold start: new titles get metadata-based candidate sources (genre match, same
  cast/director) until interaction data arrives.
- Model serving: the ranker runs as an ensemble or on GPU/CPU according to throughput;
  batch the 500-candidate inference in a single forward pass per request.

Interviewer follow-up probes:

> "If p99 blows past 200 ms, what do you cut first?"
> Expected: ranked-result cache TTL up, candidate pool down, feature count down, in that
> order - each with an expected latency/quality trade-off named.
> "Why do you need exploration at all if the model is good?"
> Expected: the model only learns from what users were shown; without exploration the
> system entrenches existing behavior, never discovers new items, and feedback loops
> polarize.

---

## Phase 7 - Monitoring (45-50 min)

Interviewer script:

> "It ships. What could silently break, how do you detect it, and what do you do about
> it? Keep it to the three or four most dangerous failures."

What a strong candidate does (anchor points):

- Names the four killers: feature store drift (a feature becomes stale or null-filled),
  model staleness (retraining cadence slips), feedback loop collapse (the recommender
  narrows and users churn), and serving degradation (latency or error spikes).
- Detects via: online metrics dashboards (watch time, CTR, diversity), drift detectors on
  feature distributions vs training (PSI/KL divergence), shadow scoring comparing new vs
  live model on real traffic, and A/B gates for every model change.
- Acts via: automatic rollback on guardrail breach (CTR or watch time drop beyond a
  threshold), alerting on feature freshness (age of last feature update per user
  percentile), and scheduled retraining with a freshness SLA.
- Mentions the feedback loop explicitly: the deployed model influences what gets watched,
  which becomes training data - says "this is why we keep exploration and diversity
  guards in production, not just in the loss".
- Says what they would NOT monitor: vanity metrics like total model requests, which say
  nothing about quality.

Interviewer follow-up probes:

> "Your watch-time metric is flat but your loss is falling. Is that good?"
> Expected: no - the loss is computed on logged data that reflects the old policy; flat
> watch time means no real improvement; this is off-policy evaluation bias, name it.
> "Who is on call, and what does the escalation look like?"
> Expected: the owning ML team, an on-call rotation, a runbook with rollback steps
> rehearsed in game days; a candidate who answers "we roll back" without a runbook is
> half-answering.

---

## Interviewer transitions you will hear (train your ears)

The interviewer signals a phase change without saying "next phase". Recognize these:

> "Good, that covers the goal. Let's talk about where the data comes from."
> -> Phase 1 is over, move to Phase 2 even mid-sentence.
> "Interesting. How would that feature actually be computed?"
> -> A feature was asserted without specification. Fill the gap or lose the points.
> "And the model on top of that?"
> -> Phase 3 is done. You should be transitioning to candidate generation, not defending
> the feature.
> "How do you know it works before you ship it?"
> -> Training and eval phase. Do not answer with serving details.
> "Let's say it's live. What breaks?"
> -> Monitoring phase. The interviewer wants failure modes, not architecture.

If you are still talking about the previous phase when the transition line arrives, you
lose points on communication - finish in budget or say "I'll close that thread out" and
close it in one sentence.

## Sample exchanges - weak vs strong, one per phase

Phase 2, on storage:

Weak: "We store everything in a database." Strong: "Raw events append to a lake,
partitioned by day, and the feature store serves online features with point-in-time
correctness for training. Two different stores for two different jobs."

Phase 3, on one engineered feature:

Weak: "We have a watch-history feature." Strong: "Time-decayed genre preference: last 50
watch events, weight 0.9 per day of age, summed into a genre vector. Source: watch events
table. Window: 30 days. Null: zeros for new users, which the model must handle."

Phase 4, on candidate generation:

Weak: "We use embeddings to find similar items." Strong: "Two-tower retrieval over item
embeddings with ANN search, plus rules-based sources for coverage - new releases and
trending. The two-tower gives recall at milliseconds; the rules sources fix the
cold-start and recency gaps the embeddings cannot see."

Phase 5, on evaluation:

Weak: "We measure accuracy on a test set." Strong: "Time-based split, NDCG@50 for ranking
and log loss on binned watch time, cohort metrics for new users and niche genres, plus a
point-in-time feature check so training matches serving. Offline is a gate, not a proof."

Phase 6, on cold start:

Weak: "New users get popular stuff." Strong: "Three tiers: exploration-heavy popular and
trending for the first session, embedding-based personalization after the first few watch
events, and a small bandit on the exploration traffic so we learn while we serve."

Phase 7, on monitoring:

Weak: "We watch the metrics and retrain if they drop." Strong: "Guardrail dashboards on
watch time and diversity, PSI drift detection on features, shadow scoring of the new
model against live, and an automatic rollback on guardrail breach with a rehearsed
runbook. And we monitor the feedback loop - the deployed model shapes the next training
set, so exploration and diversity guards are production requirements, not loss terms."

## Common stalls and the recovery move

| Stall | What it sounds like | Recovery move |
|-------|---------------------|---------------|
| Metric paralysis | "We should track watch time, but also retention..." | Pick one primary + one guardrail, then move |
| Volume guessing | "...a lot of users, big data..." | Derive from 200M MAU: DAU ~40%, QPS = requests per second at peak |
| Feature dumping | Lists 8 features with no specification | Say "the strongest is X" and specify X fully |
| Model monologue | Talks only about the model, no serving | Force the split: candidate gen vs ranking, then latency |
| Skew amnesia | Training features computed after the event | Name point-in-time correctness, move on |
| Rollback-less | "We fix it if it breaks" | Name the rollback trigger, the action, and the runbook |

## Weak vs strong candidate - the three sentences that decide the session

Weak openings: "We can use transformers for everything." Strong openings: "The bottleneck
is retrieval recall, so the design starts there."

Weak metric talk: "We want users to be happier." Strong metric talk: "Watch time per user
per week, guarded by content diversity - if diversity drops 20%, the ranking change does
not ship."

Weak close: "I think that covers everything." Strong close: "One question - how does your
team today handle the feedback loop where recommendations shape the training data?"

---

## Scoring rubric (0-10 per dimension)

| Dimension | What is measured | Weight | Score |
|-----------|------------------|--------|-------|
| Requirements | Use cases, metric choice, guardrails, scale math | 15% | |
| Data | Sources, volumes, storage, missing-data flags | 15% | |
| Features | Families, one fully specified feature, null policy | 15% | |
| Model | Two-stage reasoning, candidate generation vs ranking | 20% | |
| Training & eval | Time-based splits, leakage, offline metric limits | 15% | |
| Serving | Latency math, caching, cold start tiers | 10% | |
| Monitoring | Drift, feedback loops, rollback, off-policy bias | 10% | |

Weighted pass line: >= 7.0. Compute it, do not guess it.

## Self-score sheet (1-5, honest)

| Dimension | Score (1-5) | Notes on what actually happened |
|-----------|-------------|----------------------------------|
| Owned the speaking time (candidate > 75% of minutes) | | |
| Asked a clarifying question in the first 2 minutes | | |
| Produced at least one concrete number per phase | | |
| Named a trade-off in every phase, not just some | | |
| Never said "it depends" without resolving it | | |
| Recited scale math (QPS, latency budget) from memory | | |
| Flagged a leakage trap without being asked | | |
| Mentioned the feedback loop without being asked | | |
| Stated the two-stage design within phase 4 | | |
| Asked zero filler questions of the interviewer | | |

## What a strong candidate does - this whole session

- Opens with requirements, not architecture: "before I propose anything, we need the goal".
- Answers with the shape "structure, number, trade-off" - every answer has a number.
- Never waits for permission to write: uses the whiteboard the moment a phase starts.
- Resolves every "it depends" into a concrete decision with a stated cost.
- Closes by asking the interviewer one informed question, e.g. "how does your team handle
  the feedback loop between recommendations and the training data today?"

## Post-session debrief (10 min)

1. Score the weighted rubric immediately, phase by phase, while the recording is fresh.
2. For each phase scored under 6: reopen `ml-system-design-cases.md` and redo that phase
   of the case untimed.
3. Rewatch the moment of the first phase transition - the most common failure is still
   talking about data when the interviewer moves to features.
4. Re-say the full framework skeleton aloud until it takes under 3 minutes without notes.
5. Log the score in `tracker/` and set the target: repeat this session in 5 days, same
   case, score >= 8.
6. Write down every number you produced this session - QPS, storage bytes, latency
   budget, index size - and rehearse them as flash cards for the repeat session. Numbers
   you already produced once become free points the second time.
7. If Phase 6 (serving) or Phase 7 (monitoring) scored below 6, read the LLM serving and
   observability sections in the course module on inference deployment before the repeat
   session - the gap is knowledge, not practice.
