import csv
import unittest

from data_sources import PHRASE_CSV
from phrase_readings import READINGS, phrase_reading
from tools import build_mobile_data, reconcile_phrase_audio_rhvoice, validate_mobile_assets
from tools.verify_spomenka_audio import phrase_items


class PhraseReadingTests(unittest.TestCase):
    def test_only_exact_matches_are_expanded(self):
        self.assertEqual(phrase_reading("Pordegoj 1-32"), "Pordegoj de unu ĝis tridek du")
        self.assertEqual(phrase_reading("Pordegoj 1-33"), "Pordegoj 1-33")
        self.assertEqual(phrase_reading("Estas 22°C"), "Estas dudek du celsiaj gradoj")
        self.assertEqual(phrase_reading("Estas 23°C"), "Estas 23°C")

    def test_display_key_and_spoken_text_agree(self):
        with PHRASE_CSV.open(encoding="utf-8-sig", newline="") as f:
            displays = {int(row["PhraseID"]): row["Esperanto"] for row in csv.DictReader(f)}
        entries = {row["id"]: row for row in build_mobile_data.build_sentence_payload()["entries"]}
        self.assertEqual(set(READINGS) - set(displays.values()), set())
        for item in phrase_items():
            pid = int(item.item_id)
            display = displays[pid]
            with self.subTest(pid=pid):
                self.assertEqual(entries[pid]["eo"], display)
                self.assertEqual(entries[pid]["audioKey"], item.key)
                self.assertEqual(item.text, READINGS.get(display, display))
                self.assertEqual(validate_mobile_assets.phrase_audio_key(pid, display), item.key)
                self.assertEqual(reconcile_phrase_audio_rhvoice.phrase_audio_key(pid, display), item.key)
                self.assertTrue(item.root_audio.is_file() and item.mobile_audio.is_file())
