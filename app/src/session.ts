// Day 18–19 runs one class only: the morning class, 09:00 to 13:00 (GMT+7).
// Slide content is written in that clock time; localize() only fills the tokens.

export const SESSION_LABEL = 'Lớp sáng'
export const SESSION_RANGE = '09:00 đến 13:00'
export const DEADLINE = '23:59 ngày 3/12'

export function localize(text: string): string {
  return text
    .replaceAll('{{SESSION}}', SESSION_LABEL)
    .replaceAll('{{SESSION_RANGE}}', SESSION_RANGE)
    .replaceAll('{{DEADLINE}}', DEADLINE)
}
