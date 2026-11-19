# L1 — Components, JSX, props

**Goal:** by the end of this lesson you have a React app running on
`localhost:5173` that renders a Sampark AI conversation from a hardcoded array.
No state, no API. That's L2 and L5.

**Time:** 60–90 minutes, including setup.

---

## 1. Setup (10 minutes)

```powershell
cd C:\xampp\htdocs\learning-playground\09-projects\sampark-ai
npm create vite@latest web -- --template react
cd web
npm install
npm run dev
```

Open `http://localhost:5173`. You should see the Vite + React placeholder page.

What just got created:

```
web/
├── index.html          # the ONLY html page. <div id="root"></div> is the mount point
├── package.json        # scripts: dev, build, preview
├── vite.config.js      # dev server + proxy config (used in L5)
└── src/
    ├── main.jsx        # ReactDOM.createRoot(...).render(<App />)  ← entry point
    ├── App.jsx         # your first component
    └── index.css
```

**Delete** `src/App.css`, `src/assets/react.svg`, and everything inside
`src/App.jsx`. Keep `index.css` (we'll style in P4).

### The one line that explains React

```jsx
// src/main.jsx
ReactDOM.createRoot(document.getElementById("root")).render(<App />);
```

"Take the `#root` div and render my component tree into it." That's it. There is
no server rendering, no Blade, no `<?php`. The browser downloads JS, JS builds
the DOM. **One page, forever.**

---

## 2. A component is a function

```jsx
// src/App.jsx
function App() {
  return <h1>Namaste, Sampark AI</h1>;
}

export default App;
```

Rules that are not optional:

| Rule | Why |
|---|---|
| Name starts with a **capital letter** | `<app />` is treated as an unknown HTML tag; `<App />` is your function |
| Returns **one** root element | or a fragment `<>...</>` |
| No `class`, use `className` | `class` is a reserved word in JS |
| All tags must close | `<br />`, `<img />` — JSX is stricter than HTML |
| `{}` for JS values | `{2 + 2}` renders `4`; `<?= 2 + 2 ?>` is the PHP equivalent |

### PHP → JSX cheat sheet

| PHP / Blade | JSX |
|---|---|
| `<?= $name ?>` | `{name}` |
| `<?php if ($x): ?> … <?php endif; ?>` | `{x ? <A /> : <B />}` or `{x && <A />}` |
| `<?php foreach ($items as $i): ?> … <?php endforeach; ?>` | `{items.map(i => <Row key={i.id} />)}` |
| `@include('partial')` | `<Partial />` |
| `class="card"` | `className="card"` |
| `style="color:red"` | `style={{ color: "red" }}` (object, camelCase) |

---

## 3. Props: the arguments of a component

```jsx
function ChatBubble({ text, mine }) {
  return (
    <div className={mine ? "bubble mine" : "bubble"}>
      {text}
    </div>
  );
}

function Conversation() {
  return (
    <div className="conversation">
      <ChatBubble text="Fees kya hai?" mine={true} />
      <ChatBubble text="Class 10 ka fee ₹2,500/month hai." mine={false} />
    </div>
  );
}
```

`ChatBubble` receives **props** — one object, destructured in the signature.
Same idea as a PHP function's parameters:

```php
function chatBubble(string $text, bool $mine): string { ... }
```

**Props are read-only.** A child must never do `props.text = "..."`. Data flows
**down**. If a child needs to change something, the parent passes a function
down (that's L2).

---

## 4. Lists: `.map()` + `key`

Hardcode two bubbles and you'll hardcode two hundred. Render from data:

```jsx
const messages = [
  { id: 1, text: "Fees kya hai?", mine: true },
  { id: 2, text: "Class 10: ₹2,500/month. Class 12: ₹3,500/month.", mine: false },
  { id: 3, text: "Hostel hai kya?", mine: true },
  { id: 4, text: "Ye main confirm nahi kar sakta — apna number chhod dijiye.", mine: false },
];

function Conversation({ messages }) {
  return (
    <div className="conversation">
      {messages.map((m) => (
        <ChatBubble key={m.id} text={m.text} mine={m.mine} />
      ))}
    </div>
  );
}

function App() {
  return (
    <main className="app">
      <h1>Anand Classes — AI Receptionist</h1>
      <Conversation messages={messages} />
    </main>
  );
}
```

**Why `key`:** React diffs the list between renders. The key is the identity of
each row. Use a stable id from your data. **Never use the array index** as a key
once the list can reorder or grow — React will keep the wrong row's local state
and you get the classic "the text jumped to the wrong bubble" bug.

---

## 5. Run it, then break it on purpose

Do these four experiments. Reading them is not the same as watching them fail.

1. Rename `ChatBubble` to `chatBubble` and use `<chatBubble />`. What renders?
   *Answer: nothing — lowercase means "unknown HTML tag" to React.*
2. Remove `key` from the map. Open the browser console. What warning appears?
3. Change `className` to `class`. Console warning? Does the style still apply?
4. Return two sibling `<div>`s from a component without wrapping. What error?

Errors 2 and 4 are the two most common React errors you'll hit all track. You
now know them by sight.

---

## 6. Render the real Sampark data shape

The backend returns `{ reply, intent, lead_captured }` and takes
`{ business_id, message, phone }`. Model the UI on that shape now, so L5 is a
5-line change instead of a rewrite:

```js
// what the UI stores, one object per turn
{ id, role: "user" | "bot", text }
```

`role` is a better field than `mine` — it's what you'll send to the API and
what you'll reuse on mobile. Use `role`.

---

## Your exercise (your code, no AI autocomplete)

1. Build the app above with `role` instead of `mine`, and a `messageCount`
   label under the conversation ("4 messages").
2. Extract a third component `Header({ businessName, tagline })` and use it twice
   with different data.
3. Add a `lead` marker: when a message has `leadCaptured: true`, render a small
   badge `● lead` next to the bubble. (Conditional rendering — L2 preview.)
4. Paste your `App.jsx` here for review.

## Drill — answer in your own words

1. What does `ReactDOM.createRoot(root).render(<App />)` do, in one sentence?
2. Why must a component name start with a capital letter?
3. Props vs a PHP function's parameters — what's the same, what's stricter?
4. What does `key` do, and what goes wrong if you use the array index?
5. Rewrite in JSX: `<?php foreach ($msgs as $m): ?><p><?= $m['text'] ?></p><?php endforeach; ?>`
6. Your component returns two `<div>`s and React throws. What are the two fixes?

## Checklist before moving to L2

- [ ] `npm run dev` runs with no console errors
- [ ] conversation renders from the `messages` array, not hardcoded bubbles
- [ ] `Header` used twice with different props
- [ ] you have seen the missing-key warning with your own eyes
- [ ] your code is committed

```powershell
git add 09-projects/sampark-ai/web
git -c user.name="hiiiiiiiiiiiiiii" -c user.email="hiiiiiiiiiiiiiii@users.noreply.github.com" commit -m "sampark web: L1 components, jsx, props"
```

Commit `web/` but keep `web/node_modules` out — add `09-projects/sampark-ai/web/node_modules/`
to the repo `.gitignore` if `git status` shows it.
