# Personal LMS implementation plan

**First release goal** — Open the app on Android, resume the pending Kadane drill, answer offline, reconnect, see feedback and find the next review on the calendar. Prove the same engine works for a timed aptitude test before expanding the catalogue.

Planning assumptions include one developer, a private pilot, Android first and iOS from the same React Native / Expo TypeScript project. Estimates are full-time engineering weeks, subject to the first technical trial. No production data or external AI service is needed for the pilot.

## What a learner does

1. **Set a goal.** Pick an exam, role or custom subject. Enter a target date, daily minutes, preferred language and available days. Map the syllabus or job description to skills. Allow multiple goals and share progress on overlapping skills.
2. **Find a starting point.** Take a short diagnostic or resume imported work. Mark untested skills as unknown. Show gaps, prerequisites and the next recommended task.
3. **Study today.** Divide available time into sessions of up to 25 minutes. Start with overdue recall, then a weak high-weight skill, then mixed practice. Fit tasks within the budget. Show what was deferred and reschedule missed days without doubling tomorrow's workload.
4. **Learn one concept.** Show a plain explanation, a worked example and a small numbered drill. For Python, offer PHP parallels. Let the learner request a hint, explain in their own words and retry a different example.
5. **Review mistakes.** Save original answer, correction, reason, confidence, time and hints. Group errors by concept, careless mistake and time pressure. Generate an editable revision note and a follow-up exercise.
6. **Check readiness.** Each week show syllabus coverage, first-try accuracy, delayed recall, time per question and recent unseen mock scores. Show sample sizes and gaps. Offer a revised plan and exportable journal. Avoid predicting a guaranteed pass.

**Mobile navigation** — Today, Library, Practice, Review and Progress. Today always offers Resume. Library holds courses, downloads and search. Practice switches between drills, mocks and interview rounds. Support screen readers, scalable text, accessible contrast and reminders with quiet hours.

## One engine with different assessment rules

| Mode | Configuration | Evidence of progress |
|---|---|---|
| General study | Subject → module → lesson → skill, prerequisites, text, diagrams, audio/video links, notes and flashcards | Recall on a new example after a delay |
| Competitive exam | Versioned syllabus, section weights, time limits, navigation restrictions, language, marks, penalties and cutoffs | Section scores, unanswered items, pacing and full mock trends |
| Interview | Job description, skill matrix, resume projects, timed coding, technical discussion, system design and behavioral rounds | Independent solutions, tested edge cases, complexity explanation and rubric feedback |

Start with single choice and numeric answers. Add multi-select with explicit partial credit rules, short text, essays, code and spoken answers in later phases. Each exam template records its source, review date and supported rules. Block publishing when a rule is unsupported. Require a reviewer for subjective scores. Add practical or oral assessments through rubrics.

**Scoring fixture** — In a sample +4/−1/0 exam, 3 correct, 1 wrong and 1 skipped must yield 11/20. Pin question and scoring versions when a mock starts. Keep answer keys server-side, autosave responses and release explanations after submission. Use server deadlines and finalize once on expiry. Timed scored mocks require connectivity. Offline practice remains available separately.

**Personal interview track** — Begin with Python and DSA, then SQL, backend APIs, ML fundamentals, model evaluation, LLM retrieval, deployment, system design and project storytelling. For Kadane, trace [5, −3, 5], [−2, −3, −1] and [1, −2, 3, −1] before writing Python. Verify expected best sums of 7, −1 and 4. Ask why the all-negative case matters. Later run a mock round with an unseen problem and score correctness, reasoning, complexity and communication separately.

**Review rule for the pilot** — Schedule an incorrect answer for a retry in the session and tomorrow. A hinted success stays due tomorrow. Independent successes advance through 1, 3, 7, 14 and 30 days. Track first attempts separately from retries. Use the learner's local calendar and store timestamps in UTC. Validate the rule against delayed recall before tuning it.

## Architecture and data

- **backend/** — One Laravel Rust API with modules for identity, catalogue, planning, assessments, reviews and reports. Follow the [official request lifecycle](https://laravel.com/rust/docs/lifecycle). Register shared services in src/app.rs. Apply explicit API authentication, rate limits and ownership checks before handlers. Validate input, call domain logic, commit changes and record request duration. Pin the tested 0.x release and lock dependencies.
- **mobile/** — React Native with local SQLite for downloaded lessons, drafts and pending submissions. Store tokens in platform secure storage. Show pending, synced and failed states. Purge private local data on sign-out after warning about pending work.
- **admin/** — Start with validated Markdown/CSV imports. Later add a web editor for author, reviewer and publisher roles, preview, corrections, version history and rollback.
- **Infrastructure** — PostgreSQL as the authoritative store, object storage for private media, background jobs for imports, notifications and optional AI. Start with database jobs. Add Redis only when measurements justify caching or queue changes. Keep AI outside scoring and answer submission.
- **contracts/** — Versioned OpenAPI definitions, sample payloads and shared scoring fixtures. CI checks mobile and backend compatibility.

| Data group | Main records and constraints |
|---|---|
| Learners | users, devices, goals, availability, role grants scoped to owner |
| Content | courses, lessons, skills, prerequisites, question versions, source references |
| Exams | templates, section rules, attempts, pinned items, answer revisions, results |
| Learning | study tasks, immutable answer events, review schedules, notes, interview rubrics |
| Operations | import batches, source ID mappings, queued jobs and audit events |

**First API path** — Under /api/v1, implement sign-in, GET /today, GET /lessons/{id}, POST /attempts, POST /attempts/{id}/answers, POST /attempts/{id}/submit and GET /reviews. Download an authorized practice attempt before going offline. Queue answers with stable client event IDs and sequence numbers. On reconnect replay in order. Enforce uniqueness per learner and event, reject changed payloads with reused IDs and flag stale edits for resolution. Save the answer, grade and next review atomically. Return the saved result on duplicate delivery. Test two devices, interrupted sync and cross-account access.

## Reuse existing work safely

1. Read [the checkpoint](CURRENT-STATE.md), [Python queue](old/placement/150-PROBLEMS-PYTHON-MASTER.md) and [interview bank](old/16-500-interview-qa/README.md). Start with one reviewed lesson and a small original aptitude set.
2. Open old/tracker/study.db read-only. Map subjects, lessons, skills and practice_questions to catalogue records. Inspect answer_logs and drill_log for overlaps before mapping history. Preserve original IDs and dates. Keep private journal imports opt-in.
3. Dry-run into staging, report duplicates, unmapped rows and broken links, then compare counts and sample scores. Re-running the same batch must add zero duplicates. Roll back by batch ID. Leave old/ unchanged and check reuse rights before sharing any material.

## Delivery milestones

| Weeks | Deliverable | Acceptance check |
|---|---|---|
| 1 | Laravel Rust compatibility trial, PostgreSQL migration, authenticated API, Android development build and CI | A physical phone loads a protected lesson. Verify transactions, token revocation, restart recovery and baseline latency. Document any framework gaps before expanding. |
| 2–3 | Today, Kadane lesson, local drafts, deterministic feedback, review queue and first importer | Complete the first release goal. Replaying an offline answer produces one grade and one review. |
| 4–5 | Goal setup, diagnostic, daily planner, timed mocks and score report | Configure two distinct exam templates without changing code. Pass penalty, skip, timeout, resume and double-submit tests. |
| 6–7 | Interview rounds, mistake notebook, journal export and weekly progress | Complete a Python mock and a project discussion. Weak skills generate targeted follow-ups. |
| 8–9 | Content editor, optional AI tutor, reminders and iOS pilot | Publish and roll back a lesson. Verify both mobile platforms work with AI disabled. |
| 10 | Performance, accessibility, recovery tests and private release | Meet the release checks below and complete a seven-day learner trial. |

**Later extensions** — Voice interviews with explicit recording consent, multilingual courses, full media downloads and automated coding tests. Until an isolated execution service with resource limits, disabled networking and disposable environments passes review, use manual code rubrics. Never execute learner code in the API process.

## Performance and release checks

- Proposed targets on documented staging hardware with 100,000 questions, 1 million answer events and 100 concurrent learners for 15 minutes. Measure server p95 below 150 ms for Today and 250 ms for answer writes, with fewer than 0.5% unexpected failures. Report cold and warm runs separately. Check query plans and index reviews by learner and due date. These are targets awaiting measurement.
- Measure cached Today under one second on a named mid-range Android device. Test airplane mode, process termination, flaky connections and app upgrades with queued answers.
- Require TLS, account isolation tests, secret management, private media permissions, redacted logs, account export/deletion and a tested database restore. Monitor latency, errors, sync backlog and job failures. Rehearse rollback before release.
- AI tutor uses reviewed lesson excerpts with source links, asks one question at a time and labels uncertain feedback. Require opt-in before sending personal content externally. Cap cost per user, test incorrect hints and support reporting. Keep live mock keys and private notes out of prompts.
- During the pilot record whether the learner can finish a lesson, resume after interruption, understand a correction and recall it days later. Use those results to prioritize the next release.
