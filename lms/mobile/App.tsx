import { useCallback, useEffect, useRef, useState, type ComponentRef } from 'react';
import { ActivityIndicator, Button, Linking, SafeAreaView, ScrollView, StyleSheet, Text, View } from 'react-native';
import * as SecureStore from 'expo-secure-store';
import AccountPanel from './AccountPanel';
import Practice from './Practice';

type Lesson = { id: string; title: string; objective: string; recallPrompt: string; sourceUrl?: string };
type Course = { title: string; lessons: Lesson[]; completed: string[]; dueReviews: string[]; resume: string | null };

const origin = (process.env.EXPO_PUBLIC_LMS_URL ?? '').replace(/\/$/, '');
const storageKey = 'lms.learner';

async function request<T>(path: string, method = 'GET', token?: string): Promise<T> {
  const response = await fetch(origin + path, {
    method,
    headers: token ? { Authorization: 'Bearer ' + token } : undefined,
  });
  if (!response.ok) throw new Error('LMS request failed');
  return response.json();
}

export default function App() {
  const scrollView = useRef<ComponentRef<typeof ScrollView>>(null);
  const labOffset = useRef(0);
  const reviewOffset = useRef(0);
  const [course, setCourse] = useState<Course>();
  const [selected, setSelected] = useState<string>();
  const [material, setMaterial] = useState<{ id: string; text: string }>();
  const [token, setToken] = useState<string>();
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');
  const lesson = course?.lessons.find(({ id }) => id === selected);
  const resumeLesson = course?.lessons.find(({ id }) => id === course.resume);
  const dueLessons = course?.lessons.filter(({ id }) => course.dueReviews.includes(id)) ?? [];
  const complete = lesson && course?.completed.includes(lesson.id);

  const load = useCallback(async () => {
    if (!origin) {
      setMessage('Set EXPO_PUBLIC_LMS_URL to the address of your LMS server.');
      return;
    }
    setBusy(true);
    setMessage('');
    try {
      let value = await SecureStore.getItemAsync(storageKey);
      if (!value) {
        value = (await request<{ token: string }>('/api/device-session', 'POST')).token;
        await SecureStore.setItemAsync(storageKey, value);
      }
      const next = await request<Course>('/api/course', 'GET', value);
      setToken(value);
      setCourse(next);
      setSelected(next.lessons.find(({ id }) => !next.completed.includes(id))?.id ?? next.lessons[0]?.id);
    } catch {
      setMessage('Could not load the course. Check the server address and try again.');
    } finally {
      setBusy(false);
    }
  }, []);

  useEffect(() => {
    const timer = setTimeout(() => void load(), 0);
    return () => clearTimeout(timer);
  }, [load]);

  const lessonId = lesson?.id;
  useEffect(() => {
    if (!lessonId || !token) return;
    let current = true;
    request<{ source: string }>('/api/lessons/' + lessonId + '/source', 'GET', token)
      .then(({ source }) => { if (current) setMaterial({ id: lessonId, text: source }); })
      .catch(() => { if (current) setMaterial({ id: lessonId, text: 'Lesson material unavailable.' }); });
    return () => { current = false; };
  }, [lessonId, token]);

  async function changeSession(value?: string) {
    if (value) await SecureStore.setItemAsync(storageKey, value);
    else await SecureStore.deleteItemAsync(storageKey);
    await load();
  }

  async function updateProgress() {
    if (!lesson || !token || busy) return;
    setBusy(true);
    setMessage('');
    try {
      setCourse(await request<Course>(
        '/api/lessons/' + lesson.id + '/completion',
        complete ? 'DELETE' : 'PUT',
        token,
      ));
      setMessage('Progress saved.');
    } catch {
      setMessage('Could not save progress. Try again.');
    } finally {
      setBusy(false);
    }
  }

  function openLesson(id: string, review = false) {
    setSelected(id);
    scrollView.current?.scrollTo({ y: review ? reviewOffset.current : labOffset.current, animated: true });
  }

  return (
    <SafeAreaView style={styles.screen}>
      <ScrollView ref={scrollView} contentContainerStyle={styles.content}>
        <Text style={styles.brand}>Learning Playground</Text>
        <Text accessibilityRole="header" style={styles.title}>{course?.title ?? 'Your courses'}</Text>
        {busy && <ActivityIndicator accessibilityLabel="Loading" />}
        {!!message && <Text accessibilityLiveRegion="polite" style={styles.copy}>{message}</Text>}
        {!course && !busy && <Button title="Retry" onPress={() => void load()} />}
        {course?.lessons.length === 0 && <Text style={styles.copy}>No courses published yet.</Text>}
        {course && course.lessons.length > 0 && <View style={styles.card}>
          <Text accessibilityRole="header" style={styles.heading}>Continue learning</Text>
          <Text style={styles.copy}>{course.completed.length} of {course.lessons.length} labs completed</Text>
          {resumeLesson && <Button title={'Resume ' + resumeLesson.title} onPress={() => openLesson(resumeLesson.id)} />}
          <Text accessibilityRole="header" style={styles.heading}>Due for review</Text>
          {dueLessons.length ? dueLessons.map((item) =>
            <Button key={item.id} title={'Review ' + item.title} onPress={() => openLesson(item.id, true)} />)
            : <Text style={styles.copy}>No reviews due.</Text>}
        </View>}
        {lesson && <View style={styles.card} onLayout={(event) => { labOffset.current = event.nativeEvent.layout.y; }}>
          <Text accessibilityRole="header" style={styles.heading}>{lesson.title}</Text>
          <Text style={styles.copy}>{lesson.objective}</Text>
          <Text style={styles.copy}>Recall before running the lab. {lesson.recallPrompt}</Text>
          {lesson.sourceUrl && <Button title="Read the original chapter" onPress={() => {
            const url = lesson.sourceUrl;
            if (url) void Linking.openURL(url).catch(() => setMessage('Could not open this chapter.'));
          }} />}
          {(material?.text || !lesson.sourceUrl) && <Text selectable style={styles.copy}>{material?.id === lesson.id ? material.text : 'Loading lesson material...'}</Text>}
          <Button disabled={busy} title={complete ? 'Undo completion' : 'Mark complete'} onPress={() => void updateProgress()} />
        </View>}
        {course?.lessons.map(({ id, title }) => (
          <Button key={id} title={(course.completed.includes(id) ? 'Ã¢Å“â€œ ' : '') + title} onPress={() => openLesson(id)} />
        ))}
        {lesson && course && <View onLayout={(event) => { reviewOffset.current = event.nativeEvent.layout.y; }}><Practice key={lesson.id + token} origin={origin} token={token} lesson={lesson} titles={Object.fromEntries(course.lessons.map((item) => [item.id,item.title]))} onSelect={(id) => openLesson(id, true)} onReviewed={(id) => setCourse((current) => current && ({ ...current, dueReviews: current.dueReviews.filter((item) => item !== id) }))} /></View>}
        {token && <AccountPanel key={token} origin={origin} token={token} onSession={changeSession} />}
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, backgroundColor: '#102219' },
  content: { padding: 24, paddingTop: 48, gap: 14 },
  brand: { color: '#a9eb9d', fontSize: 16, fontWeight: '700' },
  title: { color: '#f4faf3', fontSize: 32, fontWeight: '800' },
  heading: { color: '#f4faf3', fontSize: 22, fontWeight: '700' },
  copy: { color: '#deeddf', fontSize: 16 },
  card: { gap: 12, padding: 16, backgroundColor: '#20392b', borderRadius: 16 },
  command: { color: '#a9eb9d', fontSize: 15 },
});
