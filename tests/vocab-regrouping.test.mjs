import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

import { buildVocabGroups } from "../mobile_app/quiz_core.mjs";


const { entries } = JSON.parse(readFileSync(new URL("../mobile_app/data/vocab.json", import.meta.url)));
const priorPos = new Map([
  ["ju", "verb"], ["plu", "verb"], ["ĵus", "verb"], ["tro", "noun"],
  ["minus", "verb"], ["plus", "verb"], ["la", "adjective"], ["nu", "verb"],
  ["bis", "verb"], ["fi", "verb"], ["ha", "adjective"], ["he", "adverb"],
  ["ve", "adverb"], ["de/teni (sin)", "other"],
]);


test("POS corrections retain every group identifier and the order of unaffected words", () => {
  const legacy = entries.map(({ shufflePos, ...entry }) => {
    const previous = priorPos.get(entry.eo);
    assert.equal(shufflePos, previous, entry.eo);
    assert.notEqual(entry.pos, previous, entry.eo);
    return { ...entry, pos: previous ?? entry.pos };
  });
  const retainedIds = group => group.entries.filter(e => !priorPos.has(e.eo)).map(e => e.id);
  for (const seed of [1, 17, 8192]) {
    const before = buildVocabGroups(legacy, seed);
    const after = buildVocabGroups(entries, seed);
    assert.deepEqual(after.map(g => g.id), before.map(g => g.id));
    assert.deepEqual(after.map(retainedIds), before.map(retainedIds));
    const ids = after.flatMap(g => g.entries.map(e => e.id));
    assert.equal(ids.length, entries.length);
    assert.deepEqual(new Set(ids), new Set(entries.map(e => e.id)));
    for (const group of after) {
      assert.ok(group.entries.length >= 4 && group.entries.length <= 30, group.id);
      assert.ok(group.entries.every(e => e.pos === group.pos), group.id);
    }
  }
});


test("partial word lists do not require absent groups or leave empty ones", () => {
  const words = new Set(["la", "plu", "ĵus", "iri"]);
  const groups = buildVocabGroups(entries.filter(e => words.has(e.eo)), 1);
  assert.deepEqual(
    new Map(groups.map(g => [g.pos, new Set(g.entries.map(e => e.eo))])),
    new Map([["other", new Set(["la"])], ["bare_adverb", new Set(["plu", "ĵus"])], ["verb", new Set(["iri"])]]),
  );
});
