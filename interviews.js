// Stable keys keep practice history independent of catalog ordering.
const rounds = [
  [
    "pairs",
    "Coding",
    "Two sum",
    "coding-problems",
    "Find two different indices whose values add to 9 in [2,7,11,15]. Explain and write your algorithm.",
    "Return a valid pair for [3,3,4] and target 6. What if no pair exists?",
    "Scan once. Before storing x at index i, look up target − x in a map of earlier indices. This prevents reuse of i. Return the two indices, or an agreed missing value. Expected O(n) time and O(n) space.",
  ],
  [
    "search",
    "Coding",
    "Binary search",
    "algorithms",
    "Return the first position of 4 in [1,4,4,7]. Explain the loop invariant.",
    "Find the insertion position of 5 in [1,4,4,7]. What about an empty array?",
    "Maintain a half-open interval [lo, hi). Values left of lo are smaller than the target. If a[mid] is smaller, advance lo to mid + 1, otherwise set hi to mid. At convergence the insertion index is lo. Check bounds and equality for an exact match. O(log n).",
  ],
  [
    "graph",
    "Coding",
    "Graph traversal",
    "data-structures",
    "Find the fewest bus connections between stops in an unweighted graph.",
    "Find the closest exit in a grid of walls and open cells. How do you handle cycles?",
    "Use a queue and visit in layers. Mark each node when enqueued. The first arrival has minimum edge count because all steps cost one. Return unreachable if the queue empties. O(V + E).",
  ],
  [
    "dp",
    "Coding",
    "Dynamic programming",
    "algorithms",
    "Count ways to climb 5 stairs taking 1 or 2 steps. Derive the recurrence.",
    "How many ways are there for 6 stairs? Reduce the extra space.",
    "Partition by last step. f(n) = f(n−1) + f(n−2), with f(0) = f(1) = 1. Keep the last two counts. The answers are 8 and 13 in linear time.",
  ],
  [
    "sql",
    "Core CS",
    "SQL & databases",
    "database-management-systems",
    "Write SQL to count orders per customer, including customers without orders.",
    "Return only customers with no orders. Explain how NULL affects COUNT.",
    "SELECT c.id, COUNT(o.id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id. Count a non-null order key. COUNT(*) would include the unmatched row. Add HAVING COUNT(o.id) = 0 for the second task.",
  ],
  [
    "threads",
    "Core CS",
    "Operating systems",
    "operating-systems",
    "Two threads increment a shared counter. Show a lost update and fix it.",
    "Why can checking a shared balance then withdrawing in separate steps give the wrong result?",
    "Both threads can read the same old value before either writes. Protect the entire read, check and update with one shared lock. An atomic increment suffices for a simple counter. Discuss contention.",
  ],
  [
    "network",
    "Core CS",
    "Computer networks",
    "computer-networks",
    "Explain how a browser loads a page over HTTPS on a fresh HTTP/2 connection.",
    "Why can a second request to the same site be faster?",
    "Resolve the hostname, establish TCP, negotiate TLS, send HTTP and process the response. DNS caching, connection reuse and valid cached responses can remove work on later visits.",
  ],
  [
    "oop",
    "Core CS",
    "Object-oriented design",
    "software-engineering",
    "Model checkout with card and wallet payments. How would you add a new payment method?",
    "Add a payment method that supports refunds only for some transactions.",
    "Inject a payment strategy with a common pay contract. Keep refund capability separate and check eligibility per transaction. Test success, decline and duplicate requests with fakes.",
  ],
  [
    "cache",
    "Design",
    "System design",
    "system-design",
    "Design a URL shortener. Define scale, key generation, storage and reads.",
    "A single short link goes viral. How do you absorb traffic while respecting expiry?",
    "Clarify traffic and lifetime. Map a unique code to destination and expiry with a uniqueness constraint. Cache hot reads with TTL bounded by expiry. Plan invalidation for edits. Track latency and hit rate.",
  ],
  [
    "api",
    "Design",
    "Backend APIs",
    "web-development",
    "Design an order endpoint that can safely retry after a timeout.",
    "What if two identical order requests arrive at the same time?",
    "Scope an idempotency key to the customer, store a payload fingerprint and enforce uniqueness transactionally. Replay the stored result for the same request. Reject a different payload using the same key. Handle in-flight retries explicitly.",
  ],
  [
    "parking",
    "Design",
    "Low-level design",
    "system-design",
    "Design classes for assigning parking spaces and issuing tickets.",
    "How would two entrances avoid assigning the last spot twice?",
    "Separate allocation policy, spot inventory and tickets. Reserve a compatible free spot and issue a ticket atomically. Use a conditional update or lock. Test full capacity, simultaneous entry and duplicate exit.",
  ],
  [
    "frontend",
    "Specialist",
    "Frontend engineering",
    "web-development",
    "Build an autocomplete UI. How do you handle slow and out-of-order responses?",
    "Make autocomplete accessible to keyboard users and handle a failed search.",
    "Debounce input, cancel stale requests and ignore results that no longer match. Support arrow keys, Enter and Escape with a labelled combobox and active option. Announce loading, empty and error states.",
  ],
  [
    "mobile",
    "Specialist",
    "Mobile engineering",
    "web-development",
    "Design offline lesson notes with sync after reconnecting.",
    "Two devices edit one note offline. How do you prevent lost edits?",
    "Save locally first and queue changes with unique IDs. Retry safely with backoff. Compare base versions on sync. Preserve conflicting copies and offer a merge. Test app restart and intermittent connectivity.",
  ],
  [
    "ml",
    "Specialist",
    "Machine learning",
    "machine-learning",
    "A classifier reports 99% accuracy on a dataset with 1% positives. Would you ship it?",
    "How would you choose a threshold when missing a positive is costly?",
    "An always-negative baseline reaches 99% with zero positive recall. Inspect precision, recall and the confusion matrix. Choose a threshold on validation data using error costs, then evaluate on untouched test data.",
  ],
  [
    "ai",
    "Specialist",
    "AI engineering",
    "ai-engineering-from-scratch",
    "Design a question-answering assistant grounded in course notes.",
    "How do you tell a retrieval failure from an unsupported generated answer?",
    "Chunk and index approved notes. Retrieve relevant passages and cite evidence, declining when evidence is insufficient. Evaluate retrieval against labelled passages separately from answer accuracy and citation support.",
  ],
  [
    "data",
    "Specialist",
    "Data engineering",
    "big-data",
    "Build a daily pipeline that counts unique active learners.",
    "How would you handle duplicate events and late arrivals?",
    "Define activity, timezone and event time. Deduplicate by event ID and count distinct learner IDs by date. Recompute affected partitions within a lateness window using idempotent writes. Monitor freshness.",
  ],
  [
    "ops",
    "Specialist",
    "Cloud & DevOps",
    "devops",
    "Plan a safe deployment of a new checkout service.",
    "What if errors spike for the first 5% of users?",
    "Roll out a canary, compare errors and latency against a baseline, halt on regression and revert to a compatible version. Keep schema changes backward compatible. Verify recovery before resuming.",
  ],
  [
    "qa",
    "Specialist",
    "QA & automation",
    "software-engineering",
    "Design tests for a coupon valid on orders of ₹500 or more.",
    "How would you test an expiring single-use coupon across devices?",
    "Check below, at and above the boundary. Define rounding and timezone. Test expiry, concurrent redemption and retries. Automate rules at unit level, persistence at integration level and one checkout journey end to end.",
  ],
  [
    "aptitude",
    "Campus",
    "Quantitative aptitude",
    "quantitative-aptitude",
    "A price rises 20% and then falls 20%. Find the net change.",
    "A value rises 25% then falls 20%. Is it back at the start?",
    "Start at 100. Multiplying by 1.2 and 0.8 gives 96, a 4% loss. Multiplying by 1.25 and 0.8 gives 100. The base changes after the first operation.",
  ],
  [
    "oa",
    "Campus",
    "Online assessment",
    "placement-preparation",
    "Write a function returning the first non-repeating character in swiss. Explain test cases.",
    "Return the first unique character in aabb. Define a no-result contract.",
    "Count frequencies, then scan in input order for count one. The first answer is w. Return a documented sentinel such as None for aabb or empty input. Expected O(n) time and O(k) extra space for k symbols.",
  ],
  [
    "group",
    "Campus",
    "Group discussion",
    "interview-preparation",
    "Open a group discussion on AI tools in classrooms in 45 seconds.",
    "Two teammates disagree about AI tools. Summarize both views and suggest a next step.",
    "State a position with one example. Acknowledge concerns about dependence. Invite another view and propose a pilot comparing unaided recall after a week. Avoid dominating the discussion.",
  ],
  [
    "project",
    "People",
    "Project deep dive",
    "interview-preparation",
    "Walk through one project you built. What did you personally own and why?",
    "Describe a technical decision you would change after seeing real users.",
    "Explain the user problem, your contribution, alternatives and a concrete trade-off. Trace one request end to end. Use real evidence such as a test or user observation. Be explicit about what you did not measure.",
  ],
  [
    "hr",
    "People",
    "HR & motivation",
    "job-preparation",
    "Introduce yourself for a graduate software role in 60 seconds.",
    "Why this team, and which skill are you still building?",
    "Connect your current focus to a specific project and one relevant team problem. Explain the gap honestly, what you are doing about it and how you measure progress.",
  ],
  [
    "behavior",
    "People",
    "Behavioural interview",
    "interview-preparation",
    "Tell me about a time you missed a deadline.",
    "Tell me about a disagreement during a team project.",
    "Use situation, task, action and result. Distinguish your actions from the team’s, describe how you communicated and give a specific change you made afterwards.",
  ],
  [
    "pairing",
    "Coding",
    "Pair programming",
    "coding-problems",
    "Pair with a partner to merge two sorted lists. Agree on roles and explain each choice.",
    "Switch roles. Review a merge that drops the remaining elements when one list ends.",
    "Clarify duplicates and output order. Compare both heads, append the smaller and advance its pointer. Append any remaining tail. Trace [1,3] and [2] together. Ask your partner to check empty inputs. O(n + m) time.",
  ],
  [
    "debug",
    "Coding",
    "Debugging round",
    "algorithms",
    "A loop reads a[i] while i <= length. Reproduce the failure for a one-item array and fix it.",
    "A loop uses i < length − 1 to sum an array. What is missing and how would you prevent regression?",
    "For zero-based arrays the valid range is 0 through length − 1. Use i < length. Test [], [7] and [1,2] against expected sums 0, 7 and 3. Explain the failing iteration before editing.",
  ],
  [
    "takehome",
    "Design",
    "Take-home assignment",
    "software-engineering",
    "Scope a two-hour assignment to build a searchable task list. What would you deliver?",
    "Review your submission with an interviewer. What would change at 100,000 tasks?",
    "Prioritize working search, clear setup, loading and empty states, and a few repeatable tests. Document assumptions. At scale, profile first, consider server filtering and pagination, then discuss trade-offs.",
  ],
  [
    "embedded",
    "Specialist",
    "Embedded C",
    "c-programming",
    "Design a fixed-capacity queue for sensor samples without heap allocation.",
    "Explain how to distinguish full from empty after the write index wraps around.",
    "Use a circular buffer with fixed storage, read and write indices and a count. Wrap indices modulo capacity. Specify drop or backpressure behaviour on overflow. Protect shared state if multiple contexts access it.",
  ],
  [
    "privacy",
    "Specialist",
    "Security & privacy",
    "information-security",
    "Design a privacy-conscious student progress report. Which data should each role see?",
    "How do you support a student requesting deletion of saved practice notes?",
    "Minimize collected data, separate private notes from class summaries and check access per record. Define retention, verify request ownership and test that deleted notes no longer appear in reports.",
  ],
  [
    "java",
    "Core CS",
    "Java collections",
    "java",
    "When would you use a List, a Set or a Map to store student enrolments?",
    "What happens if two equal student keys have different hash codes?",
    "Use a list for ordered entries, a set for uniqueness and a map for key-based lookup. Equal keys must have equal hash codes. Prefer immutable IDs and test repeated enrolment.",
  ],
  [
    "python",
    "Core CS",
    "Python fundamentals",
    "python-programming",
    "Why can def add(x, items=[]) unexpectedly keep data across calls?",
    "How would you allow callers to pass an empty list intentionally?",
    "Default arguments are evaluated at function definition. Default to None and create a fresh list only if items is None. Test repeated calls and a caller-owned empty list.",
  ],
  [
    "screen",
    "People",
    "Recruiter screen",
    "job-preparation",
    "Match two requirements from a real job description to evidence on your résumé.",
    "Explain a gap in your experience and how you would ramp up during your first month.",
    "Name the requirement and point to specific work you can demonstrate. Describe your own contribution, constraints and outcome. For missing experience, propose a small milestone and a feedback checkpoint.",
  ],
  [
    "manager",
    "People",
    "Hiring manager round",
    "interview-preparation",
    "A release date conflicts with a reliability concern. How would you decide what to ship?",
    "A teammate is blocked while you have a deadline. How do you prioritize?",
    "Identify customer impact, urgency and dependencies. Discuss options with the team, set a decision owner, communicate trade-offs and define a follow-up signal. Give a real example if possible.",
  ],
].map(([key, group, title, course, a, b, guide]) => ({
  key,
  group,
  title,
  course,
  prompts: [a, b],
  guide,
}));
const storageKey = "journey.interviews.v1";
let records = JSON.parse(localStorage.getItem(storageKey) || "{}");
let account = null;
export function loadPractice(user, practice) {
  account = user;
  records = user
    ? practice || {}
    : JSON.parse(localStorage.getItem(storageKey) || "{}");
}
const due = (r) => records[r.key]?.due <= Date.now();
const attempted = (r) => !!records[r.key];
const date = (ms) =>
  new Date(ms).toLocaleDateString(undefined, {
    month: "short",
    day: "numeric",
  });
const link = (r) => "#interviews/" + r.key;
const groups = [...new Set(rounds.map((r) => r.group))];
const art = `<svg viewBox="0 0 400 250" class="coding-art" aria-hidden="true">
 <g fill="none" stroke="#a99afa" opacity=".55" transform="rotate(-18 200 125)">
 <ellipse cx="200" cy="125" rx="194" ry="76"/><ellipse cx="200" cy="125" rx="174" ry="108"/></g>
 <circle cx="284" cy="112" r="96" fill="#7362dc"/>
 <g transform="rotate(7 200 120)"><rect x="97" y="49" width="236" height="161" rx="17" fill="#18193a" stroke="#c0baff" stroke-width="3"/>
 <path stroke="#635d91" d="M97 85H333"/><circle cx="118" cy="67" r="5" fill="#ffb59e"/><circle cx="135" cy="67" r="5" fill="#ffdc95"/><circle cx="152" cy="67" r="5" fill="#bafb9c"/>
 <path stroke-width="9" stroke-linecap="round" stroke="#9282ff" d="M123 111h33m18 0h81m-131 68h45"/>
 <path stroke-width="9" stroke-linecap="round" stroke="#a1eedc" d="M143 134h48m18 0h83m-149 22h84"/></g>
 <g transform="rotate(-12 79 104)"><rect x="38" y="61" width="85" height="85" rx="23" fill="#d5fa8d"/>
 <path stroke="#262150" stroke-linejoin="round" stroke-width="6" fill="none" d="M68 92l-13 12 13 12m24 0 13-12-13-12m-7-8-10 40"/></g>
 <circle cx="320" cy="193" r="34" fill="#ffbd99"/><path d="M304 194l11 11 22-25" fill="none" stroke="#252149" stroke-width="7"/>
 <path stroke="white" stroke-width="3" d="M57 189h22m-11-11v22M352 23h20m-10-10v20M164 17h12m-6-6v12"/></svg>`;
export function practicePlan(focus) {
  const pool = groups.includes(focus) ? rounds.filter(r=>r.group===focus) : rounds;
  const completed = rounds.filter(attempted);
  const reviews = rounds
    .filter(due)
    .sort((a, b) => records[a.key].due - records[b.key].due);
  const next =
    reviews.find(r=>pool.includes(r)) ||
    pool.find((r) => !attempted(r)) ||
    pool
      .slice()
      .sort((a, b) => records[a.key].due - records[b.key].due)[0];
  return {
    title: next.title, review: due(next), group: next.group, href: link(next), art,
    tried: completed.length, total: rounds.length, due: reviews.length,
    checks: completed.filter(r => records[r.key].checks === 3).length,
    groups: groups.map(name => {
      const topics = rounds.filter(r => r.group === name);
      return {name,total:topics.length,tried:topics.filter(attempted).length};
    })
  };
}
function practiceHero(selected) {
  const plan = practicePlan(selected);
  return `<section class="prep-banner">${art}<div>
    <p class="eyebrow">CSE &nbsp; / &nbsp; Interview practice</p>
    <h2>${plan.title}</h2>
    <p>${plan.group} · 10 min mock round · Explain your reasoning aloud.</p>
    <a class="action" href="${plan.href}">${plan.due ? "Review now" : "Start mock round"} &nbsp; →</a>
    <a class="prep-secondary" href="#interviews/filter/Notes">Mistake notebook</a>
  </div></section>
  <div class="prep-stats"><span><b>${plan.tried} / ${plan.total}</b> topics tried</span><span><b>${plan.due}</b> reviews due</span><span><b>${plan.checks}</b> full self-checks</span></div>`;
}
function checklist(group) {
  if (["People", "Campus"].includes(group))
    return [
      "I answered the specific question",
      "I gave an example or calculation",
      "I explained the result clearly",
    ];
  if (group === "Coding")
    return [
      "I wrote a complete solution",
      "I explained time and space costs",
      "I traced a normal and an edge case",
    ];
  return [
    "I clarified the assumptions",
    "I explained how it works",
    "I considered a failure case or trade-off",
  ];
}
async function savePractice(api, topic, checks, note) {
  const current = records;
  if (account) {
    current[topic] = (await api("practice", { topic, checks, note })).record;
    return current[topic];
  }
  const old = current[topic],
    now = Date.now();
  const stage =
    checks < 3
      ? 0
      : Math.min(4, (old?.stage ?? -1) + (!old || old.due <= now ? 1 : 0));
  const record = {
    attempts: (old?.attempts || 0) + 1,
    stage,
    checks,
    note,
    due: now + [1, 3, 7, 14, 30][stage] * 86400000,
  };
  localStorage.setItem(
    storageKey,
    JSON.stringify({ ...current, [topic]: record }),
  );
  current[topic] = record;
  return record;
}
export function interviewHub({ app, api, esc, courses, c, id }) {
  const r = rounds.find((x) => x.key === c);
  const old = records[c];
  if (!r) {
    const filters = ["All", ...groups, "Due", "Notes"];
    const selected = c === "filter" && filters.includes(id) ? id : "All";
    const list = rounds.filter(
      (x) =>
        selected === "All" ||
        x.group === selected ||
        (selected === "Due" && due(x)) ||
        (selected === "Notes" && attempted(x)),
    );
    app.innerHTML = `<div class="page-heading"><h1>Interview studio</h1><a class="text-link" href="#course/learning-how-to-learn-practical">How to learn ↗</a></div>
    ${["Due","Notes"].includes(selected)?`<div class="review-intro"><h2>${selected==="Due"?"Due for review":"Mistake notebook"}</h2><p>${selected==="Due"?"Try each question from memory before checking your notes.":"Your latest reflection for each topic. Open a card to try the next question."}</p></div>`:practiceHero(selected)}
    <nav class="prep-tabs" aria-label="Round type">${filters.map((f) => `<a href="#interviews/filter/${f}" ${f === selected ? 'aria-current="page"' : ""}>${f === "Notes" ? "Mistake notebook" : f}</a>`).join("")}</nav>
    <div class="prep-cards">${
      list
        .map((x) => {
          const rec = records[x.key],
            index = groups.indexOf(x.group);
          return `<a class="prep-card" href="${link(x)}"><div><span class="prep-symbol g${index}">${["&lt;/&gt;", "01", "◇", "✳", "∑", "◎"][index]}</span>${x.group}</div><h3>${x.title}</h3>
      <p>${selected === "Notes" ? esc(rec.note) : x.prompts[(rec?.attempts || 0) % 2]}</p>
      <footer>${rec ? (due(x) ? "Due now" : "Review " + date(rec.due)) + " · " + rec.checks + "/3 self-checks" : "10 min · New round"}<strong>→</strong></footer></a>`;
        })
        .join("") ||
      `<p>${selected === "Due" ? "No interview reviews due." : "Save a reflection after a mock round to see it here."} <a href="#interviews">Browse rounds</a></p>`
    }</div>`;
    return;
  }
  const course = courses.find((x) => x.id === r.course);
  const prompt = r.prompts[(old?.attempts || 0) % 2];
  app.innerHTML = `<div class="prep-session"><a class="back" href="#interviews">← All interviews</a>
    <div class="page-heading"><h1>${r.title}</h1><button id="timer">Start 10 min timer</button></div>
    <ol class="phase-strip" aria-label="Practice steps"><li aria-current="step">Recall</li><li>Compare</li><li>Reflect</li></ol>
    <section class="panel question-panel"><p class="prep-step">01 &nbsp; / &nbsp; Recall · ${r.group}</p>
    <h2>${prompt}</h2><p>${r.group==="Coding"?"Think aloud, then write your solution from memory. Code is not executed.":"Answer aloud first. Write the key points from memory before checking the example."}</p>
    <form id="attempt"><textarea aria-label="Your answer" rows="7" required maxlength="8000" placeholder="Assumptions, approach, solution, checks…"></textarea>
    <button>Compare my answer →</button></form></section>
    <div id="compare" hidden><div class="answer-pair"><section class="panel"><p class="prep-step">Your answer</p><pre id="response"></pre></section><section class="panel"><p class="prep-step">02 &nbsp; / &nbsp; Compare</p><h2>One way to approach it</h2><p>${r.guide}</p>
    ${old ? `<p><b>Last reflection</b> · ${esc(old.note)}</p>` : ""}
    ${course ? `<a class="text-link" target="_blank" rel="noopener" href="#course/${course.id}">Study ${esc(course.title)} ↗</a>` : ""}</section>
    </div><form id="reflect" class="panel"><p class="prep-step">03 &nbsp; / &nbsp; Reflect</p><h2>What did you cover unaided?</h2>
    ${checklist(r.group)
      .map((t) => `<label><input type="checkbox"> ${t}</label>`)
      .join("")}
    <label>What will you do differently next time?<textarea required rows="3" maxlength="550" placeholder="One mistake or improvement…"></textarea></label>
    <p>${account ? "Your latest reflection syncs to your account." : "Guest reflections stay on this device."} Your full answer is temporary.</p>
    <button>Save & schedule review</button><p role="alert"></p></form></div></div>`;
  const timer = app.querySelector("#timer"),
    attempt = app.querySelector("#attempt"),
    reflect = app.querySelector("#reflect");
  let interval;
  function stop() {
    clearInterval(interval);
    window.removeEventListener("hashchange", stop);
  }
  timer.onclick = () => {
    timer.disabled = true;
    const end = Date.now() + 600000;
    timer.textContent = "10:00";
    window.addEventListener("hashchange", stop, { once: true });
    interval = setInterval(() => {
      const left = Math.ceil((end - Date.now()) / 1000);
      if (left <= 0) {
        stop();
        timer.textContent = "Time’s up · Finish your thought";
        return;
      }
      timer.textContent =
        Math.floor(left / 60) + ":" + String(left % 60).padStart(2, "0");
    }, 500);
  };
  attempt.onsubmit = (e) => {
    e.preventDefault();
    const field = attempt.querySelector("textarea");
    if (!field.value.trim()) {
      field.value = "";
      field.reportValidity();
      return;
    }
    stop();
    timer.hidden = true;
    field.readOnly = true;
    attempt.querySelector("button").hidden = true;
    const compare = app.querySelector("#compare");
    app.querySelector("#response").textContent=field.value;
    attempt.hidden=true;
    app.querySelector(".question-panel > p:not(.prep-step)").hidden=true;
    const steps=app.querySelectorAll(".phase-strip li");
    steps[0].removeAttribute("aria-current");
    steps[1].setAttribute("aria-current","step");
    reflect.onfocusin=()=>{
      steps[1].removeAttribute("aria-current");
      steps[2].setAttribute("aria-current","step");
    };
    compare.hidden = false;
    app.querySelector(".phase-strip").scrollIntoView({ block: "start" });
  };
  reflect.onsubmit = async (e) => {
    e.preventDefault();
    const button = reflect.querySelector("button"),
      note = reflect.querySelector("textarea");
    if (!note.value.trim()) {
      note.value = "";
      note.reportValidity();
      return;
    }
    button.disabled = true;
    try {
      const rec = await savePractice(
        api,
        r.key,
        reflect.querySelectorAll(":checked").length,
        note.value.trim(),
      );
      if (!reflect.isConnected) return;
      const next =
        rounds.find((x) => due(x) && x !== r) ||
        rounds.find((x) => !attempted(x) && x.group !== r.group) ||
        rounds.find((x) => !attempted(x));
      app.querySelector(".phase-strip").classList.add("finished");
      reflect.classList.add("saved-round");
      reflect.innerHTML = `<h2>Review on ${date(rec.due)}</h2><p>${rec.checks}/3 self-checks · Next time you’ll try a different prompt from memory.</p><div class="row">${next ? `<a class="action" href="${link(next)}">Next · ${next.title} →</a>` : ""}<a href="#interviews/filter/Notes">View notebook</a></div>`;
      reflect.scrollIntoView();
    } catch (err) {
      button.disabled = false;
      reflect.querySelector("[role=alert]").textContent = err.message;
    }
  };
}
