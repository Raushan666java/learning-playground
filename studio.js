import { interviewHub, loadPractice, practicePlan } from "./interviews.js";
const app = document.querySelector("#app");
const esc = (value) =>
  String(value ?? "").replace(
    /[&<>"']/g,
    (char) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
        char
      ],
  );
const uid = (value) => encodeURIComponent(value);
const localKey = "journey.studio.guest.v1";
let progress = JSON.parse(localStorage.getItem(localKey) || "{}");
let instructor = false;
let user = null,
  courses = [],
  sequence = 0;
const entries = new Map();
const href = (course, lesson) =>
  "#read/" + uid(course.id) + "/" + uid(lesson.id);
let stopReading;
const readingKey = () => "journey.read." + (user?.id ?? user?.email ?? "guest");
const chapterPaths = new Map();
const pathKey = path => path.replace(/^\/+|\/+$/g, "").replace(/\.mdx?$/i, "").replace(/\/(index|README)$/i, "").toLowerCase();

// Chapter HTML comes from Markdown. Rebuild only reading elements and known attributes.
function readingContent(html, course, lesson) {
  const source = new DOMParser().parseFromString(html, "text/html");
  const allowed = new Set("p h1 h2 h3 h4 h5 h6 strong em i b u s del mark blockquote pre code kbd samp sub sup br hr ol ul li dl dt dd table thead tbody tfoot tr th td caption details summary a img figure figcaption span div".split(" "));
  const base = new URL(course.id + "/" + (lesson.path || ""), "https://library.invalid/");
  function copy(node) {
    if (node.nodeType === 3) return document.createTextNode(node.data);
    const tag = node.localName;
    if (!tag || /^(script|style|iframe|object|embed|template)$/.test(tag)) return "";
    const el = allowed.has(tag) ? document.createElement(tag) : document.createDocumentFragment();
    if (tag === "img") {
      const src = node.getAttribute("src") || "";
      el.alt = node.alt || "Lesson illustration";
      el.loading = "lazy";
      if (src.startsWith("/img/")) el.src = new URL("." + src, location.href).href;
      else if (/^https:\/\/(raw\.githubusercontent\.com|mangokite\.pages\.dev)\//i.test(src)) el.src = src;
      else return document.createTextNode(el.alt);
    }
    if (tag === "a") {
      const raw = node.getAttribute("href") || "";
      try {
        const url = new URL(raw, base);
        const path = decodeURIComponent(url.pathname);
        const target = chapterPaths.get(pathKey(path));
        if (url.origin === base.origin && target) {
          const route = href(target.course, target.lesson);
          el.href = route;
          if (target.lesson === lesson && url.hash) el.onclick = event => {
            event.preventDefault();
            document.getElementById("topic-" + decodeURIComponent(url.hash.slice(1)))?.scrollIntoView();
          };
        } else if (url.origin === base.origin && courses.some(c => c.id === pathKey(path))) {
          el.href = "#course/" + uid(pathKey(path));
        } else if (url.origin !== base.origin && /^https?:$/.test(url.protocol)) {
          el.href = url.href;
          el.target = "_blank";
          el.rel = "noopener noreferrer";
        } else if (url.origin === base.origin) {
          el.href = "#course/" + uid(course.id);
          el.title = "Find this topic in the course outline";
        }
      } catch { /* Keep the label for malformed links. */ }
    }
    if (tag === "ol" && node.hasAttribute("start")) el.start = node.start;
    if (tag === "td" || tag === "th") {
      el.colSpan = node.colSpan;
      el.rowSpan = node.rowSpan;
    }
    for (const child of node.childNodes) el.append(copy(child));
    return el;
  }
  const content = document.createDocumentFragment();
  for (const node of source.body.childNodes) content.append(copy(node));
  const first = content.firstElementChild;
  if (first?.localName === "h1" && first.textContent.trim() === lesson.title.trim()) first.remove();
  return content;
}


async function api(action, data) {
  if (action === "state") return {user:null};
  const paths = JSON.parse(localStorage.getItem("journey.local.paths") || "[]");
  const items = JSON.parse(localStorage.getItem("journey.local.work") || "[]");
  if (action === "paths") return {paths};
  if (action === "submissions") return {items};
  if (action === "createPath") {
    if (!data.title.trim() || !data.chapters.length) throw Error("Enter a title and add a chapter first.");
    paths.unshift({title:data.title.trim(), chapters:data.chapters});
    localStorage.setItem("journey.local.paths", JSON.stringify(paths));
    return;
  }
  if (action === "submit") {
    items.unshift({chapter:data.chapter, evidence:data.evidence, verdict:"Saved on this device"});
    localStorage.setItem("journey.local.work", JSON.stringify(items));
    return;
  }
  throw Error("This feature requires the connected edition.");
}
async function save(id, patch) {
  const current = progress[id] || {};
  if (user) progress[id] = (await api("save", { id, patch })).record;
  else {
    progress[id] = { ...current, ...patch, updated: Date.now() };
    localStorage.setItem(localKey, JSON.stringify(progress));
  }
}
const count = (c) => c.chapters.filter((l) => progress[l.id]?.done).length;
const due = () =>
  [...entries.values()].filter(
    ({ lesson }) =>
      progress[lesson.id]?.due && progress[lesson.id].due <= Date.now(),
  );
const learningTrack = new Set(["learning-how-to-learn-practical", "learning-how-to-learn", "learning-course", "ai-powered-learning"]);
const engineeringTrack = new Set(["ai-engineering-from-scratch", "ai-agent-engineer", "modern-ai-engineering", "ai-engineering-placement", "machine-learning", "loop-engineering", "applied-ai", "artificial-intelligence"]);
function track(course) {
  if (learningTrack.has(course.id)) return "learning";
  if (engineeringTrack.has(course.id)) return "engineering";
  return "all";
}
function courseArt(course) {
  const designs = [
    '<path d="M20 85 56 24 90 85Z" fill="#ffbb73"/><circle cx="78" cy="37" r="19" fill="#ff7757"/><path d="m38 83 17-26 17 26" fill="#fff5d7"/>',
    '<g transform="rotate(-12 56 54)"><rect x="23" y="25" width="60" height="66" rx="8" fill="#6551d5"/><rect x="33" y="17" width="60" height="66" rx="8" fill="#afa0ff"/><path d="M45 36h35M45 46h25M45 56h30" stroke="white" stroke-width="5"/></g>',
    '<g fill="none" stroke="#5148b4" stroke-width="3"><ellipse cx="56" cy="54" rx="47" ry="17" transform="rotate(-40 56 54)"/><ellipse cx="56" cy="54" rx="47" ry="17" transform="rotate(40 56 54)"/></g><circle cx="56" cy="54" r="13" fill="#8466eb"/><circle cx="90" cy="29" r="7" fill="#fc9268"/>',
    '<path d="m12 66 44-23 44 23-44 24Z" fill="#167b78"/><path d="m12 51 44-23 44 23-44 24Z" fill="#36b5a0"/><path d="m12 36 44-23 44 23-44 24Z" fill="#87e4c2"/><circle cx="56" cy="36" r="9" fill="white"/>',
    '<path d="M26 26 84 48 31 83 26 26M84 48 77 83" stroke="#923961" stroke-width="4" fill="none"/><g fill="#ef7ea7"><circle cx="26" cy="26" r="14"/><circle cx="31" cy="83" r="12"/><circle cx="77" cy="83" r="9"/></g><circle cx="84" cy="48" r="16" fill="#b43d70"/>',
    '<g transform="rotate(10 55 55)"><rect x="16" y="24" width="80" height="62" rx="12" fill="#374475"/><path d="m42 44-12 11 12 11m26-22 12 11-12 11M60 38 50 72" fill="none" stroke="#d6fc8f" stroke-width="5"/></g>',
  ];
  const featured=["learning-how-to-learn-practical","learning-how-to-learn","ai-engineering-from-scratch","ai-agent-engineer","modern-ai-engineering","ai-engineering-placement"];
  const index=featured.includes(course.id)?featured.indexOf(course.id):Array.from(course.id).reduce((sum,ch)=>sum+ch.charCodeAt(0),0)%designs.length;
  return `<svg viewBox="0 0 112 108" aria-hidden="true">${designs[index]}</svg>`;
}

function card(course) {
  const done = count(course);
  const category = track(course);
  const label = category === "learning" ? "Learning skills" : category === "engineering" ? "AI engineering" : "Course";
  return `<a class="card course-card" href="#course/${uid(course.id)}" data-track="${category}">
    <div class="course-cover"><span>${label}</span>${courseArt(course)}</div>
    <div class="course-card-body"><strong>${esc(course.title)}</strong>
    <small>${done ? done + " of " : ""}${course.chapters.length} chapters${done ? " completed" : ""}</small>
    ${done ? `<progress aria-label="Course progress" max="${course.chapters.length}" value="${done}"></progress>` : ""}</div></a>`;
}

function outline(course) {
  const opened = entries.get(localStorage.getItem(readingKey()));
  const resume = opened?.course === course && !progress[opened.lesson.id]?.done;
  const next = resume ? opened.lesson : course.chapters.find(item => !progress[item.id]?.done);
  const modules = [];
  for (const [index, chapter] of course.chapters.entries()) {
    const label = chapter.section || "Course content";
    if (modules.at(-1)?.label !== label) modules.push({ label, chapters: [] });
    modules.at(-1).chapters.push({ chapter, index });
  }
  const outline = modules.map(({ label, chapters }) => {
    const open = modules.length === 1 || chapters.some(({ chapter }) => chapter === next);
    const completed = chapters.filter(({ chapter }) => progress[chapter.id]?.done).length;
    return `<details class="module" ${open ? "open" : ""}><summary><strong>${esc(label)}</strong><small>${completed} / ${chapters.length} complete</small></summary>
      ${chapters.map(({ chapter, index }) => `<a class="lesson" href="${href(course, chapter)}"><strong>
      ${progress[chapter.id]?.done ? '<span class="done-marker" aria-label="Completed">✓</span>' : ""}${index + 1}. ${esc(chapter.title)}</strong>
      <small>${chapter.minutes} min${chapter.questions ? " · Quiz" : ""}</small></a>`).join("")}</details>`;
  }).join("");
  app.innerHTML = `<a class="back" href="#catalog">← Course library</a>
    <section class="course-heading panel"><h1>${esc(course.title)}</h1><p>${count(course)} of ${course.chapters.length} chapters completed</p>
    <progress aria-label="Course progress" max="${course.chapters.length}" value="${count(course)}"></progress>
    ${next ? `<a class="action" href="${href(course, next)}">${resume || count(course) ? "Continue course" : "Start course"} →</a>` : '<a class="action" href="#reviews">Practise with spaced reviews →</a>'}
    </section><div class="section-heading"><h2>Course outline</h2><span class="muted">${modules.length} ${modules.length === 1 ? "module" : "modules"}</span></div><div class="module-list">${outline}</div>`;
}

function catalog(query = '') {
  app.innerHTML = `<div class="page-heading"><h1>Course library</h1></div>
    <div class="library-toolbar"><label for="search">Search courses and chapters</label>
    <input id="search" type="search" placeholder="Try Python, active recall, or agent engineering">
    <div id="filters" class="filter-row" role="group" aria-label="Filter courses">
    <button type="button" data-filter="all" aria-pressed="true">All courses</button>
    <button type="button" data-filter="learning" aria-pressed="false">Learning skills</button>
    <button type="button" data-filter="engineering" aria-pressed="false">AI engineering</button>
    <button type="button" data-filter="started" aria-pressed="false">In progress</button></div></div>
    <p id="matches" class="muted" role="status"></p><section class="grid" id="results"></section>
    <section id="chapter-results" aria-label="Matching chapters"></section>`;
  let filter = "all";
  const search = document.querySelector("#search");
  search.value = query;
  const filters = document.querySelector("#filters");
  const show = () => {
    const term = search.value.trim().toLowerCase();
    const available = courses.filter((course) => filter === "all" ||
      (filter === "started" ? course.chapters.some((item) => progress[item.id]) : track(course) === filter));
    const list = available.filter((course) => course.title.toLowerCase().includes(term) ||
      course.chapters.some((item) => item.title.toLowerCase().includes(term)));
    const chapters = term ? list.flatMap((course) => course.chapters
      .filter((item) => item.title.toLowerCase().includes(term)).map((lesson) => ({ course, lesson }))) : [];
    document.querySelector("#matches").textContent = list.length + (list.length === 1 ? " course" : " courses");
    document.querySelector("#results").innerHTML = list.length ? list.map(card).join("") :
      '<div class="panel">No courses match. Try another search or filter.</div>';
    document.querySelector("#chapter-results").innerHTML = chapters.length ? `<h2>Matching chapters</h2>
      <ul class="chapter-list">${chapters.slice(0, 40).map(({ course, lesson }) =>
        `<li><a class="lesson" href="${href(course, lesson)}"><strong>${esc(lesson.title)}</strong><small>${esc(course.title)}</small></a></li>`).join("")}</ul>
      ${chapters.length > 40 ? '<p class="muted">Showing the first 40 chapters. Refine your search to narrow the results.</p>' : ""}` : "";
  };
  search.addEventListener("input", show);
  filters.addEventListener("click", (event) => {
    const button = event.target.closest("[data-filter]");
    if (!button) return;
    filter = button.dataset.filter;
    for (const option of filters.querySelectorAll("button")) option.setAttribute("aria-pressed", String(option === button));
    show();
  });
  show();
}

const iconPaths = {
  home:"M3 10 12 3 21 10V21H15V14H9V21H3Z",
  interviews:"M7 7 2 12 7 17M17 7 22 12 17 17M14 4 10 20",
  catalog:"M3 4H9L12 6 15 4H21V19H15L12 21 9 19H3ZM12 6V21",
  reviews:"M4 10A8 8 0 1 1 5 17M4 4V10H10M12 8V13L16 15",
  report:"M4 20V13M12 20V4M20 20V9",
  paths:"M4 21V4H20L16 9 20 14H4",
  work:"M3 7H21V20H3ZM9 7V4H15V7M3 12Q12 16 21 12M12 13V15",
  notes:"M5 3H19V21H5ZM3 8H7M3 15H7M10 8H15M10 12H14",
  search:"M17 17 22 22M18 10A8 8 0 1 1 2 10 8 8 0 1 1 18 10",
  account:"M16 8A4 4 0 1 1 8 8 4 4 0 1 1 16 8M4 21V19Q4 15 12 15T20 19V21",
  arrow:"M5 12H19M13 6 19 12 13 18",
};
function icon(name) {
  return `<svg width="21" height="21" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="${iconPaths[name]}"/></svg>`;
}
function navigation(page) {
  const navItem = (key,label,route=key) => `<a href="#${route}" ${page===key?'aria-current="page"':""}>${icon(key)}${label}</a>`;
  const header=document.querySelector(".site-header");
  header.classList.add("rail");
  header.innerHTML=`
    <a class="brand" href="#home"><svg width="37" height="37" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="12" fill="#5946cd"/><path d="M6 28L16 10 26 28Z" fill="#daff9f"/><circle cx="28" cy="14" r="5" fill="white"/></svg>Journey <b>Studio</b></a>
    <nav aria-label="Main navigation">
      ${navItem("home","Today")}${navItem("interviews","Interviews")}${navItem("catalog","Library")}${navItem("reviews","Reviews")}${navItem("report","Progress")}
    </nav>
    <nav class="workspace" aria-label="Workspace">
      <span>Workspace</span>${navItem("paths","Learning paths")}${navItem("notes","Mistake notebook","interviews/filter/Notes")}${navItem("work","Practical work")}
    </nav>
    <a class="profile" href="#account">${icon("account")} ${"On this device"}</a>`;
}

function dashboard() {
  const history = Object.entries(progress)
    .filter(([id]) => entries.has(id))
    .sort((a, b) => b[1].updated - a[1].updated);
  const lessonFor = course => course?.chapters.find(l => !progress[l.id]?.done && !/certificate/i.test(l.title));
  const opened = entries.get(localStorage.getItem(readingKey()));
  const latest = opened && !progress[opened.lesson.id]?.done ? opened : history.map(([id])=>entries.get(id)).find(({course,lesson})=>!progress[lesson.id]?.done || lessonFor(course));
  const taskCourse=latest?.course || courses.find(c=>c.id==="learning-how-to-learn-practical");
  const task=latest && !progress[latest.lesson.id]?.done ? latest.lesson : lessonFor(taskCourse);
  const reviews = due().sort((a,b)=>progress[a.lesson.id].due-progress[b.lesson.id].due);
  const activeCourses = courses.filter(course=>course.chapters.some(item=>progress[item.id]));
  const recommended = courses.filter(course=>track(course)!=="all").slice(0,6);
  const focus = localStorage.getItem("journey.focus") || "All tracks";
  const practice = practicePlan(focus);
  const today = new Date();
  const hour = today.getHours();
  const greeting=hour<12?"Good morning":hour<17?"Good afternoon":"Good evening";
  const step=(type,route,label,detail,action)=>`<a class="day-step" href="${route}">
    <span class="tile-icon">${icon(type)}</span><span><strong>${esc(label)}</strong><small>${esc(detail)}</small></span>
    <span class="step-action"><span>${action}</span>${icon("arrow")}</span></a>`;
  app.innerHTML=`
    <div class="day-top"><div><small>${today.toLocaleDateString(undefined,{weekday:"long",month:"long",day:"numeric"})}</small><h1>${greeting}</h1></div>
      <form id="quick-search" role="search"><button aria-label="Search library">${icon("search")}</button><input type="search" placeholder="Search courses and chapters" aria-label="Search courses and chapters" autocomplete="off"><div id="suggestions" hidden></div></form>
    </div>
    
    <aside class="apk-card" aria-label="Android download">
      <div><strong>Study offline on Android</strong>
        <small>Preview build &middot; Android 7+ &middot; ARM64 &middot; 66.7 MB</small>
      </div>
      <a href="https://github.com/Raushan666java/learning-playground/releases/download/android-v1.1.0-offline-preview/Journey-Studio-ARM64.apk">
        <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5"/></svg>
        Download APK
      </a>
    </aside>
    <div class="day-grid">
      <section class="prep-banner day-focus">${practice.art}<div>
        <select aria-label="Choose interview focus" id="focus-track">
          ${["All tracks",...practice.groups.map(g=>g.name)].map(name=>`<option ${name===focus?"selected":""}>${name}</option>`).join("")}
        </select>
        <h2>${practice.title}</h2>
        <p>${practice.group} &nbsp; · &nbsp; 10 min &nbsp; · &nbsp; Mock interview</p>
        <a class="action" href="${practice.href}">${practice.review?"Review now":"Start round"} ${icon("arrow")}</a>
        <a class="prep-secondary" href="#interviews">All rounds</a>
      </div></section>
      <section class="day-panel progress-panel"><div class="panel-heading"><h2>Interview progress</h2>${icon("report")}</div>
        <div class="mini-chart">
          <div class="ring" style="--fill:${practice.total?360*practice.tried/practice.total:0}deg"><div><strong>${practice.tried}</strong>of ${practice.total}</div></div>
          <div><b>Topics tried</b><small>${practice.total-practice.tried} remaining</small></div>
        </div>
        <a href="#interviews/filter/Due"><span>Reviews due</span><b>${practice.due}</b></a>
        <a href="#interviews/filter/Notes"><span>Mistake notebook</span>${icon("arrow")}</a>
      </section>
      <section class="day-panel plan"><div class="panel-heading"><h2>Today’s study plan</h2><a href="#paths">My paths</a></div>
        ${step("catalog",task?href(taskCourse,task):"#catalog",task?.title||"Choose your next course",task?taskCourse.title+" · "+task.minutes+" min":"Explore the library",latest?"Resume":"Learn")}
        ${step("reviews","#reviews",reviews.length?reviews[0].lesson.title:"Spaced recall",reviews.length?reviews.length+" chapter reviews due":"No chapters due today","Review")}
        ${step("work","#work","Practical work","Practice notes saved in this browser","Open")}
      </section>
      <section class="day-panel browse"><div class="panel-heading"><h2>Interview tracks</h2><a href="#interviews">View all</a></div>
      ${practice.groups.map(({name,total,tried},i)=>`<a href="#interviews/filter/${uid(name)}"><span class="track-dot g${i}"></span>${name}<span class="track-line g${i}"><i style="width:${100*tried/total}%"></i></span><small>${tried} / ${total}</small></a>`).join("")}
      </section>
    </div>
    <div class="section-heading"><h2>${activeCourses.length?"Your courses":"Recommended courses"}</h2><a class="text-link" href="#catalog">Browse library →</a></div>
    <section class="grid">${(activeCourses.length?activeCourses:recommended).map(card).join("")}</section>`;
  app.querySelector("#focus-track").onchange=e=>{
    localStorage.setItem("journey.focus",e.target.value);
    dashboard();
    app.querySelector("#focus-track").focus({preventScroll:true});
  };
  const searchForm=app.querySelector("#quick-search");
  const input=searchForm.querySelector("input");
  const results=searchForm.querySelector("#suggestions");
  function suggest(){
    const term=input.value.trim().toLowerCase();
    if(!term){results.hidden=true;return}
    const matches=courses.filter(c=>c.title.toLowerCase().includes(term)).slice(0,3)
      .map(c=>[c.title,"#course/"+uid(c.id),"Course"]);
    for(const {course,lesson} of entries.values()){
      if(matches.length>=5)break;
      if(lesson.title.toLowerCase().includes(term))matches.push([lesson.title,href(course,lesson),course.title]);
    }
    results.innerHTML=matches.map(([name,url,label])=>`<a href="${url}"><strong>${esc(name)}</strong><small>${esc(label)}</small></a>`).join("")+
      (matches.length?`<a href="#catalog/${uid(term)}">See all results →</a>`:'<p>No matches. Try another topic.</p>');
    results.hidden=false;
  }
  input.oninput=suggest;
  input.onfocus=suggest;
  searchForm.onfocusout=e=>{
    if(!searchForm.contains(e.relatedTarget))results.hidden=true;
  };
  searchForm.onkeydown=e=>{
    if(e.key==="Escape"){input.focus();results.hidden=true;return}
    if(results.hidden||!["ArrowDown","ArrowUp"].includes(e.key))return;
    const items=[input,...results.querySelectorAll("a")];
    e.preventDefault();
    items[(items.indexOf(e.target)+(e.key==="ArrowDown"?1:-1)+items.length)%items.length].focus();
  };
  searchForm.onsubmit=e=>{
    e.preventDefault();
    location.hash="catalog/"+uid(e.currentTarget.querySelector("input").value.trim());
  };
}
function report() {
  const records = [...entries.values()].filter(
    ({ lesson }) => progress[lesson.id],
  );
  const passed = records.filter(
    ({ lesson }) => progress[lesson.id].score != null,
  );
  const average = passed.length
    ? Math.round(
        passed.reduce((n, { lesson }) => n + progress[lesson.id].score, 0) /
          passed.length,
      ) + "%"
    : "No quizzes taken";
  app.innerHTML =
    '<a class="back" href="#home">← Dashboard</a><h1>Progress report</h1><div class="grid"><div class="card"><strong>' +
    records.filter(({ lesson }) => progress[lesson.id].done).length +
    '</strong>Completed chapters</div><div class="card"><strong>' +
    average +
    '</strong>Average best quiz score</div><a class="card" href="#reviews"><strong>' +
    due().length +
    '</strong>Due for review</a></div><h2>Course progress</h2><section class="grid">' +
    courses
      .filter((c) => c.chapters.some((l) => progress[l.id]))
      .map(card)
      .join("") +
    "</section>";
  if (records.length)
    app.insertAdjacentHTML(
      "beforeend",
      '<p><a href="#work">' +
        (instructor ? "Instructor review queue" : "My saved work") +
        "</a></p>",
    );
  if (!records.length) {
    app.insertAdjacentHTML(
      "beforeend",
      "<p>Your report starts when you save notes, complete a chapter, or submit a quiz.</p>",
    );
    return;
  }
  const button = document.createElement("button");
  button.textContent = "Download progress report";
  button.onclick = () => {
    const data = records.map(({ course, lesson }) => ({
      course: course.title,
      chapter: lesson.title,
      ...progress[lesson.id],
    }));
    const link = document.createElement("a");
    link.href = URL.createObjectURL(
      new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }),
    );
    link.download = "journey-progress.json";
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  };
  app.append(button);
}
async function paths(token) {

  const { paths: saved } = await api("paths", {});
  if (token !== sequence) return;
  app.innerHTML =
    '<a class="back" href="#home">← Dashboard</a><h1>Learning paths</h1><div id="saved-paths"></div><h2>Create a learning path</h2><form id="path-form"><fieldset><label>Path name <input required maxlength="120" name="title"></label><label>Course <select id="path-course"></select></label><label>Chapter <select id="path-chapter"></select></label><div class="row"><button type="button" id="add-one">Add chapter</button><button type="button" id="add-course">Add whole course</button></div><ol id="chosen"></ol>' +
    (instructor
      ? '<label><input name="publish" type="checkbox"> Publish to all learners</label>'
      : "") +
    '<button>Save path</button><p role="status"></p></fieldset></form>';
  const list = document.querySelector("#saved-paths");
  for (const path of saved) {
    const items = path.chapters.map((id) => entries.get(id)).filter(Boolean);
    list.insertAdjacentHTML(
      "beforeend",
      '<details class="card"><summary>' +
        esc(path.title) +
        " · " +
        items.filter((x) => progress[x.lesson.id]?.done).length +
        "/" +
        items.length +
        " completed</summary>" +
        items
          .map(
            ({ course, lesson }) =>
              '<a class="lesson" href="' +
              href(course, lesson) +
              '">' +
              esc(lesson.title) +
              "</a>",
          )
          .join("") +
        "</details>",
    );
  }
  if (!saved.length)
    list.textContent = "Choose chapters in the order you want to study them.";
  const form = document.querySelector("#path-form"),
    selector = document.querySelector("#path-course"),
    chapters = document.querySelector("#path-chapter");
  selector.innerHTML = courses
    .map(
      (c) => '<option value="' + esc(c.id) + '">' + esc(c.title) + "</option>",
    )
    .join("");
  const course = () => courses.find((c) => c.id === selector.value);
  const refresh = () => {
    chapters.innerHTML = course()
      .chapters.map(
        (l) => '<option value="' + l.id + '">' + esc(l.title) + "</option>",
      )
      .join("");
  };
  selector.onchange = refresh;
  refresh();
  const selected = new Set();
  const redraw = () => {
    document.querySelector("#chosen").innerHTML = [...selected]
      .map(
        (id) =>
          "<li>" +
          esc(entries.get(id).lesson.title) +
          ' <button type="button" aria-label="Remove ' +
          esc(entries.get(id).lesson.title) +
          '" data-remove="' +
          id +
          '">Remove</button></li>',
      )
      .join("");
  };
  document.querySelector("#chosen").onclick = (e) => {
    const button = e.target.closest("button");
    if (button) {
      selected.delete(button.dataset.remove);
      redraw();
    }
  };
  document.querySelector("#add-one").onclick = () => {
    selected.add(chapters.value);
    redraw();
  };
  document.querySelector("#add-course").onclick = () => {
    for (const l of course().chapters) selected.add(l.id);
    redraw();
  };
  form.onsubmit = async (e) => {
    e.preventDefault();
    const data = new FormData(form),
      button = e.submitter;
    button.disabled = true;
    try {
      await api("createPath", {
        title: data.get("title"),
        chapters: [...selected],
        published: data.has("publish"),
      });
      await render();
    } catch (error) {
      form.querySelector("[role=status]").textContent = error.message;
      button.disabled = false;
    }
  };
}
async function submissions(token) {

  const { items } = await api("submissions", {});
  if (token !== sequence) return;
  app.innerHTML =
    '<a class="back" href="#report">← Progress report</a><h1>' +
    (instructor ? "Instructor review queue" : "My saved work") +
    "</h1>";
  if (!items.length)
    app.insertAdjacentHTML("beforeend", "<p>Save practical work from a lesson to see it here.</p>");
  for (const item of items) {
    const section = document.createElement("section");
    section.className = "card";
    section.innerHTML =
      "<h2>" +
      esc(entries.get(item.chapter)?.lesson.title || "Chapter") +
      "</h2><p>" +
      esc(item.evidence) +
      "</p><p>" +
      esc(item.verdict || "Awaiting review") +
      "</p>" +
      (item.feedback ? "<p>" + esc(item.feedback) + "</p>" : "");
    if (instructor) {
      const form = document.createElement("form");
      form.innerHTML =
        '<label>Feedback<textarea required name="feedback" maxlength="3000"></textarea></label><div class="row"><button value="passed">Pass</button><button value="revise">Request revision</button></div><p role="status"></p>';
      form.onsubmit = async (event) => {
        event.preventDefault();
        try {
          await api("review", {
            id: item.id,
            feedback: new FormData(form).get("feedback"),
            verdict: event.submitter.value,
          });
          await render();
        } catch (error) {
          form.querySelector("[role=status]").textContent = error.message;
        }
      };
      section.append(form);
    }
    app.append(section);
  }
}

function account() {
  app.innerHTML = '<h1>Study on this device</h1><section class="panel"><h2>No sign-in needed</h2><p>This free study edition saves progress, notes, paths and interview reflections in this browser. Clearing site data removes them. Use the same browser to continue.</p><p>Account sync and instructor review are unavailable here. Avoid entering sensitive information on a shared device.</p><div class="row"><a class="action" href="#report">Progress report</a><a href="#paths">My paths</a><a href="#work">My work</a></div></section>';
}
async function reader(course, lesson, token) {
  const response = await fetch("data/chapters/" + lesson.id + ".json");
  if (!response.ok) throw Error("Chapter failed to load.");
  const data = await response.json();
  if (token !== sequence) return;
  const index = course.chapters.indexOf(lesson),
    previous = course.chapters[index - 1],
    next = course.chapters[index + 1],
    p = progress[lesson.id] || {};
  app.innerHTML =
    '<a class="back" href="#course/' +
    uid(course.id) +
    '">← ' +
    esc(course.title) +
    "</a><h1>" +
    esc(lesson.title) +
    "</h1><p>Chapter " +
    (index + 1) +
    " of " +
    course.chapters.length +
    " · " +
    lesson.minutes +
    ' min</p><div class="reader-toolbar"><button id="recall-toggle" type="button" aria-controls="chapter-material" aria-pressed="false">Recall without notes</button><a class="text-link" href="#quiz" id="quiz-jump" hidden>Go to quiz</a></div><article class="reader" id="chapter-material"></article><p><a rel="noreferrer" target="_blank" href="' +
    esc(data.url) +
    '">Open source chapter</a></p><section class="recall-workspace"><h2>Recall notes</h2><label>What can you explain from memory?<textarea id="notes" rows="4" maxlength="8000">' +
    esc(p.note || "") +
    '</textarea></label><div class="row"><button id="save">Save notes</button><button id="done">' +
    (p.done ? "Undo completion" : "Mark complete") +
    "</button>" +
    (next
      ? '<a href="' + href(course, next) + '">Next chapter →</a>'
      : '<a href="#course/' + uid(course.id) + '">Course overview</a>') +
    '</div></section><div id="quiz"></div><p id="notice" role="status"></p>';
  const toolbar = document.querySelector(".reader-toolbar");
  toolbar.insertAdjacentHTML("afterbegin", '<select aria-label="Jump to section"><option value="">In this chapter</option></select>');
  toolbar.insertAdjacentHTML("beforeend", '<button type="button" id="type-size" aria-pressed="false">Larger text</button>');
  const row = document.querySelector(".recall-workspace .row");
  if (previous) row.insertAdjacentHTML("afterbegin", '<a href="' + href(course, previous) + '">← Previous chapter</a>');
  const recall = document.querySelector("#recall-toggle");
  const material = document.querySelector("#chapter-material");
  const quizJump = document.querySelector("#quiz-jump");
  quizJump.hidden = !data.quiz.length;
  quizJump.addEventListener("click", (event) => {
    event.preventDefault();
    document.querySelector("#quiz").scrollIntoView({ block: "start" });
  });
  recall.addEventListener("click", () => {
    const hidden = recall.getAttribute("aria-pressed") !== "true";
    recall.setAttribute("aria-pressed", String(hidden));
    material.hidden = hidden;
    recall.textContent = hidden ? "Show chapter material" : "Recall without notes";
    if (hidden) document.querySelector("#notes").focus();
  });
  material.append(readingContent(data.html, course, lesson));
  const headings = [...material.querySelectorAll("h1,h2,h3")];
  const jump = toolbar.querySelector("select");
  const ids = new Set();
  for (const [i, heading] of headings.entries()) {
    const slug = heading.textContent.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s+/g, "-");
    heading.id = "topic-" + slug + (ids.has(slug) ? "-" + i : "");
    ids.add(slug);
    jump.add(new Option(heading.textContent, String(i)));
  }
  jump.hidden = !headings.length;
  jump.onchange = () => {
    if (jump.value === "") return;
    if (material.hidden) recall.click();
    headings[Number(jump.value)].scrollIntoView();
    jump.value = "";
  };
  const size = toolbar.querySelector("#type-size");
  function setSize(large) {
    material.classList.toggle("large", large);
    size.setAttribute("aria-pressed", String(large));
    size.textContent = large ? "Standard text" : "Larger text";
  }
  setSize(localStorage.getItem("journey.large") === "yes");
  size.onclick = () => {
    setSize(!material.classList.contains("large"));
    localStorage.setItem("journey.large", material.classList.contains("large") ? "yes" : "no");
  };
  const key = readingKey();
  const position = key + "." + lesson.id;
  const saved = Number(localStorage.getItem(position));
  localStorage.setItem(key, lesson.id);
  if (saved > 0 && headings[saved - 1]) {
    const resume = document.createElement("button");
    resume.textContent = "Resume section";
    resume.title = headings[saved - 1].textContent;
    resume.onclick = () => {
      if (material.hidden) recall.click();
      headings[saved - 1].scrollIntoView();
    };
    toolbar.prepend(resume);
  }
  const meter = document.createElement("progress");
  meter.className = "reading-meter";
  meter.setAttribute("aria-label", "Chapter reading progress");
  meter.max = 1;
  material.before(meter);
  let pending = 0;
  let last = saved;
  function measure() {
    pending = 0;
    if (material.hidden || !material.isConnected) return;
    const rect = material.getBoundingClientRect();
    meter.value = Math.max(0, Math.min(1, (innerHeight - rect.top) / rect.height));
    const current = headings.reduce((n,h,i) => h.getClientRects().length && h.getBoundingClientRect().top <= 165 ? i+1 : n, 0);
    if (current && current !== last) {
      last = current;
      localStorage.setItem(position, String(current));
    }
  }
  const schedule = () => { if (!pending) pending = requestAnimationFrame(measure); };
  window.addEventListener("scroll", schedule, {passive:true});
  window.addEventListener("resize", schedule);
  schedule();
  stopReading = () => {
    window.removeEventListener("scroll", schedule);
    window.removeEventListener("resize", schedule);
    cancelAnimationFrame(pending);
  };
  const notice = document.querySelector("#notice");
  document.querySelector(".recall-workspace").append(notice);
  async function persist(patch, msg) {
    try {
      await save(lesson.id, patch);
      notice.textContent = msg;
      return true;
    } catch (e) {
      notice.textContent = e.message;
      return false;
    }
  }
  document.querySelector("#save").onclick = () =>
    persist({ note: document.querySelector("#notes").value }, "Notes saved.");
  document.querySelector("#done").onclick = async (e) => {
    const b = e.currentTarget;
    b.disabled = true;
    const done = !progress[lesson.id]?.done;
    if (
      await persist(
        { done, due: done ? Date.now() + 86400000 : 0, stage: 0 },
        "Progress saved.",
      )
    )
      b.textContent = done ? "Undo completion" : "Mark complete";
    b.disabled = false;
  };
  {
    const evidence = document.createElement("form");
    evidence.innerHTML =
      '<h2>My practical work</h2><label>Describe your result or include a project link<textarea name="evidence" required minlength="10" maxlength="3000" rows="3"></textarea></label><div class="row"><button>Save on this device</button><a href="#work">View my work</a></div>';
    evidence.onsubmit = async (event) => {
      event.preventDefault();
      const button = evidence.querySelector("button");
      button.disabled = true;
      try {
        await api("submit", {
          chapter: lesson.id,
          evidence: new FormData(evidence).get("evidence"),
        });
        evidence.reset();
        notice.textContent = "Work saved in this browser.";
      } catch (error) {
        notice.textContent = error.message;
      } finally {
        button.disabled = false;
      }
    };
    document.querySelector("#quiz").after(evidence);
  }
  if (data.practice?.length) {
    const practice = document.createElement("section");
    practice.innerHTML =
      "<h2>Practice questions</h2>" +
      data.practice
        .map(
          (q) =>
            "<details><summary>" +
            esc(q.prompt) +
            "</summary><ul>" +
            q.choices.map((choice) => "<li>" + esc(choice) + "</li>").join("") +
            "</ul></details>",
        )
        .join("");
    document.querySelector("#quiz").before(practice);
  }
  if (data.quiz.length) {
    document.querySelector("#quiz").innerHTML =
      "<h2>Chapter quiz</h2><form>" +
      data.quiz
        .map(
          (q, i) =>
            "<fieldset><legend>" +
            esc(q.prompt) +
            "</legend>" +
            q.choices
              .map(
                (v, k) =>
                  '<label><input type="radio" required name="q' +
                  i +
                  '" value="' +
                  k +
                  '"> ' +
                  esc(v) +
                  "</label>",
              )
              .join("") +
            "</fieldset>",
        )
        .join("") +
      '<button>Check answers</button></form><p id="score">' +
      (p.score != null ? "Best score: " + p.score + "%" : "") +
      "</p>";
    document.querySelector("#quiz form").onsubmit = async (e) => {
      e.preventDefault();
      const values = new FormData(e.target);
      const correct = data.quiz.filter(
        (q, i) => Number(values.get("q" + i)) === q.answer,
      ).length;
      const score = Math.round((correct * 100) / data.quiz.length);
      try {
        if (user) {
          const answers = data.quiz.map((_, i) => Number(values.get("q" + i)));
          progress[lesson.id] = (
            await api("quiz", { id: lesson.id, answers })
          ).record;
        } else
          await save(lesson.id, {
            score: Math.max(progress[lesson.id]?.score || 0, score),
          });
        document.querySelector("#score").textContent =
          correct +
          " / " +
          data.quiz.length +
          " correct. Best " +
          progress[lesson.id].score +
          "%";
        data.quiz.forEach((question, i) => {
          const field =
            e.target?.querySelectorAll?.("fieldset")?.[i] ||
            document.querySelectorAll("#quiz fieldset")[i];
          if (!field) return;
          let feedback = field.querySelector(".feedback");
          if (!feedback) {
            feedback = document.createElement("p");
            feedback.className = "feedback";
            field.append(feedback);
          }
          feedback.textContent =
            Number(values.get("q" + i)) === question.answer
              ? "Correct."
              : "Review this answer: " + question.choices[question.answer];
        });
        notice.textContent = "Quiz saved.";
      } catch (err) {
        notice.textContent = err.message;
      }
    };
  }
  try {
    await save(lesson.id, { visited: true });
  } catch {
    notice.textContent =
      "Reading is available. Progress sync is temporarily unavailable.";
  }
}
function reviews() {
  const queue = due();
  app.innerHTML =
    "<h1>Spaced reviews</h1>" +
    (queue.length
      ? ""
      : "<p>No reviews due. Completed chapters return for recall practice the next day.</p>") +
    queue
      .map(
        ({ lesson, course }) =>
          '<section class="card"><a href="' +
          href(course, lesson) +
          '">' +
          esc(lesson.title) +
          "</a><p>" +
          esc(
            progress[lesson.id].note ||
              "Explain the chapter from memory, then check your answer.",
          ) +
          '</p><div class="row"><button data-id="' +
          lesson.id +
          '" data-pass="1">Recalled</button><button data-id="' +
          lesson.id +
          '" data-pass="0">Practice again</button></div></section>',
      )
      .join("");
  app.onclick = async (e) => {
    const b = e.target.closest("button[data-id]");
    if (!b) return;
    b.disabled = true;
    try {
      const id = b.dataset.id,
        stage =
          b.dataset.pass === "1"
            ? Math.min((progress[id].stage || 0) + 1, 4)
            : 0;
      await save(id, {
        stage,
        due: Date.now() + [1, 3, 7, 14, 30][stage] * 86400000,
      });
      reviews();
    } catch (err) {
      b.disabled = false;
      alert(err.message);
    }
  };
}
async function render() {
  stopReading?.();
  stopReading = null;
  const token = ++sequence;
  app.onclick = null;
  const [page, c, id] = location.hash
    .slice(1)
    .split("/")
    .map(decodeURIComponent);
  try {
    const active = ["course", "read"].includes(page) ? "catalog" : page || "home";
    navigation(page==="interviews" && id==="Notes"?"notes":active);
    const course = courses.find((x) => x.id === c);
    if (page === "interviews") interviewHub({app, api, esc, courses, c, id});
    else if (page === "catalog") catalog(c);
    else if (page === "paths") await paths(token);
    else if (page === "work") await submissions(token);
    else if (page === "report") report();
    else if (page === "account") account();
    else if (page === "reviews") reviews();
    else if (page === "course" && course) outline(course);
    else if (page === "read" && course && entries.get(id)?.course === course)
      await reader(course, entries.get(id).lesson, token);
    else dashboard();
    window.scrollTo(0, 0);
  } catch (e) {
    app.textContent = e.message;
  }
}
try {
  const res = await fetch("data/catalog.json");
  courses = await res.json();
  for (const course of courses)
    for (const lesson of course.chapters)
      {
        entries.set(lesson.id, { course, lesson });
        if (lesson.path) chapterPaths.set(pathKey(course.id + "/" + lesson.path), {course, lesson});
      }
  try {
    const state = await api("state");
    user = state.user;
    instructor = !!state.instructor;
    loadPractice(user, state.practice);
    if (user) progress = state.progress;
  } catch {}
  window.addEventListener("hashchange", render);
  await render();
} catch {
  app.textContent = "The course library could not load. Refresh to retry.";
}
if ("serviceWorker" in navigator)
  navigator.serviceWorker.register("./sw.js").catch(() => {});
