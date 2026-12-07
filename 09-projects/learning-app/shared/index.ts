export type Mode = 'practice' | 'review';
export type Lesson = { id: string; title: string; track: string; link: string; objective: string; status: string; next_review: string | null; review_due: boolean };
export type Attempt = { lesson_id: string; mode: Mode; score: number; possible: number; next_review: string; submitted_at: string };
export type Dashboard = { lessons: Lesson[]; history: Attempt[]; weekly: { attempts: number; passed: number; confirmed: number; due: number } };
export type Assessment = { lesson: Lesson; mode: Mode; questions: string[] };
export type Result = Attempt & { feedback: { correct: boolean; explanation: string }[] };

export function canReview(lesson: Lesson) {
  return lesson.review_due && lesson.status !== 'Needs practice';
}

export function nextLesson(lessons: Lesson[]) {
  return lessons.find(canReview) ??
    lessons.find(lesson => lesson.status === 'Not started' || lesson.status === 'Needs practice');
}

export function displayDate(date: string) {
  return new Intl.DateTimeFormat('en-IN', {
    day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC',
  }).format(new Date(date));
}

export function createStudyClient(origin = '') {
  const base = origin.replace(/\/+$/, '');
  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const response = await fetch(`${base}/api/study${path}`, init);
    if (!response.ok) {
      const error = await response.json().catch(() => null);
      throw new Error(typeof error?.detail === 'string' ? error.detail : 'Could not reach the learning app. Try again.');
    }
    return response.json();
  }
  return {
    dashboard: () => request<Dashboard>(''),
    questions: (id: string, mode: Mode) => request<{ questions: string[] }>(`/${encodeURIComponent(id)}/${mode}`),
    submit: (id: string, mode: Mode, answers: number[]) =>
      request<Result>(`/${encodeURIComponent(id)}/attempts`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mode, answers }),
      }),
  };
}
