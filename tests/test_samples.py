"""Contoh pengujian classifier SMS penipuan (jalankan: python tests/test_samples.py)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from classify import classify_sms
from normalize_slang import normalize_text


class TestNormalizeSlang(unittest.TestCase):
    def test_slang_dinormalisasi(self):
        out = normalize_text("gw gak bisa hub dia, tlp aja yg lain")
        self.assertIn("saya", out); self.assertIn("tidak", out); self.assertIn("hubungi", out)

    def test_huruf_berulang(self):
        self.assertEqual(normalize_text("menangngg!!!"), "menangngg")


class TestFilterSMS(unittest.TestCase):
    def test_spam_hadiah(self):
        r = classify_sms("SELAMAT! Anda menang hadiah Rp50.000.000, hubungi 081234567890 segera sebelum hangus!")
        self.assertEqual(r["label"], "spam")
        self.assertGreater(r["prob_spam"], 0.7)

    def test_spam_phishing(self):
        r = classify_sms("PIN ATM Anda akan diblokir, kirim OTP dan data rekening ke 085711112222 sekarang!")
        self.assertEqual(r["label"], "spam")

    def test_ham_rapat(self):
        r = classify_sms("Besok rapat jam 9 di ruang 3, jangan lupa bawa laporan bulanan ya")
        self.assertEqual(r["label"], "ham")
        self.assertLess(r["prob_spam"], 0.4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
