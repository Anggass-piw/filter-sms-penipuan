"""Klasifikasi SMS penipuan (spam) memakai model Naive Bayes terlatih."""
from pathlib import Path
import joblib
from normalize_slang import extract_features, normalize_text

ROOT = Path(__file__).resolve().parents[1]
_BUNDLE = None


def load_model(path=ROOT / "models/nb_model.joblib"):
    global _BUNDLE
    if _BUNDLE is None:
        _BUNDLE = joblib.load(path)
    return _BUNDLE


def classify_sms(text, bundle=None):
    bundle = bundle or load_model()
    pipe = bundle["pipeline"]
    proba = pipe.predict_proba([text])[0]
    spam_idx = list(pipe.classes_).index("spam") if hasattr(pipe, "classes_") else 1
    label = "spam" if proba[spam_idx] >= 0.5 else "ham"
    return {"text": text, "label": label, "prob_spam": round(float(proba[spam_idx]), 4),
            "fitur": extract_features(text), "normalized": normalize_text(text)}


if __name__ == "__main__":
    samples = [
        "Selamat! Anda memenangkan hadiah Rp10.000.000, hubungi 081234567890 segera!",
        "Besok rapat pukul 09.00 di ruang rapat lantai 3 ya, jangan lupa.",
        "Mohon maaf pak, transfernya saya lakukan besok pagi setelah gajian.",
        "PIN ATM Anda akan diblokir hari ini, kirim OTP ke 085712345678 sekarang juga!",
    ]
    for r in map(classify_sms, samples):
        print(f"[{r['label']}] p_spam={r['prob_spam']:.3f} | {r['text'][:65]}")
