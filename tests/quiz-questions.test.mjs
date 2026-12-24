import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { buildLocalizedQuestion, targetTextForLanguage } from "../mobile_app/quiz_questions.mjs";

const pool = Array.from({ length: 6 }, (_, id) => ({
  id,
  eo: `vorto ${id}`,
  ja: `日本語 ${id}`,
  level: 1,
  translations: { ja: `日本語 ${id}`, zh: `中文 ${id}`, ko: `한국어 ${id}` },
}));

test("both directions use the selected language for every option", () => {
  for (const targetLang of ["ja", "zh", "ko"]) {
    for (const direction of ["eo_to_ja", "ja_to_eo"]) {
      const question = buildLocalizedQuestion({
        mode: "vocab", correct: pool[0], pool, direction, targetLang,
        stages: ["beginner_1"], rng: () => 0.5,
      });
      assert.equal(question.promptJa, pool[0].translations[targetLang]);
      assert.equal(question.options.length, 4);
      assert.equal(question.options[question.answerIndex].eo, pool[0].eo);
      for (const option of question.options) {
        assert.equal(option.ja, pool[option.id].translations[targetLang]);
      }
    }
  }
});

test("translation collisions cannot produce duplicate visible choices", () => {
  const entries = pool.map((entry) => ({
    ...entry, translations: { ...entry.translations, zh: "相同的选择" },
  }));
  assert.equal(buildLocalizedQuestion({
    mode: "sentence", correct: entries[0], pool: entries,
    direction: "eo_to_ja", targetLang: "zh",
  }), null);
});

test("reviewed phrases stay playable and exclude near-equivalents only in the affected languages", () => {
  const pairs = [
    [193, 204], [198, 199], [610, 617], [1172, 1183], [1241, 1268], [1271, 1280],
    [1578, 1587], [1579, 1581], [1579, 1593], [1581, 1593],
    [2645, 2680], [2823, 2835], [2945, 2974], [3000, 3037], [3000, 3043], [3037, 3043],
    [3440, 3451], [3754, 3778], [3794, 3806], [3900, 3908], [5136, 5138],
    [263, 278, ["ja", "ko"]], [799, 815, ["ja"]], [1157, 1162, ["ja"]],
    [1199, 1209, ["zh"]], [2638, 2653, ["ko"]], [3379, 3383, ["ja", "ko"]], [3412, 3437, ["zh"]],
    [4562, 4584, ["ja"]], [4632, 4644, ["ja", "ko"]],
    [4838, 4866, ["ja", "ko"]], [4964, 4971, ["zh", "ko"]],
    [4999, 5018, ["ja", "ko"]], [4999, 5024, ["ja", "ko"]], [5018, 5024, ["ja", "ko"]],
  ];
  for (const [a, b, distinctLangs = []] of pairs) {
    const entries = [a, b, 1, 2, 3].map((id, index) => ({ ...pool[index], id }));
    // Both variants are still valid distractors for the unrelated third prompt.
    for (const correct of entries.slice(0, 3)) {
      for (const targetLang of ["ja", "zh", "ko"]) {
        for (const direction of ["eo_to_ja", "ja_to_eo"]) {
          // Preserve candidate order to force the ambiguous choice to the front.
          const question = buildLocalizedQuestion({
            mode: "sentence", correct, pool: entries, targetLang, direction, rng: () => 0.99,
          });
          assert.equal(question.options[question.answerIndex].id, correct.id);
          const ids = question.options.map((entry) => entry.id);
          const allowBoth = correct.id === 1 || distinctLangs.includes(targetLang);
          const expected = allowBoth ? [1, 2, a, b] : [1, 2, 3, correct.id];
          assert.deepEqual(ids.sort((x, y) => x - y), expected, `${correct.id} ${targetLang} ${direction}`);
        }
      }
    }
  }
});

test("a small pool cannot force an ambiguous answer or suppress unrelated questions", () => {
  const entries = [193, 204, 1, 2].map((id, index) => ({ ...pool[index], id }));
  const options = {
    mode: "sentence", correct: entries[0], pool: entries, direction: "eo_to_ja", rng: () => 0.5,
  };
  assert.equal(buildLocalizedQuestion(options), null);
  assert.equal(buildLocalizedQuestion({ ...options, correct: entries[2] }).options.length, 4);
  assert.equal(buildLocalizedQuestion({ ...options, mode: "vocab" }).options.length, 4);
});

test("missing localized translations retain the existing Japanese fallback", () => {
  assert.equal(targetTextForLanguage({ ja: "互換の訳" }, "ko"), "互換の訳");
  assert.equal(targetTextForLanguage({
    ja: "旧訳", translations: { ja: "現在の訳", zh: "" },
  }, "zh"), "現在の訳");
  assert.equal(targetTextForLanguage(null, "ja"), "");
});

test("localized headword exclusions protect either answer and preserve the shuffle sequence", () => {
  const { entries } = JSON.parse(readFileSync(new URL("../mobile_app/data/vocab.json", import.meta.url)));
  const vocab = new Map(entries.map(entry => [entry.eo, entry]));
  const pairs = [
    ["kemio", "ĥemio", ["ja", "zh", "ko"]], // zh and ko have identical labels
    ["groto", "kaverno", ["ja", "zh", "ko"]],
    ["larvo", "raŭpo", ["ko"]],
    ["palto", "surtuto", ["ja", "zh"]],
    ["brili", "lumi", ["ko"]],
    ["kesto", "skatolo", ["ja", "ko"]],
    ["komentarii", "komenti", ["ja", "zh", "ko"]],
    ["pland/umo", "plando", ["ja", "zh", "ko"]],
    ["proletario", "proleto", ["ja", "zh", "ko"]],
    ...["fi", "ha", "he", "ho", "ve"].map(word => [word, word + "!", ["ja", "zh", "ko"]]),
  ];
  for (const [a, b, languages] of pairs) {
    for (const [word, other] of [[a, b], [b, a]]) {
      const correct = vocab.get(word);
      const alternative = vocab.get(other);
      for (const targetLang of ["ja", "zh", "ko"]) {
        for (const direction of ["eo_to_ja", "ja_to_eo"]) {
          let calls = 0;
          const question = buildLocalizedQuestion({
            mode: "vocab", correct, targetLang, direction,
            pool: [correct, alternative, ...pool.slice(0, 3)],
            rng: () => { calls += 1; return 0.99; },
          });
          const label = [word, targetLang, direction].join(" ");
          assert.equal(question.options.length, 4, label);
          assert.equal(question.options[question.answerIndex].eo, word, label);
          assert.equal(question.options.some(opt => opt.eo === other), !languages.includes(targetLang), label);
          // Exact duplicates are filtered before shuffling as in previous versions.
          const same = correct.translations[targetLang] === alternative.translations[targetLang];
          assert.equal(calls, same ? 5 : 6, label);
        }
      }
    }
  }
});

test("four-phrase levels remain playable in every language and direction", () => {
  const { entries } = JSON.parse(readFileSync(new URL("../mobile_app/data/sentences.json", import.meta.url)));
  for (const [subtopic, level, ids] of [
    ["Thanks", 4, [233, 235, 236, 237]],
    // Certe and Bone! need distinct translations, not mutual exclusion.
    ["Accepting  & Declining", 1, [1157, 1158, 1159, 1161]],
  ]) {
    const group = entries.filter(e => e.subtopic === subtopic && e.level === level);
    assert.deepEqual(group.map(e => e.id), ids);
    for (const targetLang of ["ja", "zh", "ko"]) {
      for (const direction of ["eo_to_ja", "ja_to_eo"]) {
        for (const correct of group) {
          const question = buildLocalizedQuestion({
            mode: "sentence", correct, targetLang, direction, pool: group, rng: () => 0.1,
          });
          assert.deepEqual(question?.options.map(e => e.id).sort((a, b) => a - b), ids);
          assert.equal(question.options[question.answerIndex].id, correct.id);
        }
      }
    }
  }
});
