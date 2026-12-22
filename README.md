# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

## Business Understanding
Jaya Jaya Institut berdiri sejak 2000 dan memiliki reputasi lulusan yang baik, tetapi angka dropout-nya tinggi.

### Permasalahan Bisnis
1. Faktor apa yang berkaitan dengan dropout?
2. Bagaimana mendeteksi siswa berisiko secara dini?
3. Bagaimana memantau performa siswa?

### Cakupan Proyek
EDA, pemodelan machine learning, business dashboard, prototype Streamlit, dan rekomendasi.

### Persiapan
Sumber data: [students' performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance)

Setup environment:
```
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install notebook
```

## Business Dashboard
Dashboard merangkum 4.424 siswa, rata-rata Dropout (32,1%), distribusi status, serta dropout menurut kelancaran pembayaran, utang, beasiswa, gender, dan jumlah mata kuliah semester 2 yang lulus. [Lihat screenshot ringkasan](usernamekamu-dashboard.png). Laporan Looker Studio telah dibuat dan sumber CSV ditautkan. [Buka laporan](https://datastudio.google.com/reporting/b03586fa-5d88-4735-89fb-925c0988c989/page/nbwFG). Akses tautan diatur ke Unlisted (siapa pun yang memiliki tautan dapat melihat). Catatan: kanvas laporan masih perlu dilengkapi kartu dan grafik interaktif; PNG di atas adalah pratinjau ringkasan lokal.

## Menjalankan Sistem Machine Learning
```
streamlit run app.py
```
Link prototype: Belum dideploy ke Streamlit Community Cloud. Setelah folder ini diunggah ke GitHub, pilih `app.py` sebagai entry point dan Python 3.12 sebagai versi Python.

## Conclusion
- Dari 4.424 siswa, 32% dropout.
- Di antara siswa lulus/dropout, dropout sangat tinggi pada yang menunggak biaya kuliah (94%) dan berutang (76%), serta lebih rendah pada penerima beasiswa (14%).
- Siswa dropout rata-rata hanya lulus 1,94 mata kuliah di semester 2 (lulusan: 6,18).
- Model Random Forest mencapai akurasi 92%, recall Dropout 90%, dan ROC AUC 0,97 pada data uji.

Temuan ini menunjukkan hubungan, bukan sebab-akibat.

### Rekomendasi Action Items
- Evaluasi capaian mata kuliah tiap akhir semester; beri bimbingan akademik pada siswa dengan kelulusan rendah.
- Tawarkan cicilan atau konseling keuangan saat pembayaran mulai menunggak.
- Perluas beasiswa bagi siswa yang membutuhkan.
- Sediakan jadwal atau pendampingan fleksibel bagi siswa yang mendaftar di usia lebih tua.
- Gunakan prototype setelah semester 2 untuk memprioritaskan siswa *Enrolled* yang perlu didampingi.


