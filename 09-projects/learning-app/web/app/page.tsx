'use client';

import { useEffect, useState, type FormEvent } from 'react';
import { canReview, createStudyClient, displayDate, nextLesson, type Assessment, type Dashboard, type Lesson, type LessonInput, type Mode, type Preparation, type Result } from '@learning/study';

const client = createStudyClient();

type View = 'today' | 'path' | 'progress';

const navigation: { id: View; label: string; path: string }[] = [
  { id: 'today', label: 'Overview', path: 'M3 3h7v7H3zm11 0h7v7h-7zM3 14h7v7H3zm11 0h7v7h-7z' },
  { id: 'path', label: 'Learning path', path: 'M4 4h6a3 3 0 0 1 3 3v14a3 3 0 0 0-3-3H4zm16 0h-4a3 3 0 0 0-3 3v14a3 3 0 0 1 3-3h4z' },
  { id: 'progress', label: 'Progress', path: 'M4 20h16M7 15v-4m5 4V7m5 8V4' },
];

export default function StudyDashboard() {
  const [data, setData] = useState<Dashboard>();
  const [view, setView] = useState<View>('today');
  const [preparations, setPreparations] = useState<Preparation[]>([]);
  const [selectedId, setSelectedId] = useState('starter');
  const [editor, setEditor] = useState<'new' | 'lesson'>();
  const [reading, setReading] = useState<Lesson>();
  const [assessment, setAssessment] = useState<Assessment>();
  const [result, setResult] = useState<Result>();
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  function refresh(id = selectedId) {
    return client.dashboard(id).then(setData).catch((err: Error) => setError(err.message));
  }

  useEffect(() => {
    const requested = new URLSearchParams(window.location.search).get('preparation') || 'starter';
    setSelectedId(requested);
    void refresh(requested);
    void client.preparations().then(setPreparations).catch((err: Error) => setError(err.message));
  }, []);

  async function selectPreparation(id: string) {
    setBusy(true);
    setError('');
    try {
      const dashboard = await client.dashboard(id);
      setSelectedId(id);
      setData(dashboard);
      setAssessment(undefined);
      setReading(undefined);
      setResult(undefined);
      setEditor(undefined);
      setView('today');
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function savePreparation(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy || !editor) return;
    const form = new FormData(event.currentTarget);
    const field = (name: string) => String(form.get(name) ?? '').trim();
    const lesson: LessonInput = {
      title: field('lessonTitle'), objective: field('objective'), link: field('link') || undefined,
      practice: { question: field('practiceQuestion'), answer: field('practiceAnswer') },
      review: { question: field('reviewQuestion'), answer: field('reviewAnswer') },
    };
    setBusy(true);
    setError('');
    try {
      let id = selectedId;
      if (editor === 'new') {
        const created = await client.createPreparation(field('planTitle'), lesson);
        id = created.id;
        setPreparations(current => [...current, created]);
      } else {
        await client.addLesson(id, lesson);
      }
      setEditor(undefined);
      setSelectedId(id);
      setView('path');
      await refresh(id);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function start(lesson: Lesson, mode: Mode) {
    setBusy(true);
    setError('');
    try {
      const content = await client.questions(lesson.id, mode);
      setAssessment({ lesson, mode, ...content });
      setReading(undefined);
      setResult(undefined);
      setView('today');
      requestAnimationFrame(() => document.getElementById('assessment')?.focus());
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  function openLesson(lesson: Lesson) {
    setResult(undefined);
    setAssessment(undefined);
    setReading(lesson);
    setView('today');
    requestAnimationFrame(() => document.getElementById('reading')?.focus());
  }

  async function finishReading(lesson: Lesson) {
    setBusy(true);
    setError('');
    try {
      await client.markStudied(lesson.id);
      await refresh();
      await start(lesson, 'practice');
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
      const answers = assessment.questions.map((_, index) => {
        const value = String(form.get(`answer-${index}`) ?? '').trim();
        return assessment.answer_kind === 'number' ? Number(value) : value;
      });
      const saved = await client.submit(assessment.lesson.id, assessment.mode, answers);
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

  const next = data && nextLesson(data.lessons);
  const reviewNext = next && canReview(next);
  const metricValues = data ? [
    { label: 'Attempts', value: data.weekly.attempts, description: 'Last 7 days' },
    { label: 'Passed', value: data.weekly.passed, description: 'Last 7 days' },
    { label: 'Confirmed skills', value: data.weekly.confirmed, description: 'Passed a delayed retest' },
    { label: 'Reviews due', value: data.weekly.due, description: 'Ready to review' },
    { label: 'Lessons studied', value: data.weekly.studied ?? 0, description: `Of ${data.lessons.length} in this preparation` },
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
    <header className="page-header"><p className="eyebrow">Study workspace</p>
      <h1>{view === 'today' ? 'Study dashboard' : view === 'path' ? 'Learning path' : 'Progress report'}</h1>
    </header>
    <div className="actions preparation-controls">
      <label>Preparation<select value={selectedId} disabled={busy} onChange={event => void selectPreparation(event.target.value)}>
        {preparations.length === 0 && <option value="starter">AI backend interview prep</option>}
        {preparations.map(plan => <option key={plan.id} value={plan.id}>{plan.title}</option>)}
      </select></label>
      <button className="secondary" disabled={busy} onClick={() => { setEditor('new'); setAssessment(undefined); setResult(undefined); }}>New preparation</button>
      {preparations.find(plan => plan.id === selectedId)?.editable && <button className="secondary" disabled={busy} onClick={() => { setEditor('lesson'); setAssessment(undefined); setResult(undefined); }}>Add lesson</button>}
    </div>
    {error && <div className="error-banner" role="alert">{error}{!data && <button type="button" onClick={() => { setError(''); void refresh(); }}>Retry</button>}</div>}
    {editor && <section>
      <h2>{editor === 'new' ? 'New preparation' : 'Add a lesson'}</h2>
      <form key={editor} onSubmit={savePreparation}>
        {editor === 'new' && <label>Preparation name<input name="planTitle" maxLength={120} required /></label>}
        <label>Lesson title<input name="lessonTitle" maxLength={120} required /></label>
        <label>What will you learn?<input name="objective" maxLength={500} required /></label>
        <label>Study link (optional)<input name="link" type="url" /></label>
        <label>Practice question<input name="practiceQuestion" maxLength={500} required /></label>
        <label>Expected practice answer<input name="practiceAnswer" maxLength={500} required /></label>
        <label>Different retest question<input name="reviewQuestion" maxLength={500} required /></label>
        <label>Expected retest answer<input name="reviewAnswer" maxLength={500} required /></label>
        <div className="actions"><button disabled={busy}>{busy ? 'Saving…' : 'Save'}</button>
        <button type="button" className="secondary" disabled={busy} onClick={() => setEditor(undefined)}>Cancel</button></div>
      </form>
    </section>}
    {!data && !error && <p role="status">Loading your dashboard…</p>}
    {data && !editor && <>
      {view === 'today' && <>
      {!assessment && !result && !reading && <section id="today" className="hero">
        <p className="eyebrow">{reviewNext ? 'Review due' : 'Next study session'}</p>
        {next ? <><h2>{next.title}</h2><p>{next.objective}</p>
          <div className="actions">{next.link && <a className="hero-link" href={next.link} target="_blank" rel="noreferrer">Study lesson <span aria-hidden="true">↗</span></a>}
          <button disabled={busy} onClick={() => {
            if (!reviewNext && next.reading && !next.studied) openLesson(next);
            else void start(next, reviewNext ? 'review' : 'practice');
          }}>
            {reviewNext ? 'Take due retest' : next.reading && !next.studied ? 'Open lesson' : 'Start practice'}
          </button></div></> : <><h2>You’re up to date</h2><p>See upcoming review dates in your learning path.</p>
          <button onClick={() => setView('path')}>View learning path</button></>}
      </section>}
      {reading && <section id="reading" tabIndex={-1}>
        <p className="eyebrow">{reading.track}</p>
        <h2>{reading.title}</h2>
        <p>{reading.objective}</p>
        <h3>Study</h3><p>{reading.reading}</p>
        <h3>Hands-on lab</h3><p>{reading.lab}</p>
        <div className="actions"><button disabled={busy} onClick={() => void finishReading(reading)}>Mark studied and take test</button>
        <button className="secondary" disabled={busy} onClick={() => setReading(undefined)}>Back</button></div>
      </section>}
      {assessment && <section id="assessment" tabIndex={-1}>
        <h2>{assessment.lesson.title} · {assessment.mode === 'review' ? 'Retest' : 'Practice'}</h2>
        <form onSubmit={submit}>
          {assessment.questions.map((question, index) => <label key={question}>
            {question}
            <input name={`answer-${index}`} type={assessment.answer_kind === 'number' ? 'number' : 'text'}
              inputMode={assessment.answer_kind === 'number' ? 'numeric' : 'text'} min={-10000} max={10000} maxLength={500} required />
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
            {lesson.link && <a href={lesson.link} target="_blank" rel="noreferrer">Study lesson <span aria-hidden="true">↗</span></a>}
            {lesson.reading && <button className="secondary" disabled={busy} onClick={() => openLesson(lesson)}>Open lesson</button>}
            <button className="secondary" disabled={busy} onClick={() => void start(lesson, 'practice')}>Practice</button>
            {canReview(lesson) &&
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
