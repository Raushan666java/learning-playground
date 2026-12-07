import { useEffect, useState, type FormEvent } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

type Attempt = { id: number; score: number; possible: number; next_review: string };
type Dashboard = {
  lesson: { title: string; url: string; prompts: Record<string, number[]> };
  attempts: Attempt[];
};
type Result = Attempt & { feedback: { correct: boolean; explanation: string }[] };

async function loadDashboard(): Promise<Dashboard> {
  const response = await fetch('/api/dashboard');
  if (!response.ok) throw new Error('Could not load your study dashboard.');
  return response.json();
}

function App() {
  const [dashboard, setDashboard] = useState<Dashboard>();
  const [testing, setTesting] = useState(false);
  const [result, setResult] = useState<Result>();
  const [error, setError] = useState('');
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    loadDashboard().then(setDashboard).catch((err: Error) => setError(err.message));
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setError('');
    setSaving(true);
    try {
      const response = await fetch('/api/attempts', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          carry_a: Number(form.get('carry_a')),
          best_a: Number(form.get('best_a')),
          carry_b: Number(form.get('carry_b')),
          best_b: Number(form.get('best_b')),
          restarted_b: form.get('restarted_b') === 'yes',
        }),
      });
      if (!response.ok) throw new Error('Could not save the attempt. Check your answers or the API and try again.');
      const saved: Result = await response.json();
      setResult(saved);
      setTesting(false);
      setDashboard(current => current && {
        ...current,
        attempts: [saved, ...current.attempts].slice(0, 10),
      });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not save the attempt.');
    } finally {
      setSaving(false);
    }
  }

  return <main>
    <header><h1>Learning Playground</h1><p>Today’s lesson and practice history</p></header>
    {error && <p role="alert">{error}</p>}
    {!dashboard && !error && <p role="status">Loading your dashboard…</p>}
    {dashboard && <>
      <section aria-labelledby="lesson-title">
        <h2 id="lesson-title">{dashboard.lesson.title}</h2>
        <p><a href={dashboard.lesson.url} target="_blank" rel="noreferrer">Read the lesson</a>, then work through both traces without notes.</p>
        {!testing && <button onClick={() => { setResult(undefined); setTesting(true); }}>Start practice</button>}
        {testing && <form onSubmit={submit}>
          {Object.entries(dashboard.lesson.prompts).map(([label, values], index) => {
            const suffix = index === 0 ? 'a' : 'b';
            return <fieldset key={label}>
              <legend>{label} · [{values.join(', ')}]</legend>
              <label>Best sum ending at the last number<input name={`carry_${suffix}`} type="number" min={-10000} max={10000} required /></label>
              <label>Best sum seen anywhere<input name={`best_${suffix}`} type="number" min={-10000} max={10000} required /></label>
              {index === 1 && <label>Did you restart at the last number?
                <select name="restarted_b" defaultValue="" required><option value="" disabled>Choose one</option><option value="yes">Yes</option><option value="no">No</option></select>
              </label>}
            </fieldset>;
          })}
          <button disabled={saving}>{saving ? 'Saving…' : 'Submit answers'}</button>
        </form>}
        {result && <div role="status">
          <h3>Score {result.score} / {result.possible}</h3>
          <ul>{result.feedback.map(item => <li key={item.explanation}>
            <strong>{item.correct ? 'Correct' : 'Review'}</strong> · {item.explanation}
          </li>)}</ul>
        </div>}
      </section>
      <section aria-labelledby="progress-title">
        <h2 id="progress-title">Practice history</h2>
        {dashboard.attempts.length === 0 ? <p>Your first attempt will appear here.</p> :
          <table><thead><tr><th scope="col">Attempt</th><th scope="col">Score</th><th scope="col">Review due</th></tr></thead>
          <tbody>{dashboard.attempts.map(attempt => <tr key={attempt.id}><td>{attempt.id}</td><td>{attempt.score} / {attempt.possible}</td><td><time dateTime={attempt.next_review}>{attempt.next_review}</time></td></tr>)}</tbody></table>}
      </section>
    </>}
  </main>;
}

createRoot(document.getElementById('app')!).render(<App />);
