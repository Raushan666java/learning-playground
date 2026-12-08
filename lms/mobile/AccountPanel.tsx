import { useCallback, useEffect, useState } from 'react';
import { Button, StyleSheet, Text, TextInput, View } from 'react-native';

type Dashboard = {
  enrolled: boolean;
  bestScore: number | null;
  submission: { verdict: string | null; feedback: string | null } | null;
  certificate: { id: string } | null;
};
type Question = { prompt: string; choices: string[] };

export default function AccountPanel({ origin, token, onSession }: {
  origin: string;
  token: string;
  onSession: (value?: string) => Promise<void>;
}) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [message, setMessage] = useState('');
  const [busy, setBusy] = useState(false);
  const [dashboard, setDashboard] = useState<Dashboard>();
  const [questions, setQuestions] = useState<Question[]>([]);
  const [answers, setAnswers] = useState<number[]>([]);
  const [evidence, setEvidence] = useState('');
  const signedIn = token.length === 64;

  const api = useCallback(async <T,>(path: string, method = 'GET', data?: object): Promise<T> => {
    const response = await fetch(origin + '/api/' + path, {
      method,
      headers: { Authorization: 'Bearer ' + token, ...(data && { 'Content-Type': 'application/json' }) },
      ...(data && { body: JSON.stringify(data) }),
    });
    const payload = await response.json();
    if (!response.ok) throw new Error(payload.error ?? 'Request failed.');
    return payload;
  }, [origin, token]);

  const refresh = useCallback(async () => {
    const state = await api<Dashboard>('learning/dashboard');
    setDashboard(state);
    if (state.enrolled) setQuestions((await api<{ questions: Question[] }>('learning/quiz')).questions);
  }, [api]);

  useEffect(() => {
    if (!signedIn) return;
    const timer = setTimeout(() => {
      void refresh().catch((error: Error) => setMessage(error.message));
    }, 0);
    return () => clearTimeout(timer);
  }, [refresh, signedIn]);

  async function action(fn: () => Promise<void>) {
    if (busy) return;
    setBusy(true);
    setMessage('');
    try { await fn(); }
    catch (error) { setMessage(error instanceof Error ? error.message : 'Request failed.'); }
    finally { setBusy(false); }
  }

  function signIn(route: 'login' | 'register') {
    void action(async () => {
      const session = await api<{ token: string }>('account/' + route, 'POST', { email, password, client: 'mobile' });
      setPassword('');
      await onSession(session.token);
    });
  }

  return <View style={styles.card}>
    <Text accessibilityRole="header" style={styles.heading}>{signedIn ? 'Your learning record' : 'Learner account'}</Text>
    {!signedIn && <>
      <TextInput style={styles.input} accessibilityLabel="Email" placeholder="Email" value={email} onChangeText={setEmail} autoCapitalize="none" keyboardType="email-address" />
      <TextInput style={styles.input} accessibilityLabel="Password" placeholder="Password" value={password} onChangeText={setPassword} secureTextEntry />
      <Button disabled={busy} title="Sign in" onPress={() => signIn('login')} />
      <Button disabled={busy} title="Create account" onPress={() => signIn('register')} />
    </>}
    {signedIn && <>
      <Button disabled={busy} title="Sign out" onPress={() => void action(async () => {
        await api('account/logout', 'POST'); await onSession();
      })} />
      {!dashboard && <Button disabled={busy} title="Load learning record" onPress={() => void action(refresh)} />}
      {dashboard && !dashboard.enrolled && <Button disabled={busy} title="Enroll in AI Agent Engineering" onPress={() => void action(async () => {
        await api('learning/enroll', 'POST'); await refresh();
      })} />}
      {dashboard?.enrolled && <>
        <Text accessibilityRole="header" style={styles.heading}>Knowledge check</Text>
        <Text style={styles.text}>Best score {dashboard.bestScore === null ? 'pending' : dashboard.bestScore + ' / ' + questions.length}</Text>
        {questions.map(({ prompt, choices }, index) => <View key={prompt} style={styles.card}>
          <Text style={styles.text}>{prompt}</Text>
          {choices.map((choice, option) => <Button key={choice} title={(answers[index] === option ? '✓ ' : '') + choice} onPress={() => {
            const next = [...answers]; next[index] = option; setAnswers(next);
          }} />)}
        </View>)}
        <Button disabled={busy || questions.length === 0 || questions.some((_, index) => answers[index] === undefined)} title="Submit quiz" onPress={() => void action(async () => {
          const result = await api<{ score: number; total: number }>('learning/quiz', 'POST', { answers });
          await refresh(); setMessage('Quiz score ' + result.score + ' / ' + result.total + '.');
        })} />
        <Text accessibilityRole="header" style={styles.heading}>Lab evidence</Text>
        {dashboard.submission && <Text style={styles.text}>{dashboard.submission.verdict ?? 'Awaiting review'}{dashboard.submission.feedback ? ' · ' + dashboard.submission.feedback : ''}</Text>}
        <TextInput accessibilityLabel="Lab evidence" style={styles.input} multiline maxLength={4000} placeholder="Describe the lab output you verified" value={evidence} onChangeText={setEvidence} />
        <Button disabled={busy || evidence.trim().length < 20} title="Submit evidence" onPress={() => void action(async () => {
          await api('learning/submissions', 'POST', { evidence });
          setEvidence(''); await refresh(); setMessage('Evidence submitted for review.');
        })} />
        {dashboard.certificate ? <Text selectable style={styles.text}>Certificate ID {dashboard.certificate.id}</Text>
          : <Button disabled={busy} title="Claim completion certificate" onPress={() => void action(async () => {
            await api('learning/certificate', 'POST'); await refresh();
          })} />}
      </>}
    </>}
    {!!message && <Text accessibilityLiveRegion="polite" style={styles.text}>{message}</Text>}
  </View>;
}

const styles = StyleSheet.create({
  card: { gap: 10, padding: 12, backgroundColor: '#20392b', borderRadius: 12 },
  heading: { color: '#f4faf3', fontSize: 20, fontWeight: '700' },
  text: { color: '#f4faf3', fontSize: 16 },
  input: { backgroundColor: '#f4faf3', color: '#102219', borderRadius: 6, padding: 10 },
});
