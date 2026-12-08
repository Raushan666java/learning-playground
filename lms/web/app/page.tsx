'use client';

import { useEffect, useState } from 'react';
import { LearningAccount } from './learning-account';
import Practice from './practice';

type Lesson = { id: string; title: string; objective: string; recallPrompt: string; sourceUrl?: string };
type Course = { title: string; lessons: Lesson[]; completed: string[]; dueReviews: string[]; resume: string | null };

async function api<T>(path: string, method = 'GET', signal?: AbortSignal): Promise<T> {
  const response = await fetch((process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + path, { method, signal, cache: 'no-store' });
  if (!response.ok) throw new Error('Request failed');
  return response.json();
}

export default function CoursePage() {
  const [course, setCourse] = useState<Course>();
  const [selected, setSelected] = useState<string>();
  const [source, setSource] = useState('');
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');
  const [attempt, setAttempt] = useState(0);
  const [sourceAttempt, setSourceAttempt] = useState(0);
  const lesson = course?.lessons.find(({ id }) => selected === id);
  const activeId = lesson?.id;
  const resumeLesson = course?.lessons.find(({ id }) => id === course.resume);
  const dueLessons = course?.lessons.filter(({ id }) => course.dueReviews.includes(id)) ?? [];

  function openLesson(id: string, section = 'current-lab') {
    if (id !== activeId) {
      setSource('');
      setSelected(id);
    }
    document.getElementById(section)?.scrollIntoView({ block: 'start' });
  }
  const done = !!lesson && !!course?.completed.includes(lesson.id);

  useEffect(() => {
    const controller = new AbortController();
    api<Course>('/api/course', 'GET', controller.signal).then((result) => {
      setCourse(result);
      setSelected(result.lessons.find(({ id }) => !result.completed.includes(id))?.id ?? result.lessons[0]?.id);
    }).catch(() => {
      if (!controller.signal.aborted) setMessage('Could not load the course.');
    });
    return () => controller.abort();
  }, [attempt]);

  useEffect(() => {
    if (!activeId) return;
    const controller = new AbortController();
    api<{ source: string }>('/api/lessons/' + activeId + '/source', 'GET', controller.signal)
      .then((result) => setSource(result.source))
      .catch(() => {
        if (!controller.signal.aborted) setSource('Source unavailable. Select the lesson again to retry.');
      });
    return () => controller.abort();
  }, [activeId, sourceAttempt]);

  async function updateProgress() {
    if (!lesson || busy) return;
    setBusy(true);
    setMessage('');
    try {
      setCourse(await api<Course>('/api/lessons/' + lesson.id + '/completion', done ? 'DELETE' : 'PUT'));
      setMessage('Progress saved.');
    } catch {
      setMessage('Could not save progress. Try again.');
    } finally {
      setBusy(false);
    }
  }

  return <>
    <header className="site-header">
      <strong>Learning Playground</strong>
      <nav aria-label="Learning sections">
        <a href="#current-lab">Study</a>
        <a href="#spaced-practice">Review</a>
        <a href="#learning-record">Assessments &amp; progress</a>
      </nav>
    </header>
    <main>
      <h1>{course?.title ?? 'Learning Playground'}</h1>
      {course?.lessons.length === 0 && <p>No courses published yet. Instructors can publish a course from the learning record.</p>}
      {course && course.lessons.length > 0 && <section className="study-dashboard" aria-label="Study dashboard">
        <div>
          <h2>Continue learning</h2>
          <label htmlFor="progress">{course.completed.length} of {course.lessons.length} labs complete</label>
          <progress id="progress" value={course.completed.length} max={course.lessons.length} />
          {!resumeLesson && <a href="#learning-record">View assessments and certificate</a>}
          {resumeLesson && <button onClick={() => openLesson(resumeLesson.id)}>{course.completed.length ? 'Resume' : 'Start'} {resumeLesson.title}</button>}
        </div>
        <div>
          <h2>Due for review</h2>
          {dueLessons.length ? <ul>{dueLessons.map((item) => <li key={item.id}>
            <button onClick={() => openLesson(item.id, 'spaced-practice')}>{item.title}</button>
          </li>)}</ul> : <p>No reviews due.</p>}
          <a href="#spaced-practice">Open spaced practice</a>
        </div>
      </section>}
      <p role="status">{message || (!course && 'Loading course…')}</p>
      {!course && message && <button onClick={() => { setMessage(''); setAttempt(attempt + 1); }}>Retry</button>}
      {course && course.lessons.length > 0 && <div className="layout">
        <nav className="course-outline" aria-label="Course lessons"><h2>Course outline</h2><ol>{course.lessons.map((item) =>
          <li key={item.id}><button aria-current={item.id === activeId}
            onClick={() => {
              setSource('');
              if (item.id === activeId) setSourceAttempt(sourceAttempt + 1);
              setSelected(item.id);
            }}>
            {course.completed.includes(item.id) ? '✓ ' : ''}{item.title}
          </button></li>
        )}</ol></nav>
        {lesson && <article id="current-lab">
          <h2>{lesson.title}</h2>
          <p>{lesson.objective}</p>
          <h3>1. Recall</h3>
          <p>{lesson.recallPrompt}</p>
          <h3>2. Study and practice</h3>
          {lesson.sourceUrl && <p><a href={lesson.sourceUrl} target="_blank" rel="noreferrer">Read the original chapter</a></p>}
          {(source || !lesson.sourceUrl) && <details key={lesson.id}><summary>Open lesson material</summary><pre><code>{source || 'Loading source…'}</code></pre></details>}
          <h3>3. Explain your result</h3>
          <p>Describe the output in your own words and explain one choice in the code that produced it.</p>
          <button id="completion" disabled={busy} onClick={() => void updateProgress()}>{done ? 'Undo completion' : 'Mark complete'}</button>
        </article>}
      </div>}
      <div id="spaced-practice">{lesson && course && <Practice key={lesson.id} lesson={lesson} titles={Object.fromEntries(course.lessons.map((item) => [item.id,item.title]))} sessionRevision={attempt} onReviewed={(id) => setCourse((current) => current && ({ ...current, dueReviews: current.dueReviews.filter((item) => item !== id) }))} onSelect={(id) => { setSource(''); setSelected(id); setSourceAttempt((current) => current + 1); }} />}</div>
      <div id="learning-record"><LearningAccount hasCourse={!!course?.lessons.length} onSessionChange={() => setAttempt((current) => current + 1)} /></div>
    </main>
  </>;
}
