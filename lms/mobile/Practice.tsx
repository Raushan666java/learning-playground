import { useCallback, useEffect, useState } from 'react';
import { Button, Text, TextInput, View } from 'react-native';

type Review = { lesson_id: string; due: number; due_at: string };

export default function Practice({ origin, token, lesson, titles, onSelect, onReviewed }: {
  origin: string;
  token?: string;
  lesson: { id: string; recallPrompt: string };
  titles: Record<string, string>;
  onSelect: (id: string) => void;
  onReviewed: (id: string) => void;
}) {
  const [items, setItems] = useState<Review[]>([]);
  const [reflection, setReflection] = useState('');
  const [message, setMessage] = useState('');
  const [busy, setBusy] = useState(false);
  const headers = { Authorization: 'Bearer ' + token };

  const refresh = useCallback(async () => {
    if (token?.length !== 64) return;
    const response = await fetch(origin + '/api/learning/review-practice', { headers: { Authorization: 'Bearer ' + token } });
    if (response.ok) setItems((await response.json()).items);
  }, [origin, token]);

  useEffect(() => {
    const timer = setTimeout(() => { void refresh().catch(() => {}); }, 0);
    return () => clearTimeout(timer);
  }, [refresh]);

  async function save(rating: 'recalled' | 'practice') {
    if (busy) return;
    setBusy(true);
    setMessage('');
    try {
      const response = await fetch(origin + '/api/learning/review-practice/' + lesson.id, {
        method: 'POST', headers: { ...headers, 'Content-Type': 'application/json' },
        body: JSON.stringify({ reflection, rating }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error);
      onReviewed(lesson.id);
      setReflection('');
      setMessage('Next review in ' + data.days + (data.days === 1 ? ' day.' : ' days.'));
      await refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : 'Review could not be scheduled.');
    } finally { setBusy(false); }
  }

  return <View style={{ gap: 10 }}>
    <Text accessibilityRole="header" style={{ color: '#f4faf3', fontWeight: '700', fontSize: 20 }}>Recall and review</Text>
    <Text style={{ color: '#f4faf3' }}>{lesson.recallPrompt}</Text>
    {items.map((item) => <Button key={item.lesson_id}
      title={(titles[item.lesson_id] ?? item.lesson_id) + (item.due ? ' Â· Due now' : ' Â· ' + new Date(item.due_at).toLocaleDateString())}
      onPress={() => onSelect(item.lesson_id)} />)}
    {token?.length === 64 ? <>
      <TextInput multiline maxLength={2000} accessibilityLabel="Your explanation" placeholder="Explain it from memory" value={reflection}
        onChangeText={setReflection} style={{ color: '#102219', backgroundColor: '#f4faf3', borderRadius: 6, padding: 10 }} />
      <Button disabled={busy || reflection.trim().length < 10} title="Recalled without help" onPress={() => void save('recalled')} />
      <Button disabled={busy || reflection.trim().length < 10} title="Needs more practice" onPress={() => void save('practice')} />
    </> : <Text style={{ color: '#f4faf3' }}>Sign in and enroll to schedule reviews.</Text>}
    {!!message && <Text accessibilityLiveRegion="polite" style={{ color: '#f4faf3' }}>{message}</Text>}
  </View>;
}
