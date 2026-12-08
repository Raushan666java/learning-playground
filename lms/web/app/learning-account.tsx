'use client';

import { useEffect, useState, type FormEvent } from 'react';

type Account = { email: string; role: 'learner' | 'instructor' };
type Question = { prompt: string; choices: string[] };
type Review = { id: string; evidence: string };
type Dashboard = {
  enrolled: boolean;
  bestScore: number | null;
  submission: { verdict: 'passed' | 'revise' | null; feedback: string | null } | null;
  certificate: { id: string } | null;
};

async function request<T>(path: string, method = 'GET', data?: object): Promise<T> {
  const response = await fetch((process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + '/api/' + path, {
    method, cache: 'no-store',
    ...(data && { headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) }),
  });
  const payload = await response.json();
  if (!response.ok) throw new Error(payload.error ?? 'Request failed.');
  return payload;
}

export function LearningAccount({ onSessionChange, courseTitle, hasCourse }: { onSessionChange: () => void; courseTitle?: string; hasCourse: boolean }) {
  const [account, setAccount] = useState<Account | null>();
  const [dashboard, setDashboard] = useState<Dashboard>();
  const [questions, setQuestions] = useState<Question[]>([]);
  const [answers, setAnswers] = useState<number[]>([]);
  const [reviews, setReviews] = useState<Review[]>([]);
  const [register, setRegister] = useState(false);
  const [message, setMessage] = useState('');
  const [busy, setBusy] = useState(false);

  async function refresh(user: Account) {
    const state = await request<Dashboard>('learning/dashboard');
    setDashboard(state);
    if (user.role === 'instructor') {
      setReviews((await request<{ items: Review[] }>('learning/reviews')).items);
    }
    if (state.enrolled) {
      setQuestions((await request<{ questions: Question[] }>('learning/quiz')).questions);
    }
  }

  useEffect(() => {
    request<{ account: Account | null }>('account').then(({ account: current }) => {
      setAccount(current);
      if (current) return refresh(current);
    }).catch(() => { setAccount(null); setMessage('Account service unavailable.'); });
  }, []);

  async function action(fn: () => Promise<void>) {
    if (busy) return;
    setBusy(true);
    setMessage('');
    try { await fn(); }
    catch (error) { setMessage(error instanceof Error ? error.message : 'Request failed.'); }
    finally { setBusy(false); }
  }

  function signIn(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    void action(async () => {
      const user = await request<Account>('account/' + (register ? 'register' : 'login'), 'POST', {
        email: data.get('email'), password: data.get('password'),
      });
      setAccount(user);
      onSessionChange();
      await refresh(user);
    });
  }

  function submitEvidence(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const data = new FormData(form);
    if (!account) return;
    const user = account;
    void action(async () => {
      await request('learning/submissions', 'POST', { evidence: data.get('evidence') });
      form.reset();
      await refresh(user);
      setMessage('Lab evidence submitted for review.');
    });
  }

  return <section className="account-panel" aria-label="Learner account">
    <h2>{account ? 'Your learning record' : 'Learner account'}</h2>
    {account === undefined && <p>Checking sign-in…</p>}
    {account === null && <form onSubmit={signIn}>
      <label>Email <input name="email" type="email" required autoComplete="email" /></label>
      <label>Password <input name="password" type="password" minLength={12} maxLength={128} required autoComplete={register ? 'new-password' : 'current-password'} /></label>
      <button disabled={busy}>{register ? 'Create account' : 'Sign in'}</button>
      <button disabled={busy} type="button" onClick={() => setRegister(!register)}>{register ? 'Use existing account' : 'Create an account'}</button>
    </form>}
    {account && <>
      <p>Signed in as {account.email}</p>
      <button disabled={busy} onClick={() => void action(async () => {
        await request('account/logout', 'POST');
        setAccount(null); setDashboard(undefined); setQuestions([]); setAnswers([]); setReviews([]);
        onSessionChange();
      })}>Sign out</button>
      {!dashboard && <button disabled={busy} onClick={() => void action(() => refresh(account))}>Load learning record</button>}
      {dashboard && !dashboard.enrolled && hasCourse && <button disabled={busy} onClick={() => void action(async () => {
        await request('learning/enroll', 'POST'); await refresh(account);
      })}>Enroll in AI Agent Engineering</button>}
      {dashboard?.enrolled && <>
        <details><summary>Knowledge check</summary>
          <p>Best score {dashboard.bestScore === null ? 'pending' : dashboard.bestScore + ' / ' + questions.length}</p>
          {questions.map((question, index) => <fieldset key={question.prompt}>
            <legend>{question.prompt}</legend>
            {question.choices.map((choice, option) => <label key={choice}>
              <input type="radio" name={'question-' + index} checked={answers[index] === option} onChange={() => {
                const next = [...answers]; next[index] = option; setAnswers(next);
              }} /> {choice}
            </label>)}
          </fieldset>)}
          <button disabled={busy || questions.length === 0 || questions.some((_, index) => answers[index] === undefined)} onClick={() => void action(async () => {
            const result = await request<{ score: number; total: number }>('learning/quiz', 'POST', { answers });
            await refresh(account); setMessage('Quiz score ' + result.score + ' / ' + result.total + '.');
          })}>Submit quiz</button>
        </details>
        <details><summary>Lab evidence and feedback</summary>
          <p>{dashboard.submission ? 'Latest submission: ' + (dashboard.submission.verdict ?? 'Awaiting review') : 'Submit a description of your lab output and what you verified.'}</p>
          {dashboard.submission?.feedback && <p>{dashboard.submission.feedback}</p>}
          <form onSubmit={submitEvidence}>
            <label>Evidence <textarea name="evidence" minLength={20} maxLength={4000} required rows={4} /></label>
            <button disabled={busy}>Submit evidence</button>
          </form>
        </details>
        {dashboard.certificate ? <a href={(process.env.NEXT_PUBLIC_LMS_BASE_PATH ?? '') + '/certificate?id=' + dashboard.certificate.id}>View completion certificate</a>
          : <button disabled={busy} onClick={() => void action(async () => {
            await request('learning/certificate', 'POST'); await refresh(account);
          })}>Claim completion certificate</button>}
      </>}
      {account.role === 'instructor' && <details><summary>Publish course updates</summary>
        <p>Changes apply to new enrollments. Existing learners retain their enrolled version.</p>
        <form onSubmit={(event) => {
          event.preventDefault();
          const data = new FormData(event.currentTarget);
          void action(async () => {
            let content;
            try { content = JSON.parse(String(data.get('content'))); }
            catch { throw new Error('Enter valid course JSON.'); }
            await request('learning/publish', 'POST', { title: data.get('title'), lessons: content.lessons, questions: content.questions });
            onSessionChange(); setMessage('Course version published.');
          });
        }}>
          <label>Course title <input name="title" required maxLength={120} defaultValue={courseTitle} /></label>
          <p>Use a JSON object with lessons and questions. Lesson fields are id, title, objective, recallPrompt, and source. Question fields are prompt, choices, and answer (zero-based).</p>
          <label>Course content <textarea name="content" required rows={10} /></label>
          <button disabled={busy}>Publish course version</button>
        </form>
      </details>}

      {account.role === 'instructor' && <details><summary>Instructor review queue ({reviews.length})</summary>
        <button disabled={busy} onClick={() => void action(() => refresh(account))}>Refresh queue</button>
        {reviews.map((review) => <form key={review.id} onSubmit={(event) => {
          event.preventDefault();
          const data = new FormData(event.currentTarget);
          void action(async () => {
            await request('learning/reviews/' + review.id, 'PUT', { verdict: data.get('verdict'), feedback: data.get('feedback') });
            await refresh(account);
            setMessage('Review saved.');
          });
        }}>
          <p className="evidence">{review.evidence}</p>
          <label>Verdict <select name="verdict"><option value="passed">Passed</option><option value="revise">Revise</option></select></label>
          <label>Feedback <textarea name="feedback" required maxLength={4000} rows={3} /></label>
          <button disabled={busy}>Save review</button>
        </form>)}
      </details>}
    </>}
    <p role="status">{message}</p>
  </section>;
}
