// Day 18–19 lab runs in two sessions: 11:00 to 13:00 (GMT+7) on Day 18 and on Day 19.
// Slide content is written in that clock time; localize() only fills the tokens.

export const SESSION_LABEL = 'Lab 2 buổi'
export const SESSION_RANGE = '11:00–13:00 ngày 18 và ngày 19'
export const DEADLINE = '23:59 ngày 3/12'

export function localize(text: string): string {
  return text
    .replaceAll('{{SESSION}}', SESSION_LABEL)
    .replaceAll('{{SESSION_RANGE}}', SESSION_RANGE)
    .replaceAll('{{DEADLINE}}', DEADLINE)
}
