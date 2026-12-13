export type Mode = 'practice' | 'review';
export type Lesson = { id: string; title: string; track: string; link: string | null; objective: string; status: string; next_review: string | null; review_due: boolean; reading?: string | null; lab?: string | null; studied?: boolean };
export type Attempt = { lesson_id: string; mode: Mode; score: number; possible: number; next_review: string; submitted_at: string };
export type Dashboard = { lessons: Lesson[]; history: Attempt[]; weekly: { attempts: number; passed: number; confirmed: number; due: number; studied?: number } };
export type AnswerKind = 'number' | 'text';
export type Assessment = { lesson: Lesson; mode: Mode; questions: string[]; answer_kind: AnswerKind };
export type Result = Attempt & { feedback: { correct: boolean; explanation: string }[] };
export type Preparation = { id: string; title: string; editable?: boolean };
export type StudyCard = { question: string; answer: string };
export type LessonInput = { title: string; objective: string; link?: string; practice: StudyCard; review: StudyCard };

export function canReview(lesson: Lesson) {
  return lesson.review_due && lesson.status !== 'Needs practice';
}

export function nextLesson(lessons: Lesson[]) {
  return lessons.find(canReview) ?? lessons.find(lesson => lesson.status === 'Needs practice' && lesson.review_due) ??
    lessons.find(lesson => lesson.status === 'Studied' || lesson.status === 'Not started');
}

export function displayDate(date: string) {
  return new Intl.DateTimeFormat('en-IN', {
    day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC',
  }).format(new Date(date));
}

export function createStudyClient(origin = '') {
  const base = origin.replace(/\/+$/, '');
  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const response = await fetch(`${base}/api${path}`, init);
    if (!response.ok) {
      const error = await response.json().catch(() => null);
      const validation = Array.isArray(error?.detail) ? error.detail[0] : null;
      const field = validation?.loc?.slice(1).join(' → ');
      throw new Error(typeof error?.detail === 'string' ? error.detail : validation?.msg
        ? [field, validation.msg].filter(Boolean).join(': ') : 'Could not reach the learning app. Try again.');
    }
    return response.json();
  }
  function post<T>(path: string, payload: unknown) {
    return request<T>(path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
  }
  return {
    dashboard: (preparationId = 'starter') => request<Dashboard>(`/study?preparation_id=${encodeURIComponent(preparationId)}`),
    questions: (id: string, mode: Mode) => request<{ questions: string[]; answer_kind: AnswerKind }>(`/study/${encodeURIComponent(id)}/${mode}`),
    submit: (id: string, mode: Mode, answers: (number | string)[]) =>
      post<Result>(`/study/${encodeURIComponent(id)}/attempts`, { mode, answers }),
    preparations: () => request<Preparation[]>('/preparations'),
    createPreparation: (title: string, lesson: LessonInput) => post<Preparation>('/preparations', { title, lesson }),
    addLesson: (preparationId: string, lesson: LessonInput) =>
      post<{ lesson_id: string }>(`/preparations/${encodeURIComponent(preparationId)}/lessons`, lesson),
    markStudied: (id: string) => request<{ studied: boolean }>(`/study/${encodeURIComponent(id)}/studied`, { method: 'PUT' }),
  };
}
