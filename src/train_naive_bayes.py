"""Latih filter SMS penipuan: TF-IDF + Multinomial Naive Bayes."""
import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from normalize_slang import normalize_text

ROOT = Path(__file__).resolve().parents[1]


def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=normalize_text, ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
        ("nb", MultinomialNB(alpha=0.3)),
    ])


def train(seed=42, test_size=0.2):
    df = pd.read_csv(ROOT / "data/sms_spam_id.csv")
    Xtr, Xte, ytr, yte = train_test_split(df["text"], df["label"], test_size=test_size, random_state=seed, stratify=df["label"])
    pipe = build_pipeline().fit(Xtr, ytr)
    pred = pipe.predict(Xte)
    metrics = {"accuracy": round(float(accuracy_score(yte, pred)), 4),
               "precision_spam": round(float(precision_score(yte, pred, pos_label="spam")), 4),
               "recall_spam": round(float(recall_score(yte, pred, pos_label="spam")), 4),
               "f1_spam": round(float(f1_score(yte, pred, pos_label="spam")), 4),
               "confusion_matrix": confusion_matrix(yte, pred, labels=["ham", "spam"]).tolist(),
               "n_train": int(len(Xtr)), "n_test": int(len(Xte))}
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump({"pipeline": pipe, "labels": ["ham", "spam"]}, ROOT / "models/nb_model.joblib")
    (ROOT / "models/metrics.json").write_text(json.dumps(metrics, indent=2))
    return pipe, metrics


if __name__ == "__main__":
    pipe, metrics = train()
    print("metrik:", {k: v for k, v in metrics.items() if k != "n_test"})
    print(classification_report(["ham", "spam"], ["ham", "spam"], zero_division=0) if False else "")
