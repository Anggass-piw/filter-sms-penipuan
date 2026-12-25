# filter-sms-penipuan

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Digital%2C%20NLP%20%26%20Keamanan-A855F7?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Filter SMS penipuan Bahasa Indonesia: normalisasi slang, ekstraksi fitur bahaya, TF-IDF + Naive Bayes, antarmuka klasifikasi, dan unit test contoh.

![Preview filter-sms-penipuan](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
