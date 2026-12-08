'use client';

import { useEffect, useState, type FormEvent } from 'react';

type Lesson = { id: string; title: string; objective: string; recallPrompt: string; source: string; sourceUrl?: string };
type Question = { prompt: string; choices: string[]; answer: number };
export type CourseDraft = { title: string; lessons: Lesson[]; questions: Question[] };

type JourneyPage = { group: string; title: string; url: string };

const emptyDraft: CourseDraft = { title: '', lessons: [], questions: [] };

type Props = {
  load: () => Promise<{ draft: CourseDraft | null }>;
  save: (draft: CourseDraft) => Promise<void>;
  publish: (draft: CourseDraft) => Promise<void>;
};

export function CourseEditor({ load, save, publish }: Props) {
  const [draft, setDraft] = useState<CourseDraft>(emptyDraft);
  const [ready, setReady] = useState(false);
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState('');
  const [library, setLibrary] = useState<JourneyPage[]>([]);
  const [group, setGroup] = useState('');
  const [filter, setFilter] = useState('');
  const groups = [...new Set(library.map((page) => page.group))].sort();
  const matchingPages = library.filter((page) => (!group || page.group === group) &&
    (!filter.trim() || page.title.toLowerCase().includes(filter.trim().toLowerCase())));

  async function loadLibrary() {
    try {
      setLibrary((await import('./journey-library.json')).default);
    } catch {
      setStatus('Could not load the content library.');
    }
  }

  function addFromLibrary(pages: JourneyPage[]) {
    setDraft((current) => {
      const linked = new Set(current.lessons.map((lesson) => lesson.sourceUrl));
      const added = pages.filter((page) => !linked.has(page.url)).map((page) => ({
        id: crypto.randomUUID(),
        title: page.title.slice(0, 120),
        objective: '',
        recallPrompt: '',
        source: '',
        sourceUrl: page.url,
      }));
      return { ...current, lessons: [...current.lessons, ...added] };
    });
  }

  useEffect(() => {
    let active = true;
    load().then(({ draft: saved }) => {
      if (!active) return;
      setDraft(saved ?? emptyDraft);
      setReady(true);
    }).catch((error: unknown) => {
      if (active) setStatus(error instanceof Error ? error.message : 'Could not load the course editor.');
    });
    return () => { active = false; };
  }, [load]);

  function editLesson(id: string, field: Exclude<keyof Lesson, 'id'>, value: string) {
    setDraft((current) => ({ ...current, lessons: current.lessons.map((item) => item.id === id ? { ...item, [field]: value } : item) }));
  }

  function editQuestion(index: number, question: Question) {
    setDraft((current) => ({ ...current, questions: current.questions.map((item, key) => key === index ? question : item) }));
  }

  async function run(operation: (value: CourseDraft) => Promise<void>, success: string) {
    if (busy) return;
    setBusy(true);
    setStatus('');
    try {
      await operation(draft);
      setStatus(success);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : 'Could not save changes.');
    } finally {
      setBusy(false);
    }
  }

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    void run(publish, 'Course published.');
  }

  return <section aria-label="Course editor">
    <p role="status">{status || (!ready && 'Loading editor…')}</p>
    {ready && <form onSubmit={submit}>
      <fieldset disabled={busy}>
        <legend>Course details</legend>
        <label>Course title <input required maxLength={120} value={draft.title} onChange={(event) => setDraft({ ...draft, title: event.target.value })} /></label>
      </fieldset>
      <fieldset disabled={busy}>
        <legend>AI Engineering Journey library</legend>
        {library.length === 0 ? <button type="button" onClick={() => void loadLibrary()}>Browse published chapters</button> : <>
          <label>Topic <select value={group} onChange={(event) => setGroup(event.target.value)}>
            <option value="">All topics</option>
            {groups.map((topic) => <option key={topic} value={topic}>{topic.replaceAll('-', ' ')}</option>)}
          </select></label>
          <label>Search chapter titles <input type="search" value={filter} onChange={(event) => setFilter(event.target.value)} /></label>
          {!group && !filter.trim() ? <p>Choose a topic or search for a chapter.</p> : <>
            <p>{matchingPages.length} chapters found.</p>
            {group && matchingPages.length > 1 && <button type="button" onClick={() => addFromLibrary(matchingPages)}>Add all matching chapters</button>}
            <ul>{matchingPages.map((page) => <li key={page.url}>
              <a href={page.url} target="_blank" rel="noreferrer">{page.title}</a>
              {' '}<button type="button" disabled={draft.lessons.some((lesson) => lesson.sourceUrl === page.url)}
                onClick={() => addFromLibrary([page])}>Add to course</button>
            </li>)}</ul>
          </>}
        </>}
      </fieldset>
      <fieldset disabled={busy}>
        <legend>Lessons</legend>
        {draft.lessons.map((lesson, index) => <fieldset key={lesson.id}>
          <legend>Lesson {index + 1}</legend>
          <label>Title <input required maxLength={120} value={lesson.title} onChange={(event) => editLesson(lesson.id, 'title', event.target.value)} /></label>
          <label>Learning objective <textarea required maxLength={500} value={lesson.objective} onChange={(event) => editLesson(lesson.id, 'objective', event.target.value)} /></label>
          <label>Recall question <textarea required maxLength={500} value={lesson.recallPrompt} onChange={(event) => editLesson(lesson.id, 'recallPrompt', event.target.value)} /></label>
          <label>Lesson material <textarea required={!lesson.sourceUrl} maxLength={8000} rows={6} value={lesson.source} onChange={(event) => editLesson(lesson.id, 'source', event.target.value)} /></label>
          {lesson.sourceUrl && <a href={lesson.sourceUrl} target="_blank" rel="noreferrer">Open linked chapter</a>}
          <button type="button" onClick={() => setDraft({ ...draft, lessons: draft.lessons.filter((item) => item.id !== lesson.id) })}>Remove lesson {index + 1}</button>
        </fieldset>)}
        <button type="button" onClick={() => setDraft({ ...draft, lessons: [...draft.lessons, { id: crypto.randomUUID(), title: '', objective: '', recallPrompt: '', source: '' }] })}>Add lesson</button>
      </fieldset>
      <fieldset disabled={busy}>
        <legend>Quiz</legend>
        {draft.questions.map((question, index) => <fieldset key={index}>
          <legend>Question {index + 1}</legend>
          <label>Question <textarea required maxLength={500} value={question.prompt} onChange={(event) => editQuestion(index, { ...question, prompt: event.target.value })} /></label>
          {question.choices.map((choice, choiceIndex) => <div className="quiz-choice" key={choiceIndex}>
            <label>Option {choiceIndex + 1} <input required maxLength={300} value={choice} onChange={(event) => editQuestion(index, { ...question, choices: question.choices.map((value, key) => key === choiceIndex ? event.target.value : value) })} /></label>
            <label><input type="radio" name={'answer-' + index} checked={question.answer === choiceIndex} onChange={() => editQuestion(index, { ...question, answer: choiceIndex })} /> Correct answer</label>
            <button type="button" disabled={question.choices.length <= 2 || busy} onClick={() => editQuestion(index, {
              ...question,
              choices: question.choices.filter((_, key) => key !== choiceIndex),
              answer: question.answer === choiceIndex ? 0 : question.answer - Number(question.answer > choiceIndex),
            })}>Remove option {choiceIndex + 1}</button>
          </div>)}
          <button type="button" onClick={() => editQuestion(index, { ...question, choices: [...question.choices, ''] })}>Add option</button>
          <button type="button" onClick={() => setDraft({ ...draft, questions: draft.questions.filter((_, key) => key !== index) })}>Remove question {index + 1}</button>
        </fieldset>)}
        <button type="button" onClick={() => setDraft({ ...draft, questions: [...draft.questions, { prompt: '', choices: ['', ''], answer: 0 }] })}>Add quiz question</button>
      </fieldset>
      <div className="course-editor-actions">
        <button type="button" disabled={busy} onClick={() => void run(save, 'Draft saved.')}>Save draft</button>
        <button disabled={busy || !draft.lessons.length || !draft.questions.length}>Publish course version</button>
      </div>
    </form>}
  </section>;
}
