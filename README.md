# 📊 Prototype Pembelajaran TIN60202 — Ilmu & Analitika Data

Selamat datang di prototype aplikasi interaktif untuk mata kuliah **Ilmu dan Analitika Data**. Aplikasi ini dirancang untuk membantu mahasiswa memahami alur proses data science dari hulu ke hilir secara praktis.

## 🚀 Fitur Utama
Aplikasi ini terbagi menjadi 8 modul interaktif:
1.  **Framing**: Mendefinisikan masalah bisnis ke masalah data.
2.  **Cleaning**: Menangani missing values dan outliers.
3.  **SQL Playground**: Mengolah data menggunakan SQL (DuckDB).
4.  **EDA**: Eksplorasi visual dan korelasi data.
5.  **Storytelling**: Visualisasi tren dan dashboard produksi.
6.  **Modeling**: Melatih model Regresi dan Klasifikasi.
7.  **Evaluation**: Mengukur akurasi dan performa model.
8.  **Ethics**: Analisis keadilan (Fairness) dan Model Card.

## 🛠️ Cara Menjalankan Lokal (PC/Laptop)
Jika Anda ingin menjalankan aplikasi ini di komputer sendiri:
1.  **Instal Python** (versi 3.9 atau lebih baru).
2.  **Download Repo** ini ke folder kerja Anda.
3.  **Instal Library** yang dibutuhkan:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Jalankan Aplikasi**:
    ```bash
    streamlit run Home.py
    ```

## ☁️ Deployment ke Streamlit Cloud
Jika Anda adalah pengajar (Bang Ardi) dan ingin membagikan link publik ke mahasiswa:
1.  Upload seluruh folder project ini ke **GitHub Repository**.
2.  Buka [share.streamlit.io](https://share.streamlit.io/).
3.  Login menggunakan akun GitHub.
4.  Pilih repository tersebut dan main file: **`Home.py`**.
5.  Klik **Deploy!** Link publik akan segera tersedia.

## 👨‍🏫 Panduan Singkat untuk Mahasiswa
- Gunakan sidebar di sebelah kiri untuk berpindah modul.
- Pastikan kalian melatih model di **Modul 06** sebelum mencoba evaluasi di **Modul 07**.
- Perhatikan bagian **Insight Panel** di setiap halaman untuk memahami makna hasil visualisasi.

---
*Dikembangkan menggunakan Antigravity (Execution Engine) untuk TIN60202.*
