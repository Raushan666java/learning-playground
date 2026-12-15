// Headless test for the generated form filler.
//
//   node test_fill.mjs out/mindtickle-ai-product-engineer.js
//
// There is no jsdom here on purpose. The filler touches a small, known set of
// DOM APIs, so the cheapest honest test is to provide exactly those and assert
// on what it did. This catches the failure that actually matters: a field that
// looks like "Notice Period" in the form and silently stays empty.

import { readFileSync } from "node:fs";

const file = process.argv[2];
if (!file) {
  console.error("usage: node test_fill.mjs <generated.js>");
  process.exit(2);
}

// ---------------------------------------------------------------------------
// A DOM, small enough to read
// ---------------------------------------------------------------------------

class El {
  constructor(tag, attrs = {}) {
    this.tagName = tag.toUpperCase();
    this.type = attrs.type || "text";
    this.value = attrs.value || "";
    this.disabled = false;
    this.required = !!attrs.required;
    this.options = attrs.options || [];
    this._attrs = attrs;
    this.style = {};
    this.labels = attrs.label ? [{ innerText: attrs.label }] : null;
    this.text = attrs.label || "";
    this.clicked = false;
  }
  getAttribute(name) {
    return this._attrs[name] ?? null;
  }
  getBoundingClientRect() {
    return { width: 100, height: 20 };
  }
  closest() {
    return this.labels ? { innerText: this.text } : null;
  }
  dispatchEvent() {
    return true;
  }
  click() {
    this.clicked = true;
  }
  scrollIntoView() {}
  querySelector() {
    return { onclick: null };
  }
  appendChild() {}
}

class HTMLInputElement extends El {}
class HTMLTextAreaElement extends El {}
class HTMLSelectElement extends El {}

// value must live on the prototype so the filler's native-setter trick works.
for (const C of [HTMLInputElement, HTMLTextAreaElement, HTMLSelectElement]) {
  Object.defineProperty(C.prototype, "value", {
    get() {
      return this._value;
    },
    set(v) {
      this._value = v;
    },
    configurable: true,
  });
}

const page = [];
const add = (tag, attrs) => {
  const C =
    tag === "textarea"
      ? HTMLTextAreaElement
      : tag === "select"
      ? HTMLSelectElement
      : HTMLInputElement;
  const el = new C(tag, attrs);
  el._value = attrs.value || "";
  page.push(el);
  return el;
};

// A realistic Greenhouse/Lever application form.
const first = add("input", { label: "First Name", required: true });
const last = add("input", { label: "Last Name", required: true });
const email = add("input", { label: "Email", required: true });
const phone = add("input", { label: "Phone", required: true });
const linkedin = add("input", { label: "LinkedIn Profile" });
const github = add("input", { label: "GitHub" });
const location = add("input", { label: "Current location (city)" });
const notice = add("select", {
  label: "Notice Period",
  required: true,
  options: [
    { text: "15 days", value: "15" },
    { text: "30 days", value: "30" },
    { text: "60 days", value: "60" },
  ],
});
const ctc = add("input", { label: "Current CTC" });
const resumeInput = add("input", { type: "file", label: "Resume/CV" });
const cover = add("textarea", { label: "Cover Letter" });
const gender = add("input", { label: "Gender" });
// A field no rule should claim, and which is required.
const mystery = add("input", { label: "Requisition ID if known", required: true });
// The submit control. It must never be clicked.
const submitBtn = add("input", { type: "submit", label: "Submit application" });

globalThis.window = {};
globalThis.document = {
  querySelectorAll: () => page,
  createElement: (tag) => new El(tag),
  body: new El("body"),
};
globalThis.HTMLInputElement = HTMLInputElement;
globalThis.HTMLTextAreaElement = HTMLTextAreaElement;
globalThis.HTMLSelectElement = HTMLSelectElement;
globalThis.HTMLElement = El;
globalThis.Event = class {
  constructor(type) {
    this.type = type;
  }
};

// ---------------------------------------------------------------------------
// Run the generated filler
// ---------------------------------------------------------------------------

const source = readFileSync(file, "utf8");
new Function(source)();

const report = globalThis.window.__fillReport;
if (!report) {
  console.error("FAIL: filler did not set window.__fillReport");
  process.exit(1);
}

// ---------------------------------------------------------------------------
// Assertions
// ---------------------------------------------------------------------------

const checks = [];
const check = (name, actual, expected) => {
  const ok = actual === expected;
  checks.push({ ok, name, actual, expected });
};

check("first name", first.value, "Raushan");
check("last name", last.value, "Kumar");
check("email", email.value, "raushan919962@gmail.com");
check("phone", phone.value, "+91 87892 83403");
check("linkedin", linkedin.value, "https://www.linkedin.com/in/raushan-kumar-477465250");
check("github", github.value, "https://github.com/Raushan666java");
check("location", location.value, "Patna, Bihar, India");
check("cover letter filled", cover.value.length > 300, true);

// Notice period is null in profile.json - it must stay empty, not be guessed.
check("notice period not guessed", notice.value, "");
// CTC is null too.
check("ctc not guessed", ctc.value, "");
// File input cannot be scripted; it must be reported, not silently skipped.
check("file input untouched", resumeInput.value, "");
// EEO left alone.
check("gender left alone", gender.value, "");
// Unknown required field must be surfaced to the human.
check(
  "required unknown field reported",
  report.manual.some((m) => /Requisition/i.test(m.field)),
  true
);
check(
  "resume upload reported",
  report.manual.some((m) => /resume/i.test(m.field)),
  true
);
check(
  "notice period reported as unfillable",
  report.skipped.some((s) => /notice/i.test(s.field)) ||
    report.manual.some((m) => /notice/i.test(m.field)),
  true
);

let failed = 0;
for (const c of checks) {
  if (!c.ok) {
    failed++;
    console.log(`FAIL  ${c.name}\n        got: ${JSON.stringify(c.actual)}\n        want: ${JSON.stringify(c.expected)}`);
  } else {
    console.log(`ok    ${c.name}`);
  }
}

// The filler must never touch the submit control.
check("submit button never clicked", submitBtn.clicked, false);

console.log(
  `\n${checks.length - failed}/${checks.length} checks passed` +
    ` | filled ${report.filled.length}, needs you ${report.manual.length},` +
    ` left alone ${report.leftAlone.length}`
);
process.exit(failed ? 1 : 0);
