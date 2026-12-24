// Pure question construction shared by the live UI and its regression tests.

// Within each group, the translations can overlap in a standalone quiz.
// Use stable PhraseIDs so wording edits keep both variants available to study.
// Omit languages when the overlap affects all three translations.
const AMBIGUOUS_SENTENCE_GROUPS = [
  { ids: [193, 204] },         // Amuziĝu! / Bonan amuzon!
  { ids: [198, 199] },         // Sanon! / Resaniĝu baldaŭ!
  { ids: [263, 278], languages: ["zh"] },         // Asking for forgiveness
  { ids: [610, 617] },         // povas / povus helpi min
  { ids: [799, 815], languages: ["zh", "ko"] },   // Kiam / Je kioma horo
  { ids: [1157, 1162], languages: ["zh", "ko"] }, // Certe / Jes, certe
  { ids: [1172, 1183] },       // Meeting there
  { ids: [1199, 1209], languages: ["ja", "ko"] }, // Ĉu mi povas / Ĉu ĝenas vin
  { ids: [1241, 1268] },       // Ne tuŝu min! / Forigu viajn manojn de mi!
  { ids: [1271, 1280] },       // Compliments on appearance
  { ids: [1578, 1587] },       // Working independently / self-employment
  { ids: [1579, 1581, 1593] }, // Not working / unemployed
  { ids: [2638, 2653], languages: ["ja", "zh"] }, // Staying two nights
  { ids: [2645, 2680] },       // Twin room / room with two beds
  { ids: [2823, 2835] },       // Another room / change rooms
  { ids: [2945, 2974] },       // Offering a drink
  { ids: [3000, 3037, 3043] }, // Recommendations and house specials
  { ids: [3379, 3383], languages: ["zh"] },       // Open all day / 24 hours
  { ids: [3412, 3437], languages: ["ja", "ko"] }, // Clothes that suit someone
  { ids: [3440, 3451] },       // Asking for a larger size
  { ids: [3754, 3778] },       // Asking for a shopping bag
  { ids: [3794, 3806] },       // Praising a film
  { ids: [3900, 3908] },       // Senpaga eniro / La eniro estas senpaga
  { ids: [4562, 4584], languages: ["zh", "ko"] }, // Feeling ill
  { ids: [4632, 4644], languages: ["zh"] },       // Asking for a prescription
  { ids: [4838, 4866], languages: ["zh"] },       // Can you talk now?
  { ids: [4964, 4971], languages: ["ja"] },       // Letter closings
  { ids: [4999, 5018, 5024], languages: ["zh"] }, // Asking the time
  { ids: [5136, 5138] },       // Forte pluvas / Pluvegas
];

function isRecord(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

export function targetTextForLanguage(entry, targetLang = "ja") {
  const translations = isRecord(entry?.translations) ? entry.translations : {};
  return String(translations[targetLang] || translations.ja || entry?.ja || "").trim();
}

function shuffled(items, rng) {
  const result = [...items];
  for (let index = result.length - 1; index > 0; index -= 1) {
    const other = Math.floor(rng() * (index + 1));
    [result[index], result[other]] = [result[other], result[index]];
  }
  return result;
}

export function buildLocalizedQuestion({
  mode, correct, pool, stages = [], rng = Math.random, direction, targetLang = "ja",
}) {
  const targetText = (entry) => targetTextForLanguage(entry, targetLang);
  const displayText = (entry) => direction === "ja_to_eo"
    ? String(entry?.eo || "").trim() : targetText(entry);
  const correctTarget = targetText(correct);
  const wrongPool = pool.filter((entry) => (
    entry !== correct && entry.eo !== correct.eo && targetText(entry) !== correctTarget
  ));
  if (wrongPool.length < 3) {
    return null;
  }
  const ambiguousGroup = mode === "sentence"
    ? AMBIGUOUS_SENTENCE_GROUPS.find(({ ids, languages }) => (
      ids.includes(correct.id) && (!languages || languages.includes(targetLang))
    ))
    : undefined;
  // Vocab rules are keyed by headword and exported by build_mobile_data.py.
  const excludedWords = mode === "vocab" ? correct.excludeWith?.[targetLang] : undefined;
  const wrongOptions = [];
  const seenDisplays = new Set([displayText(correct)]);
  for (const entry of shuffled(wrongPool, rng)) {
    // Skip after shuffling to keep the random sequence for later questions.
    if (ambiguousGroup?.ids.includes(entry.id) || excludedWords?.includes(entry.eo)) {
      continue;
    }
    const display = displayText(entry);
    if (!display || seenDisplays.has(display)) {
      continue;
    }
    seenDisplays.add(display);
    wrongOptions.push(entry);
    if (wrongOptions.length === 3) {
      break;
    }
  }
  if (wrongOptions.length < 3) {
    return null;
  }
  const options = shuffled([...wrongOptions, correct], rng).map((entry) => ({
    id: entry.id,
    eo: entry.eo,
    ja: targetText(entry),
    translations: isRecord(entry.translations) ? { ...entry.translations } : undefined,
    level: Number(entry.level),
    audioKey: entry.audioKey,
    hasAudio: Boolean(entry.hasAudio),
  }));
  return {
    mode,
    promptEo: correct.eo,
    promptJa: correctTarget,
    stages: [...stages],
    level: Number(correct.level),
    answerIndex: options.findIndex((option) => option.id === correct.id && option.eo === correct.eo),
    options,
  };
}
