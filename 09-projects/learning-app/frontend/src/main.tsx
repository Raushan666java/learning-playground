import { useEffect, useState, type FormEvent } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

type Mode = 'practice' | 'review';
type Lesson = { id: string; title: string; track: string; link: string; objective: string; status: string; next_review: string | null; review_due: boolean };
type History = { lesson_id: string; mode: Mode; score: number; possible: number; next_review: string; submitted_at: string };
type Dashboard = { lessons: Lesson[]; history: History[]; weekly: { attempts: number; passed: number; confirmed: number; due: number } };
type Assessment = { lesson: Lesson; mode: Mode; questions: string[] };
type Result = History & { feedback: { correct: boolean; explanation: string }[] };
type View = 'today' | 'path' | 'progress';

const navigation: { id: View; label: string; path: string }[] = [
  { id: 'today', label: 'Overview', path: 'M3 3h7v7H3zm11 0h7v7h-7zM3 14h7v7H3zm11 0h7v7h-7z' },
  { id: 'path', label: 'Learning path', path: 'M4 4h6a3 3 0 0 1 3 3v14a3 3 0 0 0-3-3H4zm16 0h-4a3 3 0 0 0-3 3v14a3 3 0 0 1 3-3h4z' },
  { id: 'progress', label: 'Progress', path: 'M4 20h16M7 15v-4m5 4V7m5 8V4' },
];

function displayDate(date: string) {
  return new Intl.DateTimeFormat('en-IN', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' })
    .format(new Date(date));
}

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
  const [view, setView] = useState<View>('today');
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
      setView('today');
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
      requestAnimationFrame(() => document.getElementById('result')?.focus());
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  const next = data?.lessons.find(lesson => lesson.review_due && lesson.status !== 'Needs practice')
    ?? data?.lessons.find(lesson => lesson.status === 'Not started' || lesson.status === 'Needs practice');

  const reviewNext = next?.review_due && next.status !== 'Needs practice';
  const metricValues = data ? [
    { label: 'Attempts', value: data.weekly.attempts, description: 'Last 7 days' },
    { label: 'Passed', value: data.weekly.passed, description: 'Last 7 days' },
    { label: 'Confirmed skills', value: data.weekly.confirmed, description: 'Passed a delayed retest' },
    { label: 'Reviews due', value: data.weekly.due, description: 'Ready to review' },
  ] : [];

  return <div className="workspace">
    <aside className="sidebar">
      <div className="brand"><span className="brand-mark" aria-hidden="true">L</span><span>Learning<br />Playground</span></div>
      <nav aria-label="Study workspace">{navigation.map(item => <button key={item.id} type="button"
        aria-current={view === item.id ? 'page' : undefined} onClick={() => { setView(item.id); window.scrollTo(0, 0); }}>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d={item.path} /></svg>{item.label}
      </button>)}</nav>
    </aside>
    <main>
    <header className="page-header"><p className="eyebrow">AI backend interview prep</p>
      <h1>{view === 'today' ? 'Study dashboard' : view === 'path' ? 'Learning path' : 'Progress report'}</h1>
    </header>
    {error && <div className="error-banner" role="alert">{error}{!data && <button type="button" onClick={() => { setError(''); void refresh(); }}>Retry</button>}</div>}
    {!data && !error && <p role="status">Loading your dashboard…</p>}
    {data && <>
      {view === 'today' && <>
      {!assessment && !result && <section id="today" className="hero">
        <p className="eyebrow">{reviewNext ? 'Review due' : 'Next study session'}</p>
        {next ? <><h2>{next.title}</h2><p>{next.objective}</p>
          <div className="actions"><a className="hero-link" href={next.link} target="_blank" rel="noreferrer">Study lesson <span aria-hidden="true">↗</span></a>
          <button disabled={busy} onClick={() => void start(next, reviewNext ? 'review' : 'practice')}>
            {reviewNext ? 'Take due retest' : 'Start practice'}
          </button></div></> : <><h2>You’re up to date</h2><p>See upcoming review dates in your learning path.</p>
          <button onClick={() => setView('path')}>View learning path</button></>}
      </section>}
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
      {result && <section id="result" role="status" tabIndex={-1} className="result-panel">
        <h2>Score {result.score} / {result.possible}</h2>
        <ul>{result.feedback.map(item => <li key={item.explanation}>
          <strong>{item.correct ? 'Correct' : 'Review'}</strong> · {item.explanation}
        </li>)}</ul>
        <p>Next review <time dateTime={result.next_review}>{displayDate(result.next_review)}</time></p>
        <button onClick={() => setResult(undefined)}>Back to study dashboard</button>
      </section>}
      </>}
      {view === 'path' && <section id="path" className="path-panel" aria-label="Course lessons">
        <div className="lesson-list">{data.lessons.map(lesson => <article key={lesson.id}>
          <div className="lesson-meta"><p className="eyebrow">{lesson.track}</p><span className="status" data-state={lesson.status}>{lesson.status}</span></div>
          <h3>{lesson.title}</h3><p>{lesson.objective}</p>
          {lesson.next_review && <p className="review-date">Review <time dateTime={lesson.next_review}>{displayDate(lesson.next_review)}</time></p>}
          <div className="actions">
            <a href={lesson.link} target="_blank" rel="noreferrer">Study lesson <span aria-hidden="true">↗</span></a>
            <button className="secondary" disabled={busy} onClick={() => void start(lesson, 'practice')}>Practice</button>
            {lesson.review_due && lesson.status !== 'Needs practice' &&
              <button disabled={busy} onClick={() => void start(lesson, 'review')}>Retest</button>}
          </div>
        </article>)}</div>
      </section>}
      {view !== 'path' && <section id="progress" className="progress-panel">
        {view === 'today' && <div className="section-title"><h2>Progress at a glance</h2><button className="text-button" onClick={() => setView('progress')}>View report <span aria-hidden="true">→</span></button></div>}
        <dl className="metrics">
          {metricValues.map(metric => <div key={metric.label}><dt>{metric.label}</dt><dd>{metric.value}</dd><dd className="metric-description">{metric.description}</dd></div>)}
        </dl>
        {view === 'progress' && <div className="history-panel"><h2>Recent attempts</h2>
        {data.history.length === 0 ? <p>Your first attempt will appear here.</p> : <ul className="history">
          {data.history.map((attempt, index) => <li key={`${attempt.submitted_at}-${index}`}>
            <strong>{data.lessons.find(item => item.id === attempt.lesson_id)?.title}</strong>
            <span>{attempt.mode === 'review' ? 'Retest' : 'Practice'} · {attempt.score}/{attempt.possible} · Review {displayDate(attempt.next_review)}</span>
          </li>)}
        </ul>}</div>}
      </section>}
    </>}
    </main>
  </div>;
}

createRoot(document.getElementById('app')!).render(<App />);
if (import.meta.env.PROD && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    void navigator.serviceWorker.register('/sw.js').catch(console.warn);
  });
}
