# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

- **Nama:** Muhtria Harlika
- **Username Dicoding:** Muhtria_Harlika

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
Dashboard dibuat dengan **Metabase** ("Student Performance Dashboard - Jaya Jaya Institut"). Isinya: total siswa, dropout rate, jumlah dropout, siswa aktif yang perlu perhatian (status Enrolled dengan maksimal 2 mata kuliah lulus di semester 2 atau pembayaran tidak lancar), distribusi status, serta dropout menurut capaian semester 2, pembayaran, utang, beasiswa, gender, usia, dan program studi.

Screenshot: [Muhtria_Harlika-dashboard.png](Muhtria_Harlika-dashboard.png)

Menjalankan dashboard (perlu Docker, dari folder proyek ini):
```
docker compose up -d
```
Buka http://localhost:3001 (tunggu sekitar 1-2 menit), lalu masuk dengan:
- Email: `root@mail.com`
- Password: `root123`

Data siswa dimuat otomatis ke PostgreSQL dari `data/init.sql`, sedangkan `metabase.db.mv.db` berisi instance Metabase beserta dashboard.

## Menjalankan Sistem Machine Learning
```
streamlit run app.py
```
Link prototype: Belum dideploy ke Streamlit Community Cloud. Setelah folder ini diunggah ke GitHub, pilih `app.py` sebagai entry point dan Python 3.12 sebagai versi Python.

## Conclusion
Persentase berikut dihitung dari seluruh 4.424 siswa (termasuk yang masih *Enrolled*), sama dengan dashboard.

**Faktor yang berkaitan dengan dropout**
- Dropout keseluruhan 32,1% (1.421 siswa).
- Capaian semester 2: dropout 83,6% pada siswa yang tidak lulus satu pun mata kuliah, dibanding 10,8% pada yang lulus 5-6.
- Keuangan: dropout 86,6% jika biaya kuliah tidak lancar (lancar: 24,7%), 62,0% jika berutang (tidak: 28,3%), dan 12,2% pada penerima beasiswa (bukan penerima: 38,7%).
- Profil: laki-laki 45,1% (perempuan 25,1%); usia daftar 26-35 tahun 57,6% (maksimal 20 tahun: 21,2%).

Notebook membandingkan hanya siswa yang sudah lulus atau dropout, sehingga angkanya lebih tinggi (misalnya 94% untuk pembayaran tidak lancar).

**Deteksi dini.** Model Random Forest mencapai akurasi 92%, recall Dropout 90%, dan ROC AUC 0,97 pada data uji. Model memakai nilai semester 1 dan 2, sehingga paling tepat dipakai setelah semester 2.

**Pemantauan.** Dashboard menampilkan 206 siswa aktif yang perlu diperhatikan lebih dulu.

Temuan ini menunjukkan hubungan, bukan sebab-akibat.

### Rekomendasi Action Items
- Evaluasi capaian mata kuliah tiap akhir semester; beri bimbingan akademik pada siswa dengan kelulusan rendah.
- Tawarkan cicilan atau konseling keuangan saat pembayaran mulai menunggak.
- Perluas beasiswa bagi siswa yang membutuhkan.
- Sediakan jadwal atau pendampingan fleksibel bagi siswa yang mendaftar di usia lebih tua.
- Gunakan prototype setelah semester 2 untuk memprioritaskan siswa *Enrolled* yang perlu didampingi.


