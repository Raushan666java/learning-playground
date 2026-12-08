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
async function api(action, data) {
  const response = await fetch(
    "account.php?action=" + action,
    data
      ? {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data),
        }
      : { cache: "no-store" },
  );
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "Request failed");
  return result;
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
const card = (c) =>
  '<a class="card" href="#course/' +
  uid(c.id) +
  '"><strong>' +
  esc(c.title) +
  "</strong><small>" +
  count(c) +
  " of " +
  c.chapters.length +
  ' chapters completed</small><progress max="' +
  c.chapters.length +
  '" value="' +
  count(c) +
  '"></progress></a>';
function outline(course) {
  const next =
    course.chapters.find((l) => !progress[l.id]?.done) || course.chapters[0];
  app.innerHTML =
    '<a class="back" href="#catalog">← Library</a><h1>' +
    esc(course.title) +
    '</h1><div class="row"><a class="action" href="' +
    href(course, next) +
    '">' +
    (count(course) ? "Continue course" : "Start course") +
    "</a><span>" +
    count(course) +
    " / " +
    course.chapters.length +
    " complete</span></div>" +
    course.chapters
      .map(
        (l, i) =>
          '<a class="lesson" href="' +
          href(course, l) +
          '">' +
          (progress[l.id]?.done ? "✓ " : "") +
          (i + 1) +
          ". " +
          esc(l.title) +
          " <small>" +
          l.minutes +
          " min" +
          (l.questions ? " · Quiz" : "") +
          "</small></a>",
      )
      .join("");
}
function catalog() {
  app.innerHTML =
    '<h1>Course library</h1><label>Search courses and chapters <input id="search" type="search"></label><p id="matches" class="muted"></p><section class="grid" id="results"></section>';
  const show = () => {
    const term = document.querySelector("#search").value.trim().toLowerCase();
    const list = courses.filter(
      (c) =>
        c.title.toLowerCase().includes(term) ||
        c.chapters.some((l) => l.title.toLowerCase().includes(term)),
    );
    document.querySelector("#matches").textContent = list.length + " courses";
    document.querySelector("#results").innerHTML =
      list.map(card).join("") +
      (term
        ? [...entries.values()]
            .filter(({ lesson }) => lesson.title.toLowerCase().includes(term))
            .slice(0, 50)
            .map(
              ({ course, lesson }) =>
                '<a class="card" href="' +
                href(course, lesson) +
                '"><small>' +
                esc(course.title) +
                "</small><strong>" +
                esc(lesson.title) +
                "</strong></a>",
            )
            .join("")
        : "");
  };
  document.querySelector("#search").oninput = show;
  show();
}
function dashboard() {
  const history = Object.entries(progress)
    .filter(([id]) => entries.has(id))
    .sort((a, b) => b[1].updated - a[1].updated);
  const latest = history.length && entries.get(history[0][0]);
  const next =
    latest &&
    (!progress[latest.lesson.id]?.done
      ? latest.lesson
      : latest.course.chapters.find((l) => !progress[l.id]?.done) ||
        latest.lesson);
  app.innerHTML =
    '<h1>Your learning dashboard</h1><div class="grid stats"><div class="card"><strong>' +
    courses.length +
    '</strong>Courses</div><div class="card"><strong>' +
    history.filter(([, p]) => p.done).length +
    '</strong>Chapters completed</div><a class="card" href="#reviews"><strong>' +
    due().length +
    '</strong>Reviews due</a></div><div class="row">' +
    (next
      ? '<a class="action" href="' +
        href(latest.course, next) +
        '">Continue ' +
        esc(next.title) +
        "</a>"
      : '<a class="action" href="#catalog">Choose your first course</a>') +
    '<a href="#paths">Learning paths</a> · <a href="#report">Progress report</a> · <a href="#account">' +
    (user ? "Manage account" : "Sign in to sync progress") +
    "</a></div><h2>" +
    (latest ? "Your courses" : "Explore courses") +
    '</h2><section class="grid">' +
    (latest
      ? courses.filter((c) => c.chapters.some((l) => progress[l.id]))
      : courses.slice(0, 6)
    )
      .map(card)
      .join("") +
    "</section>";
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
  if (user)
    app.insertAdjacentHTML(
      "beforeend",
      '<p><a href="#work">' +
        (instructor ? "Instructor review queue" : "My submitted work") +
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
  if (!user) {
    account();
    return;
  }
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
  if (!user) {
    account();
    return;
  }
  const { items } = await api("submissions", {});
  if (token !== sequence) return;
  app.innerHTML =
    '<a class="back" href="#report">← Progress report</a><h1>' +
    (instructor ? "Instructor review queue" : "Submitted work") +
    "</h1>";
  if (!items.length)
    app.insertAdjacentHTML("beforeend", "<p>No submissions to show.</p>");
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
  app.innerHTML =
    "<h1>Learner account</h1>" +
    (user
      ? "<p>Signed in as " +
        esc(user) +
        '</p><button id="logout">Sign out</button>'
      : '<p>Guest progress is saved on this device. Signed-in progress is saved to your account.</p><form id="auth"><fieldset><label>Email <input name="email" required type="email"></label><label>Password <input name="password" required type="password" autocomplete="current-password"></label><div class="row"><button value="login">Sign in</button><button value="register">Create account</button></div></fieldset></form>') +
    '<p role="status" id="notice"></p>';
  async function change(action, data) {
    try {
      await api(action, data);
      const state = await api("state");
      user = state.user;
      instructor = !!state.instructor;
      progress = user
        ? state.progress
        : JSON.parse(localStorage.getItem(localKey) || "{}");
      location.hash = "home";
    } catch (e) {
      document.querySelector("#notice").textContent = e.message;
    }
  }
  if (user)
    document.querySelector("#logout").onclick = () => change("logout", {});
  else
    document.querySelector("#auth").onsubmit = (e) => {
      e.preventDefault();
      void change(
        e.submitter.value,
        Object.fromEntries(new FormData(e.target)),
      );
    };
}
async function reader(course, lesson, token) {
  const response = await fetch("data/chapters/" + lesson.id + ".json");
  if (!response.ok) throw Error("Chapter failed to load.");
  const data = await response.json();
  if (token !== sequence) return;
  const index = course.chapters.indexOf(lesson),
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
    ' min</p><article class="reader"><iframe class="reading" sandbox="" title="Chapter material"></iframe></article><p><a rel="noreferrer" target="_blank" href="' +
    esc(data.url) +
    '">Open source chapter</a></p><h2>Recall notes</h2><label>What can you explain from memory?<textarea id="notes" rows="4" maxlength="8000">' +
    esc(p.note || "") +
    '</textarea></label><div class="row"><button id="save">Save notes</button><button id="done">' +
    (p.done ? "Undo completion" : "Mark complete") +
    "</button>" +
    (next
      ? '<a href="' + href(course, next) + '">Next chapter →</a>'
      : '<a href="#course/' + uid(course.id) + '">Course overview</a>') +
    '</div><div id="quiz"></div><p id="notice" role="status"></p>';
  const frame = document.querySelector("iframe");
  const chapterDocument = new DOMParser().parseFromString(
    data.html,
    "text/html",
  );
  for (const image of chapterDocument.querySelectorAll('img[src^="/img/"]')) {
    image.setAttribute(
      "src",
      new URL("." + image.getAttribute("src"), location.href).href,
    );
    image.setAttribute("loading", "lazy");
  }
  frame.srcdoc =
    '<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src ' +
    "'none'; img-src " +
    location.origin +
    " https://mangokite.pages.dev data:; style-src 'unsafe-inline'; base-uri https://mangokite.pages.dev" +
    '"><base href="' +
    esc(data.url + "/") +
    '"><style>body{font:17px/1.7 system-ui;color:#243431;max-width:80ch;margin:1rem auto;padding:0 1rem}img{max-width:100%}pre{overflow:auto;background:#eef1ed;padding:1rem}table{display:block;overflow:auto}td,th{border:1px solid #ccd5ce;padding:.4rem}a{color:#266655}</style>' +
    chapterDocument.body.innerHTML;
  const notice = document.querySelector("#notice");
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
  if (user) {
    const evidence = document.createElement("form");
    evidence.innerHTML =
      '<h2>Submit practical work</h2><label>Describe your result or include a project link<textarea name="evidence" required minlength="10" maxlength="3000" rows="3"></textarea></label><div class="row"><button>Submit for feedback</button><a href="#work">View submissions</a></div>';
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
        notice.textContent = "Work submitted for instructor review.";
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
  const token = ++sequence;
  app.onclick = null;
  const [page, c, id] = location.hash
    .slice(1)
    .split("/")
    .map(decodeURIComponent);
  try {
    const course = courses.find((x) => x.id === c);
    if (page === "catalog") catalog();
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
      entries.set(lesson.id, { course, lesson });
  try {
    const state = await api("state");
    user = state.user;
    instructor = !!state.instructor;
    if (user) progress = state.progress;
  } catch {}
  window.addEventListener("hashchange", render);
  await render();
} catch {
  app.textContent = "The course library could not load. Refresh to retry.";
}
if ("serviceWorker" in navigator)
  navigator.serviceWorker.register("./sw.js").catch(() => {});
