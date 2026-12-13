import { useEffect, useState } from 'react';
import { ActivityIndicator, Linking, Platform, Pressable, ScrollView, StyleSheet, Text, TextInput, View } from 'react-native';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { canReview, createStudyClient, displayDate, nextLesson, type Assessment, type Dashboard, type Lesson, type Mode, type Preparation, type Result } from '@learning/study';

const developmentOrigin = Platform.OS === 'android' ? 'http://10.0.2.2:8000' : 'http://127.0.0.1:8000';
const origin = process.env.EXPO_PUBLIC_LEARNING_API_ORIGIN || (__DEV__ ? developmentOrigin : '');
const client = createStudyClient(origin);
const tabs = ['Today', 'Path', 'Progress'] as const;
type Tab = typeof tabs[number];
const lessonFields = [
  ['lessonTitle', 'Lesson title'], ['objective', 'What will you learn?'], ['link', 'Study link (optional)'],
  ['practiceQuestion', 'Practice question'], ['practiceAnswer', 'Expected practice answer'],
  ['reviewQuestion', 'Different retest question'], ['reviewAnswer', 'Expected retest answer'],
] as const;

function Action({ label, onPress, disabled, quiet }: {
  label: string; onPress: () => void; disabled?: boolean; quiet?: boolean;
}) {
  return <Pressable accessibilityRole="button" disabled={disabled} onPress={onPress}
    style={[styles.button, quiet && styles.quietButton, disabled && styles.disabled]}>
    <Text style={[styles.buttonLabel, quiet && styles.quietLabel]}>{label}</Text>
  </Pressable>;
}

function StudyApp() {
  const [tab, setTab] = useState<Tab>('Today');
  const [preparations, setPreparations] = useState<Preparation[]>([]);
  const [selectedId, setSelectedId] = useState('starter');
  const [picker, setPicker] = useState(false);
  const [editor, setEditor] = useState<'new' | 'lesson'>();
  const [reading, setReading] = useState<Lesson>();
  const [draft, setDraft] = useState<Record<string, string>>({});
  const [data, setData] = useState<Dashboard>();
  const [assessment, setAssessment] = useState<Assessment>();
  const [result, setResult] = useState<Result>();
  const [answers, setAnswers] = useState<string[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  function refresh(id = selectedId) {
    setError('');
    if (!origin) {
      setError('The app build needs an HTTPS learning API address.');
      return;
    }
    return client.dashboard(id).then(setData).catch((err: Error) => setError(err.message));
  }

  useEffect(() => {
    void refresh('starter');
    if (origin) void client.preparations().then(setPreparations).catch((err: Error) => setError(err.message));
  }, []);

  async function choosePreparation(id: string) {
    setBusy(true);
    setError('');
    try {
      setData(await client.dashboard(id));
      setSelectedId(id);
      setAssessment(undefined);
      setReading(undefined);
      setResult(undefined);
      setEditor(undefined);
      setPicker(false);
      setTab('Today');
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function savePreparation() {
    if (!editor || busy) return;
    const field = (name: string) => (draft[name] ?? '').trim();
    const lesson = {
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
      } else await client.addLesson(id, lesson);
      setSelectedId(id);
      setEditor(undefined);
      setPicker(false);
      setTab('Path');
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
      setAnswers(content.questions.map(() => ''));
      setResult(undefined);
      setAssessment({ lesson, mode, ...content });
      setReading(undefined);
      setTab('Today');
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function submit() {
    if (!assessment || busy) return;
    const values = answers.map(value => value.trim());
    const numbers = values.map(Number);
    if (assessment.answer_kind === 'number' && (values.some(value => !/^-?\d+$/.test(value)) ||
        numbers.some(number => !Number.isSafeInteger(number) || Math.abs(number) > 10000))) {
      setError('Enter a whole number from −10,000 to 10,000 in each field.');
      return;
    }
    if (values.some(value => !value)) { setError('Answer every question before submitting.'); return; }
    setBusy(true);
    setError('');
    try {
      setResult(await client.submit(assessment.lesson.id, assessment.mode, assessment.answer_kind === 'number' ? numbers : values));
      setAssessment(undefined);
      await refresh();
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  function openLesson(lesson: Lesson) {
    if (lesson.reading) {
      setAssessment(undefined); setResult(undefined); setReading(lesson); setTab('Today');
    } else if (lesson.link) {
      void Linking.openURL(lesson.link).catch(() => setError('Could not open the lesson on this device.'));
    }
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

  function openEditor(mode: 'new' | 'lesson') {
    setDraft({}); setEditor(mode); setAssessment(undefined); setResult(undefined); setError('');
  }

  const next = data && nextLesson(data.lessons);
  const review = next && canReview(next);

  return <SafeAreaView style={styles.safe}>
    <ScrollView contentContainerStyle={styles.content} keyboardShouldPersistTaps="handled"
      keyboardDismissMode="on-drag">
      <Text style={styles.overline}>LEARNING PLAYGROUND</Text>
      <Text accessibilityRole="header" style={styles.title}>{tab === 'Today' ? 'Study dashboard' : tab === 'Path' ? 'Learning path' : 'Progress report'}</Text>
      <Action quiet label={`Preparation: ${preparations.find(plan => plan.id === selectedId)?.title ?? 'AI backend interview prep'}`} disabled={busy} onPress={() => setPicker(!picker)} />
      {picker && <View style={styles.card}>
        {preparations.map(plan => <Action key={plan.id} quiet label={plan.title} disabled={busy} onPress={() => void choosePreparation(plan.id)} />)}
        <Action label="New preparation" disabled={busy} onPress={() => openEditor('new')} />
        {preparations.find(plan => plan.id === selectedId)?.editable && <Action label="Add lesson" quiet disabled={busy} onPress={() => openEditor('lesson')} />}
      </View>}
      {error !== '' && <View style={styles.errorBox}>
        <Text accessibilityRole="alert" style={styles.error}>{error}</Text>
        {!data && <Action label="Retry" onPress={() => void refresh()} quiet />}
      </View>}
      {!data && !error && <ActivityIndicator accessibilityLabel="Loading dashboard" color="#126450" />}
      {editor && <View style={styles.card}>
        <Text accessibilityRole="header" style={styles.subtitle}>{editor === 'new' ? 'New preparation' : 'Add lesson'}</Text>
        {(editor === 'new' ? [['planTitle', 'Preparation name'], ...lessonFields] : lessonFields).map(([key, label]) => <View key={key}>
          <Text style={styles.body}>{label}</Text><TextInput accessibilityLabel={label} style={styles.input} value={draft[key] ?? ''}
            autoCapitalize={key === 'link' ? 'none' : 'sentences'} editable={!busy} maxLength={key === 'link' ? 2083 : 500}
            onChangeText={value => setDraft(current => ({ ...current, [key]: value }))} />
        </View>)}
        <Action label={busy ? 'Saving…' : 'Save'} disabled={busy} onPress={() => void savePreparation()} />
        <Action label="Cancel" quiet disabled={busy} onPress={() => setEditor(undefined)} />
      </View>}
      {data && !editor && tab === 'Today' && !assessment && !result && !reading && <View style={styles.hero}>
        <Text style={styles.heroLabel}>{review ? 'REVIEW DUE' : 'NEXT STUDY SESSION'}</Text>
        <Text accessibilityRole="header" style={styles.heroTitle}>{next?.title ?? 'You’re up to date'}</Text>
        <Text style={styles.heroCopy}>{next?.objective ?? 'See upcoming review dates in your learning path.'}</Text>
        {next ? <>
          {next.link && <Action label="Study lesson" quiet onPress={() => openLesson(next)} />}
          <Action label={review ? 'Take due retest' : next.reading && !next.studied ? 'Open lesson' : 'Start practice'} disabled={busy} onPress={() => {
            if (!review && next.reading && !next.studied) openLesson(next);
            else void start(next, review ? 'review' : 'practice');
          }} />
        </> : <Action label="View learning path" quiet onPress={() => setTab('Path')} />}
      </View>}
      {!editor && tab === 'Today' && reading && <View style={styles.card}>
        <Text style={styles.overline}>{reading.track}</Text>
        <Text accessibilityRole="header" style={styles.subtitle}>{reading.title}</Text>
        <Text style={styles.body}>{reading.objective}</Text>
        <Text style={styles.historyTitle}>Study</Text><Text style={styles.body}>{reading.reading}</Text>
        <Text style={styles.historyTitle}>Hands-on lab</Text><Text style={styles.body}>{reading.lab}</Text>
        <Action label="Mark studied and take test" disabled={busy} onPress={() => void finishReading(reading)} />
        <Action label="Back" quiet disabled={busy} onPress={() => setReading(undefined)} />
      </View>}
      {tab === 'Today' && assessment && <View style={styles.card}>
        <Text accessibilityRole="header" style={styles.subtitle}>{assessment.lesson.title}</Text>
        <Text style={styles.muted}>{assessment.mode === 'review' ? 'Delayed retest' : 'Practice'}</Text>
        {assessment.questions.map((question, index) => <View key={question}>
          <Text style={styles.body}>{question}</Text>
          <TextInput accessibilityLabel={question} style={styles.input} value={answers[index] ?? ''}
            keyboardType={assessment.answer_kind === 'number' && Platform.OS === 'ios' ? 'numbers-and-punctuation' : 'default'} editable={!busy}
            onChangeText={value => setAnswers(previous => previous.map((answer, position) => position === index ? value : answer))} />
        </View>)}
        <Action label={busy ? 'Saving…' : 'Submit answers'} disabled={busy} onPress={() => void submit()} />
        <Action label="Cancel" quiet disabled={busy} onPress={() => { setAssessment(undefined); setError(''); }} />
      </View>}
      {tab === 'Today' && result && <View style={styles.card}>
        <Text accessibilityRole="header" style={styles.subtitle}>Score {result.score} / {result.possible}</Text>
        {result.feedback.map(item => <Text key={item.explanation} style={styles.body}>{item.correct ? 'Correct' : 'Review'} · {item.explanation}</Text>)}
        <Text style={styles.muted}>Next review {displayDate(result.next_review)}</Text>
        <Action label="Back to today" onPress={() => setResult(undefined)} />
      </View>}
      {data && !editor && tab === 'Path' && data.lessons.map(lesson => <View key={lesson.id} style={styles.card}>
        <Text style={styles.overline}>{lesson.track} · {lesson.status}</Text>
        <Text accessibilityRole="header" style={styles.subtitle}>{lesson.title}</Text>
        <Text style={styles.body}>{lesson.objective}</Text>
        {lesson.next_review && <Text style={styles.muted}>Review {displayDate(lesson.next_review)}</Text>}
        <View style={styles.actions}>
          {(lesson.link || lesson.reading) && <Action label="Open lesson" quiet onPress={() => openLesson(lesson)} />}
          <Action label="Practice" disabled={busy} onPress={() => void start(lesson, 'practice')} />
          {canReview(lesson) && <Action label="Retest" disabled={busy} onPress={() => void start(lesson, 'review')} />}
        </View>
      </View>)}
      {data && !editor && tab === 'Progress' && <>
        <View style={styles.metrics}>
          {Object.entries({ 'Attempts · 7 days': data.weekly.attempts, 'Passed · 7 days': data.weekly.passed, 'Confirmed skills': data.weekly.confirmed, 'Reviews due': data.weekly.due, 'Lessons studied': data.weekly.studied ?? 0 }).map(([label, value]) =>
            <View key={label} style={[styles.card, styles.metric]}><Text style={styles.muted}>{label}</Text><Text style={styles.number}>{value}</Text></View>
          )}
        </View>
        <View style={styles.card}><Text accessibilityRole="header" style={styles.subtitle}>Recent attempts</Text>
          {data.history.length === 0 && <Text style={styles.body}>Your first attempt will appear here.</Text>}
          {data.history.map((attempt, index) => <View style={styles.history} key={`${attempt.submitted_at}-${index}`}>
            <Text style={styles.historyTitle}>{data.lessons.find(lesson => lesson.id === attempt.lesson_id)?.title}</Text>
            <Text style={styles.muted}>{attempt.mode === 'review' ? 'Retest' : 'Practice'} · {attempt.score}/{attempt.possible} · Review {displayDate(attempt.next_review)}</Text>
          </View>)}
        </View>
      </>}
    </ScrollView>
    <View style={styles.navigation}>
      {tabs.map(item => <Pressable key={item} accessibilityRole="tab" accessibilityState={{ selected: item === tab }}
        onPress={() => setTab(item)} style={[styles.tab, item === tab && styles.active]}>
        <Text style={styles.tabLabel}>{item}</Text>
      </Pressable>)}
    </View>
  </SafeAreaView>;
}

export default function App() {
  return <SafeAreaProvider><StudyApp /></SafeAreaProvider>;
}

const styles = StyleSheet.create({
  safe: { flex: 1, backgroundColor: '#f5f7f6' },
  content: { padding: 18, gap: 14, paddingBottom: 24 },
  overline: { fontSize: 12, fontWeight: '700', letterSpacing: 1, color: '#126450' },
  title: { fontSize: 31, fontWeight: '800', color: '#182524' },
  subtitle: { fontSize: 20, fontWeight: '800', color: '#182524' },
  hero: { backgroundColor: '#103d33', borderRadius: 20, padding: 20, gap: 10 },
  heroLabel: { color: '#a9dbca', fontSize: 12, fontWeight: '700', letterSpacing: 1 },
  heroTitle: { color: '#f4faf7', fontSize: 27, fontWeight: '800' },
  heroCopy: { color: '#dcf0e9', fontSize: 15, lineHeight: 22 },
  card: { borderRadius: 16, backgroundColor: '#fff', borderColor: '#dce5e1', borderWidth: 1, padding: 16, gap: 10 },
  button: { minHeight: 46, paddingHorizontal: 14, paddingVertical: 11, justifyContent: 'center', alignItems: 'center', borderRadius: 10, backgroundColor: '#126450' },
  buttonLabel: { color: '#fff', fontWeight: '700', textAlign: 'center' },
  quietButton: { backgroundColor: '#e6f2ed' },
  quietLabel: { color: '#0c5945' },
  disabled: { opacity: 0.55 },
  body: { color: '#263f39', fontSize: 15, lineHeight: 22 },
  muted: { color: '#536562', fontSize: 13 },
  input: { minHeight: 48, borderWidth: 1, borderColor: '#a6bab2', borderRadius: 8, padding: 10, marginTop: 8, color: '#182524', fontSize: 17 },
  actions: { flexDirection: 'row', gap: 8, flexWrap: 'wrap' },
  navigation: { flexDirection: 'row', backgroundColor: '#fff', borderTopWidth: 1, borderColor: '#dce5e1', padding: 8, gap: 4 },
  tab: { flex: 1, minHeight: 48, justifyContent: 'center', alignItems: 'center', borderRadius: 10 },
  active: { backgroundColor: '#e6f2ed' },
  tabLabel: { color: '#175947', fontWeight: '700' },
  metrics: { flexDirection: 'row', flexWrap: 'wrap', gap: 8 },
  metric: { flexBasis: '47%', flexGrow: 1 },
  number: { color: '#182524', fontSize: 25, fontWeight: '800' },
  history: { borderTopWidth: 1, borderColor: '#dce5e1', paddingTop: 9, gap: 4 },
  historyTitle: { color: '#182524', fontWeight: '600' },
  errorBox: { backgroundColor: '#fcebea', padding: 12, borderRadius: 10, gap: 8 },
  error: { color: '#842222' },
});
