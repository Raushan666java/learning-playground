# Full-stack track — FastAPI + React (web) + React Native (mobile)

One app, built three times in the same repo: the same chat that already works in
`09-projects/sampark-ai/` gets a real web UI and a real mobile app on top of the
same FastAPI backend.

**Why this project and not a todo app:** the backend exists, the API is written,
the domain is yours, and the finished thing is sellable to a Patna business for
₹12,000. You are not learning React to learn React.

```
        React (web)          React Native (mobile)
        localhost:5173       Expo Go on your phone
              │                      │
              └──────► FastAPI ◄─────┘
                    localhost:8000
                   POST /chat
                   GET  /leads/{business_id}
                   GET  /stats/{business_id}
```

## The trap this track avoids

> "Teach me all concepts, then I'll build the project."

Nobody learns React that way. React has about 12 concepts that matter and you
understand them by using them, in order, each one adding a feature to the same
app. By the end you have 12 concepts and a working product; the other way you
have 12 half-concepts and no product.

So: **every lesson ends with a working piece of the app.** Nothing is learned
"for later".

---

## Prerequisites (already true on this machine)

```
node -v   → v24.18.0
npm -v    → 11.16.0
python    → 3.x with fastapi + uvicorn (sampark-ai already runs)
```

You need zero React experience. You need to read PHP confidently — you do.

---

## Phase 0 — The JavaScript you actually need (1 lesson)

You know PHP. This is the diff, not a language course.

| Concept | Why it bites PHP devs |
|---|---|
| `let` / `const` | no `$`, block scoping, `const` ≠ immutable object |
| arrow functions | `($x) => $x * 2` — no `function` keyword, no `$this` |
| template literals | `` `Hi ${name}` `` not `"Hi " . $name` |
| destructuring | `const { reply, intent } = response` |
| spread | `[...old, newItem]` — the basis of "never mutate state" |
| `.map/.filter/.find/.reduce` | replaces `foreach` for building UI and lists |
| promises + `async/await` | no blocking; every API call is async |
| `fetch` | the actual HTTP client you'll use |
| modules | `import x from "./x"` / `export default` |
| `===` and truthiness | `0`, `""`, `null` are falsy; `[]` and `{}` are **truthy** |
| optional chaining | `lead?.phone ?? "—"` |

**Deliverable:** 10 tiny functions in `practice/p0-js.js`, written by hand.

---

## Phase 1 — React core on the web (3 lessons)

**L1 — components, JSX, props**
A component is a function returning markup. Capital letter = component.
`className` not `class`. `{}` not `<?= ?>`. Props are read-only arguments.

**L2 — state, events, forms, lists**
`useState`, re-render, controlled inputs, `onSubmit` + `preventDefault`,
`.map()` + `key`, conditional rendering with `? :` and `&&`, why mutating state
silently does nothing.

**L3 — effects and data fetching**
`useEffect` + cleanup, `fetch` in an effect, loading / error / empty states, why
a missing dependency array causes an infinite loop, lifting state up.

**Deliverable:** chat UI running on **fake in-memory messages**.

---

## Phase 2 — Connect to the real FastAPI backend (2 lessons)

**L4 — the HTTP contract**
`POST /chat` with `{business_id, message, phone}`, response
`{reply, intent, lead_captured}`. Read the real code:
`09-projects/sampark-ai/app/main.py`.

**L5 — CORS, env vars, dev proxy**
What CORS actually blocks (the browser, not the server), `VITE_API_URL`,
`vite.config.js` proxy so `/api` → `localhost:8000`, error surfaces instead of
silent failures, aborting a request when the user leaves.

**Deliverable:** a chat that answers from the real engine, including the
"hostel hai kya?" → lead-captured path.

---

## Phase 3 — Structure that survives 3 months (2 lessons)

**L6 — folders, custom hooks, context**
`components/`, `pages/`, `api/`, `hooks/`. Extract `useChat()` so the component
stops being 200 lines. `useContext` for the selected business.

**L7 — routing + a second screen**
`react-router-dom`: `/chat` and `/leads`. Leads table fed by
`GET /leads/{business_id}`. This is the screen a client actually pays for.

**Deliverable:** two-page app — talk to the bot, then read the captured leads.

---

## Phase 4 — Make it look like money (1 lesson)

Mobile-first CSS (plain CSS or Tailwind, your call), responsive chat bubble
layout, loading skeletons, toast on "lead captured", empty states, disabled
send while pending, `aria-label` on icon buttons, dark-mode-safe colors.

**Deliverable:** a UI you can screen-record for the sales demo.

---

## Phase 5 — React Native, same brain (3 lessons)

**L8 — Expo, and what changes**
`npx create-expo-app`, Expo Go on your phone, QR scan. `div`→`View`,
`p`→`Text`, `input`→`TextInput`, `button`→`Pressable`, `ul`→`FlatList`,
`style={{}}` with camelCase props instead of CSS files.

**L9 — layout and keyboard**
Flexbox defaults (column, `flex: 1`), `StyleSheet.create`, `SafeAreaView`,
`KeyboardAvoidingView` so the input isn't hidden, `Platform.OS`,
`StatusBar`.

**L10 — talking to FastAPI from a phone**
`localhost` means the *phone*, so use your laptop's LAN IP
(`http://192.168.x.x:8000`), run uvicorn with `--host 0.0.0.0`, and keep CORS
open in dev. Android blocks cleartext HTTP in release — note it, fix it at
deploy.

**Deliverable:** the same chat working on your phone, on real 4G.

---

## Phase 6 — Ship it (1 lesson)

`npm run build` → static files behind nginx on your existing server, FastAPI
proxied at `/api`, one domain, HTTPS via certbot. Mobile: EAS build → APK link
you can WhatsApp to a client.

**Deliverable:** a live URL + an APK. Both things you can put in a proposal.

---

## Phase 7 — Turn it into money and interviews (1 lesson)

README with screenshots, a 2-minute demo video, the four interview answers this
project gives you (state vs props, why RN, how you'd scale it, what you'd
measure), and a pricing line: setup ₹12,000 + ₹4,000/month.

---

## Honest time budget

| Phase | Evenings | What you can do at the end |
|---|---|---|
| P0 | 1 | Read React code without freezing |
| P1 | 3 | Build a static UI from a design |
| P2 | 2 | Wire a UI to any REST API |
| P3 | 2 | Structure an app someone else can maintain |
| P4 | 1 | Make it look professional |
| P5 | 3 | Ship a mobile app to a phone |
| P6 | 1 | Deploy it publicly |
| P7 | 1 | Sell it and answer interview questions about it |

**14 evenings ≈ 3 weeks at 1 hour, 2 weeks at 1.5 hours.** Not 14 days of
8-hour study.

---

## What NOT to learn now (and why)

| Skip | Reason |
|---|---|
| Redux / Zustand / MobX | `useState` + context is enough until you have 20 screens |
| Next.js | Adds SSR/routing/server concepts on top of React. Learn after P6, when a job asks |
| TypeScript (deep) | Valuable, but learn it after React clicks — mixing both early doubles the confusion. Add types in P3 optional |
| GraphQL | Your backend is REST. Nobody is asking you for GraphQL in Patna |
| Jest/Testing Library | Nice to have; not what gets a client or a job at your level |
| Tailwind vs CSS debate | Pick one, move on |
| React Native CLI (bare) | Expo is the same React Native with 10% of the setup pain |

---

## Rules for this track

1. **Exercises are your code.** No AI autocomplete in the editor, no pasting
   generated components. Ask me for the concept, the explanation, and the review
   — never the finished file. (You set this rule; it exists because you don't
   want to atrophy.)
2. **Every lesson ends with a running app**, not notes.
3. **Type the errors you get, verbatim.** React errors are readable once you
   know the three common ones: `Objects are not valid as a React child`,
   `Each child in a list should have a unique key`, and
   `Cannot read properties of undefined`.
4. **One concept at a time.** If a lesson takes two evenings, it takes two.
5. **Commit after every lesson**, so a broken evening is one `git checkout` away.

## Progress

| Lesson | Status |
|---|---|
| P0 JS diff | ☐ |
| L1 components/JSX/props | ☐ |
| L2 state/events/lists | ☐ |
| L3 effects/fetch | ☐ |
| L4 API contract | ☐ |
| L5 CORS/env/proxy | ☐ |
| L6 hooks/context | ☐ |
| L7 routing + leads page | ☐ |
| P4 styling | ☐ |
| L8 Expo basics | ☐ |
| L9 layout/keyboard | ☐ |
| L10 phone → API | ☐ |
| P6 deploy | ☐ |
| P7 package | ☐ |

Files for each lesson land in this folder as we go: `01-react-core.md`,
`02-state-and-lists.md`, … The roadmap above is the syllabus; the numbered
files are the lessons you actually work through.
