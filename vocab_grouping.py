import json
import math
import random
import re
from copy import copy
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import pandas as pd

from data_sources import VOCAB_CSV


# -------- パラメータ --------
# ランダムシードは 1〜8192 に丸める。PC版とスマホ版で同じグループ内容にするため、
# グループ分割にはPython標準乱数ではなくJS版と同じmulberry32を使う。
DEFAULT_SEED = 1
SEED_MIN = 1
SEED_MAX = 8192
UINT32_MASK = 0xFFFFFFFF
UINT32_SIZE = 4294967296


def clamp_seed(seed: int, fallback: int = DEFAULT_SEED) -> int:
    try:
        parsed = int(seed)
    except (TypeError, ValueError):
        parsed = fallback
    return max(SEED_MIN, min(SEED_MAX, parsed))


class Mulberry32:
    def __init__(self, seed: int):
        self.state = clamp_seed(seed) & UINT32_MASK

    def random(self) -> float:
        self.state = (self.state + 0x6D2B79F5) & UINT32_MASK
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & UINT32_MASK
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & UINT32_MASK)) & UINT32_MASK
        return ((t ^ (t >> 14)) & UINT32_MASK) / UINT32_SIZE

    def shuffle(self, items: List) -> None:
        for index in range(len(items) - 1, 0, -1):
            swap_index = int(self.random() * (index + 1))
            items[index], items[swap_index] = items[swap_index], items[index]


# -------- 品詞判定ロジック --------
# エスペラントの語尾規則＋例外リストで分類する。
PERSONAL_PRONOUNS = {"mi", "vi", "li", "ŝi", "ĝi", "ni", "ili", "oni", "ci"}
PRONOUNS = {"oni", "si", "mem"}
CORRELATIVE_PREFIXES = ["ki", "ti", "i", "neni", "ĉi"]
CORRELATIVE_SUFFIXES = ["u", "o", "a", "e", "al", "am", "el", "om", "es"]
CORRELATIVE_SPECIAL = {"ĉi", "ĉiuj", "ĉiu"}
PREPOSITIONS = {
    "al",
    "da",
    "de",
    "disde",
    "el",
    "ekster",
    "ĝis",
    "je",
    "inter",
    "kontraŭ",
    "kun",
    "laŭ",
    "malgraŭ",
    "per",
    "po",
    "por",
    "post",
    "pri",
    "pro",
    "sen",
    "sub",
    "super",
    "sur",
    "tra",
    "trans",
    "ĉe",
    "ĉirkaŭ",
    "antaŭ",
    "apud",
    "eksteren",
    "interne",
    "preter",
    "en",
    "anstataŭ",
    "krom",
    "malantaŭ",
}
CONJUNCTIONS = {
    "kaj",
    "aŭ",
    "sed",
    "se",
    "ĉar",
    "ke",
    "do",
    "tamen",
    "kvankam",
    "ol",
    "ĉu",
    "kvazaŭ",
    "dum",
    "nek",
    "tial",
}
BARE_ADVERBS = {
    "jes",
    "ne",
    "nun",
    "tre",
    "pli",
    "plej",
    "jen",
    "ja",
    "preskaŭ",
    "baldaŭ",
    "hieraŭ",
    "morgaŭ",
    "ĉiam",
    "neniam",
    "foje",
    "refoje",
    "ankoraŭ",
    "tuj",
    "jam",
    "eĉ",
    "apenaŭ",
    "for",
    "tie",
    "tie ĉi",
    "ĉie",
    "sekve",
    "multe",
    "iom",
    "iomete",
    "sufiĉe",
    "egale",
    "kune",
    "aparte",
    "tute",
    "parte",
    "rekte",
    "malrekte",
    "denove",
    "pli-malpli",
    "proksime",
    "malproksime",
    "bone",
    "malbone",
    "ajn",
    "ankaŭ",
    "nur",
    "des",
    "hodiaŭ",
    "almenaŭ",
    "adiaŭ",
}
NUMERALS = {
    "nul",
    "nulo",
    "unu",
    "du",
    "tri",
    "kvar",
    "kvin",
    "ses",
    "sep",
    "ok",
    "naŭ",
    "dek",
    "cent",
    "mil",
    "miliono",
    "miliardo",
    "ducent",
    "tricent",
}


# (旧グループの抽選に使う品詞, 教材で使う正しい品詞)。
# 旧品詞を残す理由は、1語の移動でも後続グループの乱数列がずれるため。
POS_CORRECTIONS = {
    "ju": ("verb", "bare_adverb"),
    "plu": ("verb", "bare_adverb"),
    "ĵus": ("verb", "bare_adverb"),
    "tro": ("noun", "bare_adverb"),
    "minus": ("verb", "conjunction"),
    "plus": ("verb", "conjunction"),
    "la": ("adjective", "other"),
    "nu": ("verb", "other"),
    "bis": ("verb", "other"),
    "fi": ("verb", "other"),
    "ha": ("adjective", "other"),
    "he": ("adverb", "other"),
    "ve": ("adverb", "other"),
    "de/teni (sin)": ("other", "verb"),
}


def previous_pos(word: str) -> Optional[str]:
    correction = POS_CORRECTIONS.get(word.strip().lower())
    return correction[0] if correction else None


def strip_plural_accusative(word: str) -> str:
    base = word
    while base.endswith(("j", "n")):
        base = base[:-1]
    return base


def is_correlative(word: str) -> bool:
    for prefix in CORRELATIVE_PREFIXES:
        for suffix in CORRELATIVE_SUFFIXES:
            if word == f"{prefix}{suffix}":
                return True
    return False


def classify_pos(word: str) -> str:
    w = word.strip().lower()
    if not w:
        return "unknown"
    if w in POS_CORRECTIONS:
        return POS_CORRECTIONS[w][1]

    if w.startswith("-") and w.endswith("-"):
        return "suffix"
    if w.startswith("-"):
        return "suffix"
    if w.endswith("-"):
        return "prefix"

    if w in CORRELATIVE_SPECIAL or is_correlative(w):
        return "correlative"
    if w in PERSONAL_PRONOUNS:
        return "personal_pronoun"
    if w in PRONOUNS:
        return "pronoun"
    if w.isdigit() or w in NUMERALS or re.match(
        # 数詞の語根（および合成）に文法語尾が付いた形だけを数詞とみなす。
        # 旧パターン [a-zĉĝĥĵŝŭ]* は語根で始まる任意の語（okulo, trinki,
        # oktobro, centro など）を数詞へ誤分類していたため、語尾を限定して厳格化する。
        r"^(?:unu|du|tri|kvar|kvin|ses|sep|ok|naŭ|dek|cent|mil)+(?:a|o|aj|oj|an|on|ajn|ojn)?$",
        w,
    ):
        return "numeral"
    if w in PREPOSITIONS:
        return "preposition"
    if w in CONJUNCTIONS:
        return "conjunction"
    if w in BARE_ADVERBS:
        return "bare_adverb"

    base = strip_plural_accusative(w)
    if base.endswith("e"):
        return "adverb"
    if any(base.endswith(end) for end in ("as", "is", "os", "us", "u", "i")):
        return "verb"
    if base.endswith("a"):
        return "adjective"
    if base.endswith("o"):
        return "noun"

    return "other"


# -------- データ構造 --------
@dataclass
class VocabEntry:
    esperanto: str
    japanese: str
    unified_level: float
    pos: str
    source_index: int
    audio_key: Optional[str] = None  # 音声ファイル lookup 用のキー（任意）


@dataclass
class Group:
    id: str
    pos: str
    stages: List[str]
    size: int
    entries: List[VocabEntry]
    target_lang: str = "ja"


# -------- 分配のユーティリティ --------
def allocate_by_ratio(total: int, weights: Sequence[int]) -> List[int]:
    """
    total 個を weights の比率に従って整数配分する。
    端数は小数部の大きい順に 1 ずつ再配分する。
    """
    if total <= 0:
        return [0 for _ in weights]

    total_weight = sum(weights)
    raw = [total * w / total_weight for w in weights]
    floors = [math.floor(x) for x in raw]
    remainder = total - sum(floors)

    order = sorted(range(len(weights)), key=lambda i: raw[i] - floors[i], reverse=True)
    for i in range(remainder):
        floors[order[i % len(order)]] += 1
    return floors


def even_chunks(items: List[VocabEntry], parts: int) -> List[List[VocabEntry]]:
    """parts 個にできるだけ均等に分割する（差は最大1）。"""
    if parts <= 0:
        return [items]
    base, extra = divmod(len(items), parts)
    chunks = []
    cursor = 0
    for i in range(parts):
        size = base + (1 if i < extra else 0)
        chunks.append(items[cursor : cursor + size])
        cursor += size
    return chunks


def choose_group_count(total: int) -> int:
    """20〜30語の範囲になるようなグループ数を選択する。"""
    if total <= 30:
        return 1
    if 31 <= total <= 39:
        return 2

    lower = math.ceil(total / 30)
    upper = max(lower, math.floor(total / 20))
    target = 25
    candidates = list(range(lower, upper + 1))
    return min(candidates, key=lambda g: abs(total / g - target))


# -------- コア処理 --------
def load_vocab(
    csv_path: Path,
    audio_key_fn: Optional[Callable[[str], str]] = None,
    translation_column: str = "Japanese_Trans",
) -> List[VocabEntry]:
    df = pd.read_csv(csv_path)
    required_columns = ["Esperanto", "Unified_Level", translation_column]
    missing_columns = [c for c in required_columns if c not in df.columns]
    if missing_columns:
        raise KeyError(
            f"Missing columns {missing_columns} in {csv_path}. "
            f"Available columns: {', '.join(map(str, df.columns))}"
        )
    entries: List[VocabEntry] = []
    for idx, row in df.iterrows():
        eo_raw = row.get("Esperanto")
        tr_raw = row.get(translation_column)
        level_raw = row.get("Unified_Level")

        if pd.isna(eo_raw) or pd.isna(tr_raw) or pd.isna(level_raw):
            continue

        eo = str(eo_raw).strip()
        ja = str(tr_raw).strip()
        if not eo or not ja:
            continue

        try:
            level = float(level_raw)
        except (TypeError, ValueError):
            continue
        if not math.isfinite(level):
            continue

        pos = classify_pos(eo)
        audio_key = audio_key_fn(eo) if audio_key_fn else None
        entries.append(
            VocabEntry(
                esperanto=eo,
                japanese=ja,
                unified_level=level,
                pos=pos,
                source_index=idx,
                audio_key=audio_key,
            )
        )
    return entries


def split_by_level(entries: List[VocabEntry]) -> Dict[str, List[VocabEntry]]:
    """
    品詞ごとの語彙を Unified_Level 昇順に並べ、
    55:65:120 の比率で 初級/中級/上級 に分ける。
    """
    sorted_entries = sorted(entries, key=lambda e: e.unified_level)
    counts = allocate_by_ratio(len(entries), [55, 65, 120])
    beginner, intermediate, advanced = counts
    buckets: Dict[str, List[VocabEntry]] = {
        "beginner": sorted_entries[:beginner],
        "intermediate": sorted_entries[beginner : beginner + intermediate],
        "advanced": sorted_entries[beginner + intermediate :],
    }
    return buckets


def build_sublevels(
    buckets: Dict[str, List[VocabEntry]]
) -> List[Tuple[List[str], List[VocabEntry]]]:
    """
    初級/中級/上級をそれぞれ 3/3/6 の等分サブレベルに分け、
    レベル順のリストとして返す（ラベルは ["beginner_1", ...] など）。
    """
    ordered: List[Tuple[List[str], List[VocabEntry]]] = []
    for stage, parts in [("beginner", 3), ("intermediate", 3), ("advanced", 6)]:
        sub_chunks = even_chunks(buckets.get(stage, []), parts)
        for idx, chunk in enumerate(sub_chunks, start=1):
            if not chunk:
                continue
            ordered.append(([f"{stage}_{idx}"], list(chunk)))
    return ordered


def merge_small_sublevels(
    sublevels: List[Tuple[List[str], List[VocabEntry]]]
) -> List[Tuple[List[str], List[VocabEntry]]]:
    """
    語数が20未満のサブレベルは隣接サブレベルと結合。
    すべて結合しても20未満ならそのまま返す。
    """
    if not sublevels:
        return []

    merged: List[Tuple[List[str], List[VocabEntry]]] = []
    current_labels, current_words = sublevels[0]

    for labels, words in sublevels[1:]:
        if len(current_words) < 20:
            current_labels += labels
            current_words += words
            continue

        merged.append((current_labels, current_words))
        current_labels, current_words = labels, words

    if len(current_words) < 20 and merged:
        prev_labels, prev_words = merged.pop()
        prev_labels += current_labels
        prev_words += current_words
        merged.append((prev_labels, prev_words))
    else:
        merged.append((current_labels, current_words))

    return merged


def split_into_groups(labels: List[str], words: List[VocabEntry], pos: str, rng) -> List[Group]:
    rng.shuffle(words)
    total = len(words)
    groups: List[Group] = []

    if total < 20:
        group_sizes = [total]
    elif total <= 30:
        group_sizes = [total]
    elif 31 <= total <= 39:
        half = total // 2
        group_sizes = [half, total - half]
    else:
        count = choose_group_count(total)
        base, extra = divmod(total, count)
        group_sizes = [base + (1 if i < extra else 0) for i in range(count)]

    cursor = 0
    for idx, size in enumerate(group_sizes, start=1):
        slice_words = words[cursor : cursor + size]
        cursor += size
        group_id = f"{pos}:{'+'.join(labels)}:g{idx}"
        groups.append(
            Group(
                id=group_id,
                pos=pos,
                stages=labels,
                size=len(slice_words),
                entries=slice_words,
            )
        )
    return groups


def _group_pos(entry: VocabEntry) -> str:
    return "pronoun" if entry.pos == "personal_pronoun" else entry.pos


def _move_reclassified_entries(groups: List[Group]) -> None:
    """抽選後に対象語だけを移し、それ以外の所属・並び・グループIDを維持する。"""
    moved = []
    for group in groups:
        remaining = []
        for entry in group.entries:
            if _group_pos(entry) == group.pos:
                remaining.append(entry)
            else:
                moved.append(entry)
        group.entries = remaining

    # 同じ品詞の中で最も近い難易度の語がある組を選ぶ。同距離なら少人数の組を優先。
    for entry in moved:
        candidates = (g for g in groups if g.pos == _group_pos(entry))
        target = min(candidates, key=lambda g: (
            min((abs(e.unified_level - entry.unified_level) for e in g.entries), default=math.inf),
            len(g.entries),
        ))
        target.entries.append(entry)


def build_groups(
    csv_path: Path,
    seed: int = DEFAULT_SEED,
    audio_key_fn: Optional[Callable[[str], str]] = None,
    translation_column: str = "Japanese_Trans",
) -> List[Group]:
    rng = Mulberry32(seed)
    entries = load_vocab(
        csv_path,
        audio_key_fn=audio_key_fn,
        translation_column=translation_column,
    )

    groups: List[Group] = []
    by_pos: Dict[str, List[VocabEntry]] = {}
    # 一部の品詞しかない独自CSVでは、移動元・先に既存の語が揃う場合のみ旧抽選を使う。
    stable = {_group_pos(e) for e in entries if not previous_pos(e.esperanto)}
    for entry in entries:
        pos_key = _group_pos(entry)
        previous = previous_pos(entry.esperanto)
        if previous in stable and pos_key in stable:
            pos_key = previous
        by_pos.setdefault(pos_key, []).append(entry)

    for pos, items in by_pos.items():
        level_buckets = split_by_level(items)
        sublevels = build_sublevels(level_buckets)
        merged = merge_small_sublevels(sublevels)
        for labels, words in merged:
            groups.extend(split_into_groups(labels, words, pos, rng))

    _move_reclassified_entries(groups)
    target_lang = {"Japanese_Trans": "ja", "Chinese_Trans": "zh", "Korean_Trans": "ko"}.get(
        translation_column, "ja"
    )
    for group in groups:
        group.size = len(group.entries)
        group.target_lang = target_lang
    return groups


# -------- 出題ロジック --------
# Use headwords rather than CSV positions. Both the mobile data builder and
# the Python quiz use this list, including when the CSV is reordered.
_ALL_LANGUAGES = ("ja", "zh", "ko")
_AMBIGUOUS_VOCAB_PAIRS = (
    ("kemio", "ĥemio", ("ja",)),  # identical labels already guard zh and ko
    ("groto", "kaverno", _ALL_LANGUAGES),
    ("larvo", "raŭpo", ("ko",)),
    ("palto", "surtuto", ("ja", "zh")),
    ("brili", "lumi", ("ko",)),
    ("kesto", "skatolo", ("ja", "ko")),
    ("komentarii", "komenti", _ALL_LANGUAGES),
    ("pland/umo", "plando", _ALL_LANGUAGES),
    ("proletario", "proleto", _ALL_LANGUAGES),
    ("fi", "fi!", _ALL_LANGUAGES),
    ("ha", "ha!", _ALL_LANGUAGES),
    ("he", "he!", _ALL_LANGUAGES),
    ("ho", "ho!", _ALL_LANGUAGES),
    ("ve", "ve!", _ALL_LANGUAGES),
)


def vocab_exclusions(word: str) -> Dict[str, List[str]]:
    """List other valid answers for this headword, by translation language."""
    result: Dict[str, List[str]] = {}
    for a, b, languages in _AMBIGUOUS_VOCAB_PAIRS:
        if word in (a, b):
            for language in languages:
                result.setdefault(language, []).append(b if word == a else a)
    return result


def _question_for_entry(
    group: Group,
    correct: VocabEntry,
    rng: random.Random,
    min_options: int,
    max_options: int,
) -> Optional[Dict]:
    # Keep both displayed columns unique, regardless of the quiz direction.
    seen_ja = {correct.japanese}
    seen_eo = {correct.esperanto}
    pool = []
    for entry in group.entries:
        if entry.japanese in seen_ja or entry.esperanto in seen_eo:
            continue
        seen_ja.add(entry.japanese)
        seen_eo.add(entry.esperanto)
        pool.append(entry)

    excluded = vocab_exclusions(correct.esperanto).get(group.target_lang, ())
    size = min(max_options - 1, len(pool))
    wrong = [e for e in rng.sample(pool, size) if e.esperanto not in excluded]
    if len(wrong) < size:
        # Draw replacement options without changing the seed sequence for
        # subsequent questions when the number of choices stays the same.
        reserve = [e for e in pool if e.esperanto not in excluded and e not in wrong]
        wrong.extend(copy(rng).sample(reserve, min(size - len(wrong), len(reserve))))
    options = wrong + [correct]
    if len(options) < min_options:
        return None
    rng.shuffle(options)
    return {
        "group_id": group.id,
        "pos": group.pos,
        "stages": group.stages,
        "prompt": correct.esperanto,
        "answer_index": options.index(correct),
        "options": [
            {
                "japanese": opt.japanese,
                "esperanto": opt.esperanto,
                "audio_key": opt.audio_key,
            }
            for opt in options
        ],
    }


def build_question(
    groups: Sequence[Group],
    rng: Optional[random.Random] = None,
    min_options: int = 2,
    max_options: int = 4,
) -> Dict:
    """同じグループで異なる選択肢を min_options 個以上用意できる問題を1問返す。"""
    rng = rng or random.Random()
    eligible = [g for g in groups if len(g.entries) >= min_options]
    if not eligible:
        raise ValueError("No group has enough entries.")
    while eligible:
        group = rng.choice(eligible)
        candidates = list(group.entries)
        while candidates:
            correct = rng.choice(candidates)
            question = _question_for_entry(group, correct, rng, min_options, max_options)
            if question is not None:
                return question
            candidates.remove(correct)
        eligible.remove(group)
    raise ValueError("No group has enough distinct options.")


# -------- CLI 便利コマンド --------
def save_groups_json(groups: List[Group], path: Path) -> None:
    payload = [
        {
            "id": g.id,
            "pos": g.pos,
            "stages": g.stages,
            "size": g.size,
            "entries": [
                {
                    "esperanto": e.esperanto,
                    "japanese": e.japanese,
                    "unified_level": e.unified_level,
                    "pos": e.pos,
                    "audio_key": e.audio_key,
                }
                for e in g.entries
            ],
        }
        for g in groups
    ]
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def _default_audio_key(word: str) -> str:
    eo_to_ascii = str.maketrans(
        {
            "ĉ": "cx",
            "ĝ": "gx",
            "ĥ": "hx",
            "ĵ": "jx",
            "ŝ": "sx",
            "ŭ": "ux",
            "Ĉ": "Cx",
            "Ĝ": "Gx",
            "Ĥ": "Hx",
            "Ĵ": "Jx",
            "Ŝ": "Sx",
            "Ŭ": "Ux",
        }
    )
    ascii_word = word.translate(eo_to_ascii)
    safe = re.sub(r"[^0-9A-Za-z_]+", "_", ascii_word.strip()) or "untitled"
    return safe.lower().strip("_")


def build_questions_for_group(
    group: Group,
    rng: Optional[random.Random] = None,
    min_options: int = 2,
    max_options: int = 4,
) -> List[Dict]:
    """
    1グループ内の全単語を1回ずつ出題するための質問リストを作成する。
    小規模グループ（例: 2語）でも min_options を満たせば生成。
    """
    rng = rng or random.Random()
    if len(group.entries) < min_options:
        return []

    questions = []
    entries = list(group.entries)
    rng.shuffle(entries)
    for correct in entries:
        question = _question_for_entry(group, correct, rng, min_options, max_options)
        if question is not None:
            questions.append(question)
    return questions


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Build groupings and demo a quiz item."
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=VOCAB_CSV,
        help="Path to the vocabulary CSV.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help="Random seed (1-8192 recommended).",
    )
    parser.add_argument(
        "--dump",
        type=Path,
        help="Optional path to write grouped JSON.",
    )
    args = parser.parse_args()

    groups = build_groups(args.csv, seed=args.seed, audio_key_fn=_default_audio_key)
    print(f"Generated {len(groups)} groups with seed={args.seed}.")
    for g in sorted(groups, key=lambda x: x.id)[:5]:
        print(f" - {g.id}: {g.size} items")

    question = build_question(groups, rng=random.Random(args.seed + 1))
    print("\nSample question:")
    print(json.dumps(question, ensure_ascii=False, indent=2))

    if args.dump:
        save_groups_json(groups, args.dump)
        print(f"Saved groups to {args.dump}")


if __name__ == "__main__":
    main()
