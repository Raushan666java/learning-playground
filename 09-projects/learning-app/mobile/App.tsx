import { useEffect, useState } from 'react';
import { ActivityIndicator, Linking, Platform, Pressable, ScrollView, StyleSheet, Text, TextInput, View } from 'react-native';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { canReview, createStudyClient, displayDate, nextLesson, type Assessment, type Dashboard, type Lesson, type Mode, type Result } from '@learning/study';

const developmentOrigin = Platform.OS === 'android' ? 'http://10.0.2.2:8011' : 'http://127.0.0.1:8011';
const origin = process.env.EXPO_PUBLIC_LEARNING_API_ORIGIN || (__DEV__ ? developmentOrigin : '');
const client = createStudyClient(origin);
const tabs = ['Today', 'Path', 'Progress'] as const;
type Tab = typeof tabs[number];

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
  const [data, setData] = useState<Dashboard>();
  const [assessment, setAssessment] = useState<Assessment>();
  const [result, setResult] = useState<Result>();
  const [answers, setAnswers] = useState<string[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  function refresh() {
    setError('');
    if (!origin) {
      setError('The app build needs an HTTPS learning API address.');
      return;
    }
    return client.dashboard().then(setData).catch((err: Error) => setError(err.message));
  }

  useEffect(() => { void refresh(); }, []);

  async function start(lesson: Lesson, mode: Mode) {
    setBusy(true);
    setError('');
    try {
      const { questions } = await client.questions(lesson.id, mode);
      setAnswers(questions.map(() => ''));
      setResult(undefined);
      setAssessment({ lesson, mode, questions });
      setTab('Today');
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function submit() {
    if (!assessment || busy) return;
    const numbers = answers.map(value => Number(value.trim()));
    if (answers.some(value => !/^-?\d+$/.test(value.trim())) ||
        numbers.some(number => !Number.isSafeInteger(number) || Math.abs(number) > 10000)) {
      setError('Enter a whole number from −10,000 to 10,000 in each field.');
      return;
    }
    setBusy(true);
    setError('');
    try {
      setResult(await client.submit(assessment.lesson.id, assessment.mode, numbers));
      setAssessment(undefined);
      await refresh();
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  function openLesson(lesson: Lesson) {
    void Linking.openURL(lesson.link).catch(() => setError('Could not open the lesson on this device.'));
  }

  const next = data && nextLesson(data.lessons);
  const review = next && canReview(next);

  return <SafeAreaView style={styles.safe}>
    <ScrollView contentContainerStyle={styles.content} keyboardShouldPersistTaps="handled"
      keyboardDismissMode="on-drag">
      <Text style={styles.overline}>LEARNING PLAYGROUND</Text>
      <Text accessibilityRole="header" style={styles.title}>{tab === 'Today' ? 'Study dashboard' : tab === 'Path' ? 'Learning path' : 'Progress report'}</Text>
      {error !== '' && <View style={styles.errorBox}>
        <Text accessibilityRole="alert" style={styles.error}>{error}</Text>
        {!data && <Action label="Retry" onPress={() => void refresh()} quiet />}
      </View>}
      {!data && !error && <ActivityIndicator accessibilityLabel="Loading dashboard" color="#126450" />}
      {data && tab === 'Today' && !assessment && !result && <View style={styles.hero}>
        <Text style={styles.heroLabel}>{review ? 'REVIEW DUE' : 'NEXT STUDY SESSION'}</Text>
        <Text accessibilityRole="header" style={styles.heroTitle}>{next?.title ?? 'You’re up to date'}</Text>
        <Text style={styles.heroCopy}>{next?.objective ?? 'See upcoming review dates in your learning path.'}</Text>
        {next ? <>
          <Action label="Study lesson" quiet onPress={() => openLesson(next)} />
          <Action label={review ? 'Take due retest' : 'Start practice'} disabled={busy} onPress={() => void start(next, review ? 'review' : 'practice')} />
        </> : <Action label="View learning path" quiet onPress={() => setTab('Path')} />}
      </View>}
      {tab === 'Today' && assessment && <View style={styles.card}>
        <Text accessibilityRole="header" style={styles.subtitle}>{assessment.lesson.title}</Text>
        <Text style={styles.muted}>{assessment.mode === 'review' ? 'Delayed retest' : 'Practice'}</Text>
        {assessment.questions.map((question, index) => <View key={question}>
          <Text style={styles.body}>{question}</Text>
          <TextInput accessibilityLabel={question} style={styles.input} value={answers[index] ?? ''}
            keyboardType={Platform.OS === 'ios' ? 'numbers-and-punctuation' : 'default'} editable={!busy}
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
      {data && tab === 'Path' && data.lessons.map(lesson => <View key={lesson.id} style={styles.card}>
        <Text style={styles.overline}>{lesson.track} · {lesson.status}</Text>
        <Text accessibilityRole="header" style={styles.subtitle}>{lesson.title}</Text>
        <Text style={styles.body}>{lesson.objective}</Text>
        {lesson.next_review && <Text style={styles.muted}>Review {displayDate(lesson.next_review)}</Text>}
        <View style={styles.actions}>
          <Action label="Study lesson" quiet onPress={() => openLesson(lesson)} />
          <Action label="Practice" disabled={busy} onPress={() => void start(lesson, 'practice')} />
          {canReview(lesson) && <Action label="Retest" disabled={busy} onPress={() => void start(lesson, 'review')} />}
        </View>
      </View>)}
      {data && tab === 'Progress' && <>
        <View style={styles.metrics}>
          {Object.entries({ 'Attempts · 7 days': data.weekly.attempts, 'Passed · 7 days': data.weekly.passed, 'Confirmed skills': data.weekly.confirmed, 'Reviews due': data.weekly.due }).map(([label, value]) =>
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
