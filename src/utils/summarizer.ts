/**
 * Generate a concise textbook-style margin summary for an English paragraph.
 * Keeps output short (~100-150 chars) so it works as a clean side-note without
 * distracting from the original unabridged text.
 */
export function summarizeParagraph(raw: string): string {
  const clean = raw.replace(/\s+/g, ' ').trim();
  if (!clean) return '';

  // Split into sentences (naive but fast & reliable for literary prose)
  const sentences = clean
    .split(/(?<=[.!?])\s+(?=[A-Z"'\u201C\u2018])/)
    .map((s) => s.trim())
    .filter(Boolean);

  if (sentences.length === 0) return clean;

  const first = stripAsides(sentences[0]);
  if (sentences.length === 1) {
    return truncateClause(first, 145);
  }

  // If the first sentence is very short, include the core of the second or last sentence
  const last = stripAsides(sentences[sentences.length - 1]);
  if (first.length < 70 && last !== first) {
    const combined = `${first} → ${truncateClause(last, 75)}`;
    return truncateClause(combined, 160);
  }

  return truncateClause(first, 150);
}

function stripAsides(sentence: string): string {
  // Remove parenthetical remarks or long em-dash asides for a cleaner core idea
  return sentence
    .replace(/\([^)]{10,}\)/g, '')
    .replace(/\s+—[^—]{10,}—\s+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function truncateClause(text: string, maxLen: number): string {
  if (text.length <= maxLen) return text;
  const slice = text.slice(0, maxLen);
  const lastSpace = slice.lastIndexOf(' ');
  return (lastSpace > 40 ? slice.slice(0, lastSpace) : slice).replace(/[,;:\-]+$/, '') + '…';
}
