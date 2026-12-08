'use client';

import { useEffect, useState, type FormEvent } from 'react';

type Review = { lesson_id: string; due: number; due_at: string };

export default function Practice({ lesson, titles, onSelect, onReviewed, sessionRevision }: {
  lesson: { id: string; recallPrompt: string };
  titles: Record<string, string>;
  onSelect: (id: string) => void;
  onReviewed: (id: string) => void;
  sessionRevision: number;
}) {
  const [items, setItems] = useState<Review[]>([]);
  const [message, setMessage] = useState('');
  const [busy, setBusy] = useState(false);

  async function load(signal?: AbortSignal) {
    const response = await fetch((process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + '/api/learning/review-practice', { cache: 'no-store', signal });
    if (!signal?.aborted) setItems(response.ok ? (await response.json()).items : []);
  }

  useEffect(() => {
    const controller = new AbortController();
    void load(controller.signal).catch(() => {});
    return () => controller.abort();
  }, [sessionRevision]);

  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const data = new FormData(form);
    setBusy(true);
    setMessage('');
    try {
      const response = await fetch((process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + '/api/learning/review-practice/' + lesson.id, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ reflection: data.get('reflection'), rating: data.get('rating') }),
      });
      const result = await response.json();
      if (!response.ok) throw new Error(result.error);
      onReviewed(lesson.id);
      await load();
      setMessage('Next review in ' + result.days + (result.days === 1 ? ' day.' : ' days.'));
      form.reset();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : 'Review could not be scheduled.');
    } finally { setBusy(false); }
  }

  return <section className="account-panel" aria-label="Spaced practice">
    <h2>Recall and review</h2>
    <p>Close the source, then explain the idea in your own words. Check the lab afterward and rate what you remembered.</p>
    <p><strong>{lesson.recallPrompt}</strong></p>
    <ul>
      {items.map((item) => <li key={item.lesson_id}>
        <button onClick={() => onSelect(item.lesson_id)}>{titles[item.lesson_id] ?? item.lesson_id}</button>
        {' '}{item.due ? 'Due now' : 'Scheduled for ' + new Date(item.due_at).toLocaleDateString()}
      </li>)}
    </ul>
    <form key={lesson.id} onSubmit={save}>
      <label>Your explanation <textarea name="reflection" required minLength={10} maxLength={2000} rows={3} /></label>
      <label>Recall rating <select name="rating"><option value="recalled">Recalled without help</option><option value="practice">Needs more practice</option></select></label>
      <button disabled={busy}>Schedule my next review</button>
    </form>
    <p role="status">{message}</p>
  </section>;
}
