import { useEffect, useState, type FormEvent } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

type Mode = 'practice' | 'review';
type Lesson = { id: string; title: string; track: string; link: string; objective: string; status: string; next_review: string | null; review_due: boolean };
type History = { lesson_id: string; mode: Mode; score: number; possible: number; next_review: string; submitted_at: string };
type Dashboard = { lessons: Lesson[]; history: History[]; weekly: { attempts: number; passed: number; confirmed: number; due: number } };
type Assessment = { lesson: Lesson; mode: Mode; questions: string[] };
type Result = History & { feedback: { correct: boolean; explanation: string }[] };

async function api<T>(url: string, init?: RequestInit): Promise<T> {
  const response = await fetch(url, init);
  if (!response.ok) {
    const error = await response.json().catch(() => null);
    throw new Error(typeof error?.detail === 'string' ? error.detail : 'Could not reach the learning app. Try again.');
  }
  return response.json();
}

function App() {
  const [data, setData] = useState<Dashboard>();
  const [assessment, setAssessment] = useState<Assessment>();
  const [result, setResult] = useState<Result>();
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  function refresh() {
    return api<Dashboard>('/api/study').then(setData).catch((err: Error) => setError(err.message));
  }

  useEffect(() => { void refresh(); }, []);

  async function start(lesson: Lesson, mode: Mode) {
    setBusy(true);
    setError('');
    try {
      const { questions } = await api<{ questions: string[] }>(`/api/study/${lesson.id}/${mode}`);
      setAssessment({ lesson, mode, questions });
      setResult(undefined);
      requestAnimationFrame(() => document.getElementById('assessment')?.focus());
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!assessment || busy) return;
    const form = new FormData(event.currentTarget);
    setBusy(true);
    setError('');
    try {
      const saved = await api<Result>(`/api/study/${assessment.lesson.id}/attempts`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          mode: assessment.mode,
          answers: assessment.questions.map((_, index) => Number(form.get(`answer-${index}`))),
        }),
      });
      setResult(saved);
      setAssessment(undefined);
      await refresh();
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  const next = data?.lessons.find(lesson => lesson.review_due && lesson.status !== 'Needs practice')
    ?? data?.lessons.find(lesson => lesson.status === 'Not started' || lesson.status === 'Needs practice');

  return <main>
    <header><p className="eyebrow">AI backend interview prep</p><h1>Learning Playground</h1></header>
    <nav aria-label="Dashboard sections"><a href="#today">Today</a><a href="#path">Learning path</a><a href="#progress">Progress</a></nav>
    {error && <p role="alert">{error}</p>}
    {!data && !error && <p role="status">Loading your dashboard…</p>}
    {data && <>
      <section id="today">
        <h2>Today</h2>
        {next ? <><h3>{next.title}</h3><p>{next.objective}</p>
          <button disabled={busy} onClick={() => void start(next, next.review_due && next.status !== 'Needs practice' ? 'review' : 'practice')}>
            {next.review_due && next.status !== 'Needs practice' ? 'Take due retest' : 'Start next practice'}
          </button></> : <p>You have no reviews due. Check the learning path for your upcoming dates.</p>}
      </section>
      {assessment && <section id="assessment" tabIndex={-1}>
        <h2>{assessment.lesson.title} · {assessment.mode === 'review' ? 'Retest' : 'Practice'}</h2>
        <form onSubmit={submit}>
          {assessment.questions.map((question, index) => <label key={question}>
            {question}
            <input name={`answer-${index}`} type="number" inputMode="numeric" min={-10000} max={10000} required />
          </label>)}
          <div className="actions"><button disabled={busy}>{busy ? 'Saving…' : 'Submit answers'}</button>
          <button type="button" className="secondary" disabled={busy} onClick={() => setAssessment(undefined)}>Cancel</button></div>
        </form>
      </section>}
      {result && <section role="status">
        <h2>Score {result.score} / {result.possible}</h2>
        <ul>{result.feedback.map(item => <li key={item.explanation}>
          <strong>{item.correct ? 'Correct' : 'Review'}</strong> · {item.explanation}
        </li>)}</ul>
        <p>Next review: <time dateTime={result.next_review}>{result.next_review}</time></p>
      </section>}
      <section id="path">
        <h2>Learning path</h2>
        <div className="lesson-list">{data.lessons.map(lesson => <article key={lesson.id}>
          <p className="eyebrow">{lesson.track} · {lesson.status}</p>
          <h3>{lesson.title}</h3><p>{lesson.objective}</p>
          <p>{lesson.next_review && <>Review date: <time dateTime={lesson.next_review}>{lesson.next_review}</time></>}</p>
          <div className="actions">
            <a href={lesson.link} target="_blank" rel="noreferrer">Study lesson</a>
            <button disabled={busy} onClick={() => void start(lesson, 'practice')}>Practice</button>
            {lesson.review_due && lesson.status !== 'Needs practice' &&
              <button disabled={busy} onClick={() => void start(lesson, 'review')}>Retest</button>}
          </div>
        </article>)}</div>
      </section>
      <section id="progress">
        <h2>Progress report</h2>
        <p>Attempts in the last 7 days</p>
        <dl className="metrics">
          {Object.entries({ Attempts: data.weekly.attempts, Passed: data.weekly.passed, 'Skills confirmed': data.weekly.confirmed, 'Reviews due': data.weekly.due }).map(([label, value]) =>
            <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}
        </dl>
        <h3>Recent attempts</h3>
        {data.history.length === 0 ? <p>Your first attempt will appear here.</p> : <ul className="history">
          {data.history.map((attempt, index) => <li key={`${attempt.submitted_at}-${index}`}>
            <strong>{data.lessons.find(item => item.id === attempt.lesson_id)?.title}</strong>
            <span>{attempt.mode} · {attempt.score}/{attempt.possible} · Review {attempt.next_review}</span>
          </li>)}
        </ul>}
      </section>
    </>}
  </main>;
}

createRoot(document.getElementById('app')!).render(<App />);
if (import.meta.env.PROD && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    void navigator.serviceWorker.register('/sw.js').catch(console.warn);
  });
}
