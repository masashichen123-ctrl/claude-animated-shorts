// One editable timeline shared by picture, captions and sound.
// All times are film seconds; the narration starts at VO.
// Shot starts are tied to words in audio/voice/words.json, so a re-recorded
// voice only needs a new words.json.
export const FPS = 30;
export const VO = 0.6;                 // narration offset in the film
const words = await (await fetch('/audio/voice/words.json')).json();

// T.w('word', n) -> start time of the n-th occurrence (1-based) of a word (punctuation-insensitive)
const norm = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
export const T = {
  w(word, n = 1) {
    let k = 0;
    for (const x of words) if (norm(x.w) === norm(word) && ++k === n) return x.s + VO;
    throw new Error('word not found: ' + word);
  },
  e(word, n = 1) { let k = 0; for (const x of words) if (norm(x.w) === norm(word) && ++k === n) return x.e + VO; throw new Error(word); },
  s(id) { const s = SHOTS.find(x => x.id === id); if (!s) throw new Error('shot ' + id); return s.t0; },
};

export const DURATION = words.at(-1).e + VO + 2.3;   // hold the closing wide, then fade

// Shot list: id, scene function, start time (film s). Each runs until the next starts.
export const SHOTS = [
  { id: 'open', fn: 'sea_open', t0: 0 },
  { id: 'north_beat', fn: 'sea_north', t0: T.w('ocean,') + 0.35 },
  { id: 'puzzle', fn: 'sea_puzzle', t0: T.w('But') - 0.15 },
  { id: 'answer', fn: 'sea_clocks', t0: T.w('answer') - 0.45 },
  { id: 'compare', fn: 'sea_clocks', t0: T.w('Compare') - 0.3 },
  { id: 'every', fn: 'sea_clocks', t0: T.w('Every') - 0.25 },
  { id: 'catch', fn: 'sea_catch', t0: T.w('catch?') - 0.45 },
  { id: 'workshop', fn: 'workshop_intro', t0: T.w('Enter') - 0.35 },
  { id: 'h1', fn: 'workshop_h1', t0: T.w('His') - 0.25 },
  { id: 'lisbon', fn: 'sea_h1', t0: T.w('sailed') - 0.25 },
  { id: 'h2', fn: 'workshop_h2h3', t0: T.w('H2') - 0.3 },
  { id: 'h4', fn: 'workshop_h4', t0: T.w('Then') - 0.25 },
  { id: 'h4sea', fn: 'sea_h4', t0: T.w('tried') - 0.35 },
  { id: 'board', fn: 'board_dispute', t0: T.w('Board') - 0.55 },
  { id: 'reward', fn: 'board_reward', t0: T.w('Parliament') - 0.45 },
  { id: 'end', fn: 'sea_end', t0: T.w('sailors') - 0.45 },
];

// Motivated transitions centred on a shot boundary.
//  iris  : push into a clock dial, open out of another dial
//  whip  : whip pan (the clock "sails")
//  paper : a sheet of paper sweeps across (documents, letters)
export const TRANSITIONS = [
  { from: 'catch', to: 'workshop', at: T.s('workshop'), dur: 0.6, type: 'iris' },
  { from: 'h1', to: 'lisbon', at: T.s('lisbon'), dur: 0.5, type: 'whip', dir: 1 },
  { from: 'lisbon', to: 'h2', at: T.s('h2'), dur: 0.6, type: 'paper' },
  { from: 'h4', to: 'h4sea', at: T.s('h4sea'), dur: 0.6, type: 'iris', cy: 0.42 },
  { from: 'h4sea', to: 'board', at: T.s('board'), dur: 0.6, type: 'paper' },
  { from: 'reward', to: 'end', at: T.s('end'), dur: 0.6, type: 'paper' },
];
