"""Normalisasi teks SMS Indonesia: slang, ejaan tidak baku, dan ekstraksi fitur bahaya."""
import re

SLANG = {"gw": "saya", "gue": "saya", "sy": "saya", "aq": "saya", "aku": "saya", "ga": "tidak", "gak": "tidak", "gk": "tidak",
         "tdk": "tidak", "dgn": "dengan", "yg": "yang", "utk": "untuk", "krn": "karena", "aja": "saja", "aj": "saja",
         "hub": "hubungi", "tlp": "telepon", "no": "nomor", "rek": "rekening", "pake": "pakai", "dpt": "dapat",
         "bgt": "banget", "skrg": "sekarang", "blm": "belum", "udh": "sudah", "udah": "sudah", "bkn": "bukan",
         "kmrn": "kemarin", "besok": "besok", "bsk": "besok", "wa": "whatsapp", "clk": "klik", "secc": "sedang",
         "hadiah": "hadiah", "menang": "menang", "uang": "uang", "atm": "atm", "pin": "pin", "otp": "otp"}
URGENT_WORDS = ["segera", "sekarang", "hari ini", "blokir", "diblokir", "dibekukan", "terakhir", "sebelum", "mendesak", "tap", "batas"]
REWARD_WORDS = ["hadiah", "menang", "pemenang", "undian", "bonus", "cashback", "gratis", "prize"]
MONEY_RE = re.compile(r"(rp\.?\s?[\d.,]+|\d+\s?(juta|jt|ribu|rb))", re.I)
PHONE_RE = re.compile(r"(\+?62|0)8\d{8,11}")
URL_RE = re.compile(r"(https?://\S+|www\.\S+|\b[a-z0-9-]+\.(com|net|id|link|xyz|top|vip|me|ly)\b)", re.I)


def normalize_text(text):
    t = str(text).lower()
    t = re.sub(r"https?://\S+|www\.\S+", " url ", t)
    t = re.sub(r"\b(.)\1{2,}\b", r"\1\1", t)
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    tokens = [SLANG.get(w, w) for w in t.split()]
    return " ".join(tokens)


def extract_features(text):
    raw = str(text)
    low = raw.lower()
    return {"has_link": int(bool(URL_RE.search(raw))), "has_phone": int(bool(PHONE_RE.search(raw))),
            "has_money": int(bool(MONEY_RE.search(raw))), "has_urgent": int(any(w in low for w in URGENT_WORDS)),
            "has_reward": int(any(w in low for w in REWARD_WORDS)),
            "has_otp_request": int(any(w in low for w in ["otp", "pin", "kode verifikasi"]) and any(w in low for w in ["kirim", "sebutkan", "berikan", "bagikan"])),
            "exclamations": raw.count("!")}


def tokenize(text):
    return normalize_text(text).split()


if __name__ == "__main__":
    s = "SELAMAT! Anda menang hadiah Rp10.000.000, hub WA 081234567890 segera!"
    print(normalize_text(s))
    print(extract_features(s))
