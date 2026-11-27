import { WordToken } from '../types';

const IRREGULAR_LEMMAS: Record<string, string> = {
  ran: 'run', running: 'run', runs: 'run',
  was: 'be', were: 'be', been: 'be', being: 'be', is: 'be', are: 'be', am: 'be',
  had: 'have', has: 'have', having: 'have',
  did: 'do', does: 'do', doing: 'do', done: 'do',
  said: 'say', says: 'say', saying: 'say',
  went: 'go', gone: 'go', going: 'go', goes: 'go',
  came: 'come', comes: 'come', coming: 'come',
  saw: 'see', seen: 'see', sees: 'see', seeing: 'see',
  took: 'take', taken: 'take', takes: 'take', taking: 'take',
  got: 'get', gotten: 'get', gets: 'get', getting: 'get',
  made: 'make', makes: 'make', making: 'make',
  knew: 'know', known: 'know', knows: 'know', knowing: 'know',
  thought: 'think', thinks: 'think', thinking: 'think',
  found: 'find', finds: 'find', finding: 'find',
  gave: 'give', given: 'give', gives: 'give', giving: 'give',
  told: 'tell', tells: 'tell', telling: 'tell',
  felt: 'feel', feels: 'feel', feeling: 'feel',
  left: 'leave', leaves: 'leave', leaving: 'leave',
  kept: 'keep', keeps: 'keep', keeping: 'keep',
  began: 'begin', begun: 'begin', begins: 'begin', beginning: 'begin',
  fell: 'fall', fallen: 'fall', falls: 'fall', falling: 'fall',
  sat: 'sit', sits: 'sit', sitting: 'sit',
  stood: 'stand', stands: 'stand', standing: 'stand',
  heard: 'hear', hears: 'hear', hearing: 'hear',
  spoke: 'speak', spoken: 'speak', speaks: 'speak', speaking: 'speak',
  wrote: 'write', written: 'write', writes: 'write', writing: 'write',
  cried: 'cry', cries: 'cry', crying: 'cry',
  tried: 'try', tries: 'try', trying: 'try',
  hurried: 'hurry', hurries: 'hurry', hurrying: 'hurry',
  replied: 'reply', replies: 'reply', replying: 'reply',
  stopped: 'stop', stops: 'stop', stopping: 'stop',
  children: 'child', men: 'man', women: 'woman', mice: 'mouse', feet: 'foot',
  wolves: 'wolf', better: 'good', best: 'good',
};

const COMMON_A1_WORDS = new Set([
  'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
  'by', 'from', 'up', 'out', 'as', 'into', 'like', 'after', 'over', 'under', 'about',
  'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them',
  'my', 'your', 'his', 'its', 'our', 'their', 'this', 'that', 'these', 'those',
  'be', 'have', 'do', 'say', 'go', 'get', 'make', 'know', 'think', 'take', 'see',
  'come', 'want', 'look', 'use', 'find', 'give', 'tell', 'work', 'call', 'try',
  'ask', 'need', 'feel', 'become', 'leave', 'put', 'mean', 'keep', 'let', 'begin',
  'seem', 'help', 'talk', 'turn', 'start', 'show', 'hear', 'play', 'run', 'move',
  'live', 'believe', 'hold', 'bring', 'happen', 'write', 'provide', 'sit', 'stand',
  'not', 'no', 'yes', 'so', 'if', 'when', 'where', 'who', 'what', 'why', 'how',
  'all', 'one', 'two', 'three', 'first', 'last', 'long', 'great', 'little', 'own',
  'other', 'old', 'right', 'big', 'high', 'different', 'small', 'large', 'next',
  'early', 'young', 'good', 'new', 'very', 'much', 'more', 'most', 'well', 'only',
  'just', 'now', 'then', 'there', 'here', 'time', 'day', 'way', 'man', 'woman',
  'child', 'world', 'life', 'hand', 'part', 'eye', 'place', 'case', 'week', 'head',
  'house', 'room', 'door', 'book', 'water', 'side', 'night', 'word', 'fact', 'name',
  'can', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'shall',
  'down', 'off', 'away', 'back', 'again', 'once', 'never', 'always', 'often',
  'too', 'also', 'even', 'still', 'yet', 'already', 'soon', 'before', 'while',
  'because', 'though', 'until', 'than', 'each', 'every', 'many', 'some', 'any',
  'nothing', 'something', 'everything', 'someone', 'everyone', 'few',
]);

export function lemmatize(word: string): string {
  const w = word.toLowerCase();
  if (IRREGULAR_LEMMAS[w]) return IRREGULAR_LEMMAS[w];
  if (w.length > 4 && (w.endsWith('ies') || w.endsWith('ied'))) {
    return w.slice(0, -3) + 'y';
  }
  if (w.length > 5 && w.endsWith('ing')) {
    const base = w.slice(0, -3);
    if (base.length >= 3 && base[base.length - 1] === base[base.length - 2]) {
      return base.slice(0, -1);
    }
    return base;
  }
  if (w.length > 4 && w.endsWith('ed')) {
    const base = w.slice(0, -2);
    if (base.length >= 3 && base[base.length - 1] === base[base.length - 2]) {
      return base.slice(0, -1);
    }
    return base;
  }
  if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss') && !w.endsWith('us') && !w.endsWith('is')) {
    return w.slice(0, -1);
  }
  return w;
}

const TOKEN_RE = /[A-Za-z]+(?:'[A-Za-z]+)?|\d+|[^\w\s]+|\s+/g;
const WORD_RE = /^[A-Za-z]+(?:'[A-Za-z]+)?$/;

export function tokenizeParagraph(text: string): WordToken[] {
  const parts = text.match(TOKEN_RE) || [];
  return parts.map((part) => {
    if (WORD_RE.test(part)) {
      const clean = part.split("'")[0].toLowerCase();
      const lemma = lemmatize(clean);
      return {
        t: part,
        w: true,
        l: lemma,
        c: COMMON_A1_WORDS.has(lemma),
      };
    }
    return { t: part, w: false };
  });
}
