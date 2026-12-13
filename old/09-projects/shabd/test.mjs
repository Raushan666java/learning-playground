/**
 * Tests for index.html. No dependencies, no install:
 *
 *     cd 09-projects/shabd
 *     node test.mjs
 *
 * The tests read the real index.html and pull the functions out of it by name,
 * so they exercise the shipped code rather than a copy that can drift.
 */

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(join(here, "index.html"), "utf8");

/* ---------- extract source slices ---------- */

/** From `marker` to the `;` that closes the statement (bracket-aware). */
function declaration(src, marker) {
  const start = src.indexOf(marker);
  if (start === -1) throw new Error("could not find in index.html: " + marker);
  let depth = 0;
  for (let i = start; i < src.length; i++) {
    const ch = src[i];
    if (ch === "(" || ch === "[" || ch === "{") depth++;
    else if (ch === ")" || ch === "]" || ch === "}") depth--;
    else if (ch === ";" && depth === 0) return src.slice(start, i + 1);
  }
  throw new Error("unterminated statement: " + marker);
}

/** From `marker` to its matching closing brace. */
function block(src, marker) {
  const start = src.indexOf(marker);
  if (start === -1) throw new Error("could not find in index.html: " + marker);
  let depth = 0;
  let seen = false;
  for (let i = start; i < src.length; i++) {
    if (src[i] === "{") { depth++; seen = true; }
    else if (src[i] === "}") {
      depth--;
      if (seen && depth === 0) return src.slice(start, i + 1);
    }
  }
  throw new Error("unbalanced braces: " + marker);
}

const wordsSource = declaration(html, "const WORDS = [");
const scoreSource = block(html, "function scoreGuess(guess, answer)");
const dailySource =
  block(html, "function todayKey()") +
  "\n" +
  declaration(html, "const gcd = ") +
  "\n" +
  declaration(html, "const STRIDE = ") +
  "\n" +
  block(html, "function answerForToday()");

const WORD_LEN = 5;
const WORDS = new Function(wordsSource + "; return WORDS;")();
const scoreGuess = new Function("WORD_LEN", scoreSource + "; return scoreGuess;")(WORD_LEN);
const answerForToday = new Function("WORDS", dailySource + "; return answerForToday;")(WORDS);

/* ---------- tiny harness ---------- */

let pass = 0;
const failures = [];

function test(name, fn) {
  try {
    fn();
    pass++;
    console.log("  ok    " + name);
  } catch (e) {
    failures.push({ name, message: e.message });
    console.log("  FAIL  " + name + "\n        " + e.message);
  }
}

function same(actual, expected, note = "") {
  const a = JSON.stringify(actual);
  const b = JSON.stringify(expected);
  if (a !== b) throw new Error(`${note}got ${a}, expected ${b}`);
}

function ok(cond, message) {
  if (!cond) throw new Error(message);
}

const C = "correct", P = "present", A = "absent";

/* ---------- source hygiene ---------- */

console.log("\nsource");
test("index.html is pure ASCII (no mojibake, no BOM)", () => {
  const nonAscii = [...Buffer.from(html, "utf8")].filter(b => b > 127);
  ok(nonAscii.length === 0, `found ${nonAscii.length} non-ASCII bytes`);
});
test("no Devanagari (would need font shaping this build does not have)", () => {
  ok(!/[\u0900-\u097F]/.test(html), "Devanagari codepoints present");
});
test("answer comes from the daily bank, not from input", () => {
  ok(/answer:\s*answerForToday\(\)/.test(html), "state.answer is not derived from answerForToday()");
});

/* ---------- scoring ---------- */

console.log("\nscoring");
test("exact match is all green", () => same(scoreGuess("KITAB", "KITAB"), [C, C, C, C, C]));
test("no shared letters is all grey", () => same(scoreGuess("ABCDE", "FGHIJ"), [A, A, A, A, A]));
test("one result per letter", () => same(scoreGuess("ABCDE", "ABCDE").length, 5));

console.log("\nscoring: duplicate letters");
test("guess repeats a letter the answer has once", () =>
  same(scoreGuess("KKKKK", "KITAB"), [C, A, A, A, A]));
test("answer repeats a letter, guess has it once", () =>
  same(scoreGuess("AXXXX", "PAANI"), [P, A, A, A, A]));
test("three spare letters, only one spare in the answer", () =>
  same(scoreGuess("NAAAN", "SAPNA"), [P, C, P, A, A]));
test("rotation of all five letters", () =>
  same(scoreGuess("AANIP", "PAANI"), [P, C, P, P, P]));
test("partly overlapping real words", () => {
  same(scoreGuess("PYAAR", "KAMAL"), [A, A, P, C, A]);
  same(scoreGuess("GALTI", "KITAB"), [A, P, A, P, P]);
});
test("green wins over yellow for the same letter", () => {
  // answer SACH A: S at 0 green; guess has a second S that must not go yellow
  const r = scoreGuess("SASAR", "SACHA");
  same(r[0], C);
  ok(r.filter(x => x === P || x === C).length <= 3, "too many letters credited");
});

/* ---------- word bank ---------- */

console.log("\nword bank");
test("every word is exactly 5 letters", () => same(WORDS.filter(w => w.length !== 5), []));
test("every word is A-Z only", () => same(WORDS.filter(w => !/^[A-Z]{5}$/.test(w)), []));
test("no duplicate words", () => same(WORDS.filter((w, i) => WORDS.indexOf(w) !== i), []));
test("bank is big enough to stay fresh", () => ok(WORDS.length >= 50, `only ${WORDS.length} words`));

/* ---------- daily answer ---------- */

console.log("\ndaily answer");
function answerOn(y, m, d) {
  const FixedDate = class extends Date {
    constructor() { super(Date.UTC(y, m - 1, d, 12, 0, 0)); }
  };
  const fn = new Function("Date", "WORDS", dailySource + "; return answerForToday;")(FixedDate, WORDS);
  return fn();
}

test("stride is coprime with the bank size", () => {
  const stride = new Function("WORDS", dailySource + "; return STRIDE;")(WORDS);
  const gcd = (a, b) => (b ? gcd(b, a % b) : a);
  ok(gcd(stride, WORDS.length) === 1, `stride ${stride} and size ${WORDS.length} share a factor`);
});
test("one full cycle serves every word exactly once", () => {
  const seen = [];
  const start = Date.UTC(2026, 0, 1);
  for (let i = 0; i < WORDS.length; i++) {
    const d = new Date(start + i * 86400000);
    seen.push(answerOn(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate()));
  }
  same([...new Set(seen)].length, WORDS.length);
});
test("consecutive days never repeat", () => {
  const start = Date.UTC(2026, 0, 1);
  let prev = null;
  for (let i = 0; i < WORDS.length; i++) {
    const d = new Date(start + i * 86400000);
    const w = answerOn(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate());
    ok(w !== prev, `repeat on day ${i}: ${w}`);
    prev = w;
  }
});
test("answer is stable within the same day", () => {
  same(answerOn(2026, 10, 26), answerOn(2026, 10, 26));
});
test("answer actually changes across days", () => {
  ok(answerOn(2026, 10, 26) !== answerOn(2026, 10, 27), "same word two days running");
});

/* ---------- summary ---------- */

console.log(`\n${pass} passed, ${failures.length} failed`);
if (failures.length) {
  console.log("\nfailures:");
  for (const f of failures) console.log("  - " + f.name + ": " + f.message);
  process.exit(1);
}
