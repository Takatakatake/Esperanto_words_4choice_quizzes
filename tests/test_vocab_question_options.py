"""各言語で同一表示や別の有効な答えを誤答にしないことを確認する。"""
import random
import unittest
from collections import Counter
from itertools import product

from data_sources import VOCAB_CSV
from vocab_grouping import Group, VocabEntry, build_groups, build_question, build_questions_for_group

# 端点 + パリティテストと同じ代表シード。全8192シードは網羅できないためカナリア。
SEEDS = (1, 17, 8192)


class VocabQuestionOptionUniquenessTests(unittest.TestCase):
    def _assert_group_displays_unique(self, field: str) -> None:
        for seed in SEEDS:
            groups = build_groups(VOCAB_CSV, seed=seed)
            for group in groups:
                values = [getattr(entry, field) for entry in group.entries]
                dups = [value for value, count in Counter(values).items() if count >= 2]
                self.assertEqual(
                    dups,
                    [],
                    msg=(
                        f"seed={seed} group={group.id} (pos={group.pos}) に "
                        f"{field} の重複表示 {dups} があり、曖昧な4択が生成されうる"
                    ),
                )

    def test_japanese_displays_unique_per_group(self):
        # eo_to_ja 出題で選択肢に使われる日本語訳が、グループ内で一意であること。
        self._assert_group_displays_unique("japanese")

    def test_esperanto_displays_unique_per_group(self):
        # ja_to_eo 出題で選択肢に使われるエスペラント語が、グループ内で一意であること。
        self._assert_group_displays_unique("esperanto")

    def test_builder_dedups_duplicate_display_options(self):
        # グループに同一表示の語が混在しても、4択に同一表示が並ばない（ビルダーの予防動作）。
        entries = [
            VocabEntry(esperanto="hundo", japanese="犬", unified_level=1.0, pos="noun", source_index=0, audio_key="hundo"),
            VocabEntry(esperanto="kato", japanese="猫", unified_level=1.0, pos="noun", source_index=1, audio_key="kato"),
            VocabEntry(esperanto="ĉevalo", japanese="馬", unified_level=1.0, pos="noun", source_index=2, audio_key="cxevalo"),
            VocabEntry(esperanto="hundeto", japanese="犬", unified_level=1.0, pos="noun", source_index=3, audio_key="hundeto"),  # 「犬」重複
            VocabEntry(esperanto="birdo", japanese="鳥", unified_level=1.0, pos="noun", source_index=4, audio_key="birdo"),
            VocabEntry(esperanto="fiŝo", japanese="魚", unified_level=1.0, pos="noun", source_index=5, audio_key="fixo"),
        ]
        group = Group(id="synthetic", pos="noun", stages=["beginner_1"], size=len(entries), entries=entries)
        generated = False
        for seed in range(50):
            for question in build_questions_for_group(group, rng=random.Random(seed)):
                generated = True
                for field in ("japanese", "esperanto"):
                    labels = [opt[field] for opt in question["options"]]
                    self.assertEqual(
                        len(set(labels)),
                        len(labels),
                        msg=f"seed={seed} で {field} の表示重複: {labels}",
                    )
        self.assertTrue(generated, "合成グループから質問が生成されなかった（検証が空振り）")

    def test_localized_exclusions_in_both_builders(self):
        for column, lang in (("Japanese_Trans", "ja"), ("Chinese_Trans", "zh"), ("Korean_Trans", "ko")):
            groups = build_groups(VOCAB_CSV, seed=7, translation_column=column)
            group = next(g for g in groups if any(e.esperanto == "raŭpo" for e in g.entries))
            self.assertEqual(group.target_lang, lang)
            available = {e.esperanto for e in group.entries}
            self.assertIn("larvo", available)
            questions = build_questions_for_group(group, rng=random.Random(42))
            self.assertEqual({q["prompt"] for q in questions}, available)
            for question in questions:
                self.assertEqual(len(question["options"]), 4)
                if lang == "ko" and question["prompt"] in ("larvo", "raŭpo"):
                    words = {o["esperanto"] for o in question["options"]}
                    self.assertEqual(words & {"larvo", "raŭpo"}, {question["prompt"]})

        # The same pair in a four-entry pool is playable together only in
        # languages where the translations disambiguate the two words.
        entries = [
            VocabEntry(word, label, 1, "noun", i)
            for i, (word, label) in enumerate([
                ("larvo", "a"), ("raŭpo", "b"), ("pordo", "c"), ("hundo", "d"),
            ])
        ]
        for lang, expected in (("ja", 4), ("zh", 4), ("ko", 2)):
            group = Group("sample", "noun", [], 4, entries, target_lang=lang)
            rng = random.Random(1)
            questions = build_questions_for_group(group, rng, min_options=4)
            self.assertEqual(len(questions), expected)
            for _ in range(10):
                question = build_question([group], rng, min_options=4)
                self.assertEqual(len(question["options"]), 4)
                if lang == "ko":
                    self.assertIn(question["prompt"], ("pordo", "hundo"))

    def test_reviewed_synonyms_remain_playable_in_each_language(self):
        pairs = (("komentarii", "komenti"), ("pland/umo", "plando"), ("proletario", "proleto"))
        for pair, lang, identical in product(pairs, ("ja", "zh", "ko"), (False, True)):
            with self.subTest(pair=pair, lang=lang, identical=identical):
                words = [*pair, "a", "b", "c"]
                entries = [
                    VocabEntry(word, pair[0] if identical and word in pair else word, 1, "other", i)
                    for i, word in enumerate(words)
                ]
                group = Group("sample", "other", [], len(entries), entries, target_lang=lang)
                questions = build_questions_for_group(group, random.Random(1), min_options=4)
                self.assertCountEqual([q["prompt"] for q in questions], words)
                for question in questions:
                    options = question["options"]
                    prompt = question["prompt"]
                    self.assertEqual(len({o["japanese"] for o in options}), 4)
                    self.assertEqual(options[question["answer_index"]]["esperanto"], prompt)
                    if prompt in pair:
                        self.assertCountEqual([o["esperanto"] for o in options], [prompt, "a", "b", "c"])

    def test_empty_or_ambiguous_group_cannot_force_invalid_options(self):
        entries = [VocabEntry(word, word, 1, "other", i) for i, word in enumerate(["ha", "ha!"])]
        group = Group("sample", "other", [], 2, entries)
        self.assertEqual(build_questions_for_group(group, random.Random(1)), [])
        with self.assertRaisesRegex(ValueError, "distinct options"):
            build_question([group], random.Random(1))


if __name__ == "__main__":
    unittest.main()
