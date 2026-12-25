# filter-sms-penipuan

Filter SMS penipuan Bahasa Indonesia: normalisasi slang, ekstraksi fitur bahaya, TF-IDF + Naive Bayes, antarmuka klasifikasi, dan unit test contoh.

## Struktur Proyek

```
filter-sms-penipuan/
├── .gitignore
├── requirements.txt
├── data/
│   ├── sms_spam_id.csv
├── src/
│   ├── classify.py
│   ├── normalize_slang.py
│   ├── train_naive_bayes.py
├── tests/
│   ├── test_samples.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/train_naive_bayes.py
python src/classify.py
python tests/test_samples.py
```

Model tersimpan di `models/nb_model.joblib`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
