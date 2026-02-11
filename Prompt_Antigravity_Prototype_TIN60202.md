# Prompt Antigravity — Prototype Aplikasi Pembelajaran (TIN60202 Ilmu & Analitika Data)  
**Mode:** Context7 + UI/UX Pro Max  
**Tujuan:** menghasilkan aplikasi/prototype yang dapat **langsung dilihat mahasiswa** (web link) untuk memvisualkan “proses” tiap teori/topik (data → cleaning → SQL → EDA → viz → modeling → evaluation → ethics).

---

## 0) Cara pakai dokumen ini (untuk Bang Ardi)
- Jalankan **tahap per tahap** (Stage 1 → Stage 8).
- Setiap stage di bawah berisi **PROMPT SIAP PASTE** ke Antigravity.
- Jangan lompat stage: output Stage n menjadi input Stage n+1.
- Jika Antigravity bertanya hal yang sudah jelas, jawab singkat dan arahkan kembali ke deliverable stage.

---

# Stage Plan (Ringkas)
1. **Scope & Acceptance Criteria** (apa yang harus jadi, batasan, deliverable final, mode demo)
2. **UI/UX System** (design system, IA, komponen, microcopy, a11y)
3. **Data & Modul Teori** (dataset, mapping modul ↔ teori ↔ interaksi)
4. **Architecture & Scaffold** (repo, dependencies, struktur halaman)
5. **Build Module Pages** (implement tiap modul + widget)
6. **QA & Pedagogy Pass** (cek konsep, edge case, usability, performance)
7. **Deployment & Sharing** (hosting + link + cara run lokal)
8. **Demo Script untuk Kelas** (alur 10–15 menit untuk presentasi)

---

# Context7 — Guardrails Wajib (Tempel di awal setiap chat ke Antigravity)
> Anda adalah “Execution Engine” (Antigravity) yang membangun prototype.  
> Saya (Bang Ardi) adalah “Governor/Controller”.  
> Anda TIDAK menulis atau membangun secara acak.  
> Anda bekerja **bertahap**, tiap tahap punya output yang bisa diverifikasi.  
> Anda selalu menjaga konsistensi konsep antar modul dan mencegah leakage data.  
> Anda menerapkan skill: (1) concept linking, (2) educational UX, (3) visualization, (4) engineering, (5) ethics/fairness.  

---

# Stage 1 — Scope & Acceptance Criteria
## PROMPT (paste ke Antigravity)
**CONTEXT7 + UI/UX PRO MAX — STAGE 1 / SCOPE**

Anda membangun sebuah **prototype aplikasi pembelajaran** untuk mata kuliah **TIN60202 Ilmu dan Analitika Data**. Target: mahasiswa bisa membuka link aplikasi dan langsung “ngeh” alur proses untuk tiap teori/topik (tanpa baca dokumen panjang).

### A. Output utama (wajib)
1) Aplikasi web interaktif (prototype) dengan navigasi modul:  
- Home (course map)  
- Data & Problem Framing  
- Data Cleaning/ETL  
- SQL Query Playground  
- EDA  
- Visualization & Storytelling  
- Modeling (Reg + Class)  
- Evaluation (CV + Threshold)  
- Ethics (Fairness + Model Card)

2) Built-in dataset (bundled) + opsi upload dataset sendiri.  
3) “Theory Cards” ringkas untuk tiap modul (definisi, rumus minimal, interpretasi).  
4) “Try It” panel: mahasiswa melakukan aksi & melihat output langsung (table/chart/metric).  
5) Halaman “About / How to use” untuk dosen & mahasiswa.

### B. Tech constraint (pilih satu, jelaskan alasan)
- **Pilihan 1 (disarankan): Streamlit multi-page** dengan UI custom CSS + Plotly + scikit-learn + DuckDB.  
  Alasan: cepat deploy, interaktif, Python-native, cocok untuk kelas data.
- Pilihan 2: Next.js + backend API (lebih kompleks).

### C. UX requirement (UI/UX Pro Max)
- Layout profesional, rapi, modern; gunakan grid, whitespace, typography hierarki.
- Sidebar navigation + progress indicator modul.
- Komponen: dataset picker, parameter controls (slider/select), chart area, insight panel, “what this means”.
- Microcopy jelas bahasa Indonesia.
- A11y: kontras cukup, keyboard friendly, alt text.

### D. Acceptance criteria (wajib dibuat eksplisit)
Tulis daftar “Done = …” minimal 12 poin, mencakup:
- bisa run lokal 1 command,
- bisa deploy (public link),
- setiap modul punya 1 output interaktif,
- tidak ada leakage target → fitur,
- ada fairness summary minimal per shift/plant,
- ada model card generator.

### E. Pertanyaan input (maks 5)
Jika butuh info tambahan, ajukan maksimal 5 pertanyaan yang benar-benar krusial.  
Jika tidak, gunakan default berikut:
- Bahasa UI: Indonesia  
- Tema dataset: manufacturing quality (sesuai praktikum)  
- Target audiens: S1  
- Hosting target: Streamlit Community Cloud (default)  

**Deliverable Stage 1:**  
- 1 halaman dokumen: Scope + Tech choice + Acceptance criteria + daftar modul + pertanyaan (jika ada).

---

# Stage 2 — UI/UX System (Design System + IA)
## PROMPT
**CONTEXT7 + UI/UX PRO MAX — STAGE 2 / DESIGN SYSTEM & IA**

Bangun “UI Spec” untuk aplikasi:
1) Information Architecture (sitemap) + user flow 1–2 jalur utama.
2) Design system:
   - color tokens (primary/secondary/neutral; tidak perlu kode warna spesifik jika tidak yakin, tapi definisikan peran)
   - typography scale (H1/H2/body/caption)
   - spacing & grid rules
   - component library (cards, tabs, data table, chart container, callout, breadcrumb, stepper)
3) Microcopy: contoh teks tombol, label, helper text.
4) Error states: file upload gagal, dataset kosong, query SQL error, model training error.
5) A11y checklist (minimal 8 poin).

**Deliverable Stage 2:**  
- Dokumen UI Spec (markdown) siap jadi acuan implementasi.

---

# Stage 3 — Data & Modul Teori (Mapping)
## PROMPT
**CONTEXT7 — STAGE 3 / DATA & MODULE-THEORY MAPPING**

Susun mapping: modul → teori → interaksi → output.
Wajib:
- Minimal 8 modul (sesuai list Stage 1).
- Untuk setiap modul tulis:
  1) Teori kunci (3–6 bullet)
  2) Data yang dipakai (kolom/field penting)
  3) Interaksi (kontrol UI) yang mahasiswa lakukan
  4) Output (table/chart/metric)
  5) “Common misconception” (1–2)
  6) “Mini-task” (yang bisa dicoba 3–5 menit)

Dataset default: gunakan dataset praktikum manufacturing quality.  
Jika file dataset belum ada, buat dataset sintetis realistis (20–50 kolom; 2 target: defect_rate (reg) dan above_target (class); grup: shift, plant).

**Deliverable Stage 3:**  
- Tabel mapping lengkap (markdown) + daftar dataset file & schema.

---

# Stage 4 — Architecture & Scaffold (Repo)
## PROMPT
**CONTEXT7 — STAGE 4 / ARCHITECTURE & SCAFFOLD**

Bangun blueprint implementasi.
Wajib:
- Struktur repo (folder) jelas.
- Jika Streamlit:
  - `Home.py` + folder `pages/` untuk tiap modul.
  - `data/` untuk dataset.
  - `utils/` untuk loading, validation, plotting, modeling, caching.
  - `requirements.txt`
  - custom CSS injection.
- Buat rencana caching (st.cache_data / st.cache_resource).
- Buat standar coding: naming, logging ringan, error handling.
- Buat “definition of done” implementasi (checklist).

**Deliverable Stage 4:**  
- File tree + penjelasan singkat + daftar dependencies.

---

# Stage 5 — Build Module Pages (Implement)
## PROMPT
**CONTEXT7 — STAGE 5 / IMPLEMENT MODULES**

Sekarang implementasikan kode aplikasi sesuai Stage 4.
Aturan:
- Kerjakan modul **satu per satu** sesuai urutan.
- Setiap modul harus punya:
  - Theory Card (ringkas)
  - Try It panel (kontrol)
  - Output visual (chart/table/metric)
  - Insight panel (“what it means”)
- Pastikan tidak ada leakage pada modul modeling.
- Sertakan dataset loader + option upload.
- Sertakan SQL playground dengan DuckDB (di Python) untuk query CSV.
- Sertakan fairness summary per shift (precision/recall/f1) minimal.

**Deliverable Stage 5:**  
- Kode lengkap repo + instruksi run lokal.

---

# Stage 6 — QA & Pedagogy Pass
## PROMPT
**CONTEXT7 — STAGE 6 / QA & PEDAGOGY PASS**

Lakukan audit kualitas:
1) Konsep benar (teori & interpretasi) untuk tiap modul.
2) UX: klik path utama tanpa dead-end.
3) Performance: caching; dataset loading cepat; chart tidak berat.
4) Edge cases: missing values ekstrem; upload format salah.
5) Pedagogy: setiap modul punya mini-task yang bisa selesai <5 menit.
6) Ethics: privacy risk operator_id + mitigasi; fairness gap check.

**Deliverable Stage 6:**  
- QA report + daftar perbaikan + patch (jika perlu).

---

# Stage 7 — Deployment & Sharing
## PROMPT
**CONTEXT7 — STAGE 7 / DEPLOYMENT**

Target: mahasiswa bisa buka aplikasi via link.
Buat:
- Panduan deploy ke Streamlit Community Cloud (atau alternatif).
- Pastikan requirements, file path, data bundling benar.
- Buat README ringkas untuk mahasiswa: cara pakai + apa yang harus dicoba.
- Buat versi “demo dataset” yang ringan (opsional).

**Deliverable Stage 7:**  
- Langkah deploy + checklist + link placeholder (saya isi saat deploy).

---

# Stage 8 — Demo Script untuk Kelas (10–15 menit)
## PROMPT
**CONTEXT7 — STAGE 8 / DEMO SCRIPT**

Buat script presentasi dosen untuk demo aplikasi:
- Alur 10–15 menit
- Slide-by-slide narration (tanpa perlu slide beneran; cukup outline)
- Call-to-action: mini-task untuk mahasiswa di akhir demo
- Q&A prompts (5 pertanyaan pemantik)

**Deliverable Stage 8:**  
- Demo script + Q&A prompts.

---

## Catatan Penting untuk Antigravity
- Jangan buat UI ramai. Fokus: clarity + interaksi.
- Jangan “menciptakan teori baru”; gunakan teori data analytics yang standar.
- Pastikan semua fitur/target yang dipakai konsisten dengan modul.
- Semua output harus bisa dilihat tanpa instalasi rumit (deploy-ready).

---

## (Opsional) Dataset yang disarankan untuk dibundle (kalau tersedia)
- `week1_manufacturing_quality.csv`
- `week4_factory_raw.csv`
- `week6_runs_clean_enriched.csv`
- `week13_ml_runs_dataset.csv`

Jika file tidak tersedia, buat “synthetic manufacturing quality dataset” yang memiliki kolom:
- timestamp/date, plant_id, line_id, shift, operator_id, product_code, category
- sensor_* (numerik), env_* (numerik), process_* (numerik)
- targets: `y_reg_defect_rate` (0–0.2), `y_cls_above_target` (0/1)

---

## Output Akhir yang saya harapkan (saat semua stage selesai)
1) Repo aplikasi + link deploy  
2) README mahasiswa + README dosen  
3) Mapping modul-teori (dokumentasi)  
4) Demo script kelas
