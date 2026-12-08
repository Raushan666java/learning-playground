# Learning Playground LMS build plan

Research and planning baseline: December 8, 2026.

Keep all new LMS code under `learning-playground`. Use the existing AI Agent Engineering labs as the first course. The initial audience is self-directed developers learning through runnable exercises. The core workflow is to pick a learning path, read a lesson, run a lab, submit evidence, receive feedback, and resume on another device.

## Implemented learner and instructor workflow

Learning Playground uses active recall, hands-on practice, self-explanation, feedback, and spaced review throughout the AI Agent Engineering course. Each lab starts with a recall prompt. The learner runs the lab, explains the result from memory, checks their explanation against the lab, then rates their recall. The MySQL scheduler advances through 1, 3, 7, 14, and 30 days on successful review and returns to a one-day interval when more practice is needed.

The current Next.js and React Native clients support learner sign-in, enrollment, shared progress, a knowledge check, reflections, scheduled review, evidence submission, and certificates. The Next.js instructor interface includes a submission queue, feedback, and publishing for course titles and objectives. Existing learners retain their enrolled version. The course uses seven stable Python lab IDs.

The project still needs a general multi-course editor, a question bank, full rubric management, native offline downloads, production account recovery, and deployment. Use the release criteria below to track that work.

### Study dashboard

The web and mobile home screens show the next incomplete lab and due reviews for the signed-in learner. The shared API derives both from the actual enrollment, lab progress, and review schedule. Opening a due item returns to that lab's recall prompt. Grading and course publishing remain in the instructor web workspace.

The next release gate is a learner pilot using the current course. Observe whether learners can find their next task without guidance, complete a review before reopening the source, and use feedback to improve a submission. Expand the catalog and authoring model after the pilot verifies the workflow.

## What to take from existing platforms

Use **Canvas as the primary LMS reference** for modules, placement-based recommendations, submissions, rubric grading, and web-to-mobile continuity. Use **DataCamp as the reference for the coding lesson experience**. The first lesson flow is objective â†’ runnable lab â†’ checkpoint â†’ feedback â†’ next lesson. Keep the existing terminal-based Python labs for the first release. Add short native practice activities when the shared web and mobile progress flow is stable.

| Reference | Design decision for Learning Playground |
| --- | --- |
| [Moodle mobile](https://docs.moodle.org/502/en/Moodle_app_features) | Put courses, progress, and grades within easy reach. Make downloads explicit and show pending sync and storage usage. |
| [Canvas Mastery Paths](https://community.instructure.com/en/instructure/kb/articles/662760-unknown) and [SpeedGrader](https://community.instructure.com/en/instructure/kb/articles/662775-what-is-speedgrader) | Use placement to recommend a starting module and follow-up practice. Let learners revisit foundations. Give instructors one view for a submission, rubric, and feedback. |
| [DataCamp interactive learning](https://www.datacamp.com/interactive-learning) and [DataCamp Mobile](https://www.datacamp.com/mobile) | Pair short instruction with hands-on practice and feedback. Keep mobile sessions short and carry the learner's progress across devices. |
| [Open edX course development](https://docs.openedx.org/en/ulmo/educators/references/course_content_development.html) | Give instructors a web workspace for structured content, learner previews, and publishing. Pin each enrollment to its published course version. |
| [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Target WCAG 2.2 AA on web. Test keyboard focus, accessible authentication, text scaling, and screen readers on learner and instructor flows. |
| [1EdTech](https://www.1edtech.org/specifications) and [QTI](https://www.1edtech.org/standards/qti/versions) | Keep assessment and certificate models exportable. Prioritize QTI for question portability, LTI Advantage for external tools, and Open Badges for portable credentials when partners need them. |

## Product experience

| Surface | Screens and behavior |
| --- | --- |
| Learner web | Public catalog and course outline, dashboard with Continue Learning, placement assessment, lesson reader with source and copyable commands, quiz, lab submission, grades and feedback, certificate, account settings. |
| Learner iOS and Android | Home, Catalog, Downloads, and Profile. Deep-link into a lesson, resume reading, take quizzes, review feedback, and send a lab link to desktop when a terminal is required. Show download and sync state per item. |
| Instructor web | Course list, structured editor, preview as learner, publish confirmation, question bank, review queue, rubric grading, and progress export. Include a clear draft and published status for each course. |
| Admin web | Manage role assignments, review publishing and grading audit history, support enrollment corrections, and process account export and deletion requests. |

The lesson layout starts with an objective, prerequisites, and estimated time, followed by the walkthrough, command, expected output, and checkpoint. Distinguish reading progress, submitted evidence, and graded mastery in the interface. Use a consistent color and typography system across platforms, with a course outline beside the reader on desktop and an accessible outline drawer on small screens.

## Releases and acceptance criteria

| Release | Deliverables | Acceptance criteria |
| --- | --- | --- |
| 0 Â· Local learner flow | Responsive web app, seven Python labs, source viewer, next incomplete lesson, MySQL progress | A learner can open every lab and mark or undo completion. Progress survives server restart and stays isolated between browsers. |
| 1 Â· Account-based beta | Responsive web catalog, enrollments, authenticated progress, diagnostic placement, shared API, Android and iOS apps | A learner enrolls on web, completes a lesson on Android or iOS, and resumes on another signed-in client. Each platform passes screen reader and keyboard or touch checks. |
| 2 Â· Assessment and authoring | Instructor drafts and previews, publishing, question bank, quizzes, submission evidence, rubric grading and feedback, completion certificates | An instructor publishes an updated course version. Previously enrolled learners retain their progress. Quiz scoring and certificate eligibility follow the published version's rules. |
| 3 Â· Mobile reliability and operations | Downloadable reading material, offline progress queue, notification preferences, support tools, analytics, backups and deployment | Offline actions converge after reconnect. Staging restore recovers enrollments and submissions. Web deployment and both app-store builds pass release checks. |

## Architecture

- **Web and mobile.** Keep the browser app and build native Android and iOS clients with Expo and React Native, subject to a build spike. Share TypeScript API contracts, content schemas, and progress rules. Use a responsive sidebar and reader on web, and a course outline, reader, and downloads screen on mobile.
- **Service.** Version the JSON API before shipping mobile. Expose catalog, enrollments, lesson content, progress, attempts, submissions, and instructor publishing. Add managed sign-in with a browser session cookie and native OAuth authorization code with PKCE. Apply authorization to each user-scoped read and write. Start with learner, instructor, and admin roles.
- **Data.** Use MySQL before the hosted beta. Model users, courses, course versions, modules, lessons, enrollments, progress, assessments, attempts, submissions, feedback, and certificates. Pin enrollments to course versions. Enforce uniqueness on enrollment, progress per lesson, and certificate issuance. Put downloadable assets and evidence uploads in object storage with scoped access.
- **Content.** Give every lab a stable ID. Add objectives, prerequisites, commands, expected output, and assessment criteria. Import existing Markdown and Python through a validated manifest. Keep Python execution in the learner's environment initially. Evaluate isolated execution as a separate feature with CPU, memory, disk, time, and network limits.
- **Sync.** Prefer explicit completion writes that are safe to retry. Add idempotency keys for submissions and a server revision for offline progress. When edits conflict, retain the latest accepted server revision and surface rejected offline updates for review.

Use a modular TypeScript service, a Next.js App Router web client, and Expo/React Native clients. Keep one deployable API and one MySQL database through beta. Choose hosting and identity providers after a staging spike verifies web sign-in, native callbacks, database backup, and rollback.

| API contract | Behavior to enforce |
| --- | --- |
| `GET /api/v1/courses`, `GET /api/v1/courses/{slug}` | Expose published catalog metadata and preview content. Check enrollment for restricted lessons. |
| `POST /api/v1/enrollments` | Return the existing enrollment on repeated requests and pin the first enrollment to the published version. |
| `GET /api/v1/me/dashboard`, `PUT /api/v1/enrollments/{id}/progress/{lessonId}` | Return the resume target and progress revision. Require ownership, validate the lesson version, and accept explicit state changes with a revision precondition. |
| `POST /api/v1/assessments/{id}/attempts`, `POST /api/v1/attempts/{id}/submit` | Apply attempt limits on the server, score against the assessment snapshot, and make submission safe to retry. |
| `POST /api/v1/enrollments/{id}/submissions`, `PUT /api/v1/submissions/{id}/grade` | Preserve submitted evidence and rubric version. Restrict grading to assigned instructors and audit grade changes. |
| `POST /api/v1/instructor/courses/{id}/publish` | Validate the course draft, publish an immutable snapshot transactionally, and retain earlier versions. |

Store resume location independently of completion. Cache downloadable lesson snapshots by version. Keep timed assessments and authoritative grade changes online. Give the learner a retry path for expired credentials, version conflicts, and failed uploads.

## Backup and migration

- The pre-modernization archive is `backups/learning-playground-pre-modern-lms-20261208-113531.tar.gz` at the repository root. It contains 86 tracked and non-ignored working-tree files, including the prior LMS and curriculum. The backup omits ignored local data and environment secrets. SHA-256 is `0B167135D5923BC74CF291D7F9B8D40D4A9252EECC67AC34A8CFB090C99E0008`.
- To restore for comparison, verify the checksum with `Get-FileHash` and extract into an empty directory with `tar -xzf <archive> -C <empty-directory>`. Run the archived web app from that directory before replacing any deployed version.
- Migrate the seven labs from `api/catalog.mjs` into a versioned manifest. Keep their IDs and source paths. Add an import preview that reports broken paths, duplicate IDs, and missing objectives before writing records.
- If a learner has local MySQL progress, offer an explicit import after sign-in using the current browser session and stable lesson IDs. Import it as self-reported completion. Preserve the original database until imported totals are verified.

## Build order after the local release

1. Turn the existing catalog into a versioned course manifest. Add the placement assessment and link each starting level to its first lab. Build one complete course with lab prerequisites, commands, and expected outputs.
2. Introduce identity, migrations, enrollments, and a documented API. Test role and ownership checks, expired credentials, repeated writes, and enrollments pinned to old course versions.
3. Build the native catalog, lesson reader, and account sync. Verify iOS and Android on physical devices and test web on narrow screens. Cover large text, screen readers, keyboard navigation, loading, and retry behavior.
4. Build draft and publishing workflows, then add scored quizzes, rubric submissions, and certificates. Preserve published course versions and audit instructor actions.
5. Add offline reading and queued progress writes. Test airplane mode, out-of-order requests, and signing out with queued actions. Release web to staging and mobile through internal testing before production.

### First implementation sprint

| Task | Completion check |
| --- | --- |
| Freeze lab identifiers and validate the manifest | Import all seven labs and fail on duplicate IDs, missing files, and invalid prerequisites. |
| Implement versioned catalog and lesson routes | Both clients read the same course and lesson identifiers. Legacy progress still loads. |
| Build the web dashboard and native learner shell | Web and native show the same course outline. The learner can open a lab and return to the outline with position intact. |
| Wire staging identity and persistence | The same test account sees the same enrollment on web and a physical phone. A second account cannot see the first account's data. |
| Run a cross-device demo | Enroll on web, open the lesson on Android and iOS, complete it on one device, then resume on web after reload. |

## Pilot and release checks

Run a five-learner pilot with participants who already have Python installed. The pilot passes when at least four learners independently enroll, run the first lab, and resume on a second device within 15 minutes. Track first-lab completion, return rate, assessment pass rate, and sync errors.

Use CI for content validation, API integration tests, and production builds. Run end-to-end checks for learner, instructor, and admin roles, including interrupted writes and course version changes. Before launch, verify migrations, a backup restore, logs without secrets, deployment rollback, store signing, and account deletion. Production hosting, identity provider, and app-store accounts remain release dependencies.

Use automated accessibility checks alongside manual keyboard, VoiceOver, and TalkBack checks. Set an initial staging target of p95 under 400 ms for authenticated course reads with 50 concurrent learners and a seeded course catalog. Verify database restoration with a target recovery point of 24 hours and a recovery time of four hours before the pilot. Record measured results before treating these targets as met.
