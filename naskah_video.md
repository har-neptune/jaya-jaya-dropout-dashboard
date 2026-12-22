# Naskah Video Presentasi (durasi sekitar 3–4 menit)

## 1. Pembuka dan masalah (0:00–0:25)
Halo, saya [nama]. Pada proyek ini saya menganalisis risiko dropout di Jaya Jaya Institut. Tujuannya adalah melihat faktor yang berkaitan dengan dropout dan membuat prototipe sederhana agar tim kampus bisa memprioritaskan pendampingan siswa.

## 2. Data dan model (0:25–1:30)
Dataset berisi 4.424 siswa dengan informasi akademik, pembayaran, beasiswa, dan status akhir. Sekitar 32 persen berstatus dropout. Untuk model, targetnya adalah membedakan siswa dropout dari graduate; siswa yang masih enrolled tidak digunakan sebagai label akhir karena hasil studinya belum diketahui.

Saya menggunakan Random Forest. Data dibagi menjadi data latih dan data uji, lalu performanya diukur dengan beberapa metrik. Pada hasil yang tercatat, akurasi mencapai 92 persen, recall untuk kelas dropout 90 persen, dan ROC AUC 0,97. Recall penting di sini karena kita ingin mengenali sebanyak mungkin siswa yang berisiko untuk ditindaklanjuti. Model membantu menentukan prioritas, tetapi tidak menggantikan penilaian dan pendampingan manusia.

## 3. Dashboard dan temuan (1:30–2:45)
Dashboard merangkum jumlah siswa dan persentase dropout, distribusi status, serta tingkat dropout menurut kelancaran pembayaran, status utang, beasiswa, gender, dan jumlah mata kuliah semester dua yang lulus.

Dari data, dropout sekitar 87 persen pada kelompok yang pembayarannya tidak lancar dan 25 persen pada kelompok yang pembayarannya lancar. Pada siswa yang memiliki utang, angkanya sekitar 62 persen, sedangkan pada yang tidak memiliki utang sekitar 28 persen. Penerima beasiswa memiliki tingkat dropout sekitar 12 persen, dibanding sekitar 39 persen pada yang bukan penerima. Angka ini menunjukkan hubungan dalam data, bukan bukti bahwa satu faktor menjadi penyebab.

Capaian akademik semester dua juga terlihat berbeda: siswa dropout rata-rata lulus sekitar 1,94 mata kuliah, sementara lulusan rata-rata sekitar 6,18. Perbedaan ini dapat menjadi sinyal untuk evaluasi dan bimbingan lebih awal.

## 4. Prototipe dan rekomendasi (2:45–3:35)
Prototipe Streamlit menerima beberapa informasi akademik dan profil siswa setelah semester dua, lalu menampilkan estimasi probabilitas dropout dari model. Jika nilainya tinggi, aplikasi menyarankan penjadwalan bimbingan. Prediksi ini sebaiknya dipakai sebagai alat bantu, bukan keputusan otomatis.

Rekomendasi saya adalah memantau jumlah mata kuliah yang lulus setiap akhir semester, menawarkan bantuan keuangan ketika pembayaran mulai tertunggak, dan memperluas akses beasiswa bagi siswa yang membutuhkan. Dengan begitu, kampus dapat menghubungkan sinyal akademik dan kendala keuangan dengan dukungan yang sesuai.

## 5. Penutup (3:35–3:50)
Kesimpulannya, data menunjukkan pola dropout yang kuat pada pembayaran, utang, beasiswa, dan capaian akademik semester dua. Model dan dashboard dapat membantu menemukan prioritas pendampingan, sementara keputusan akhir tetap dilakukan oleh pihak kampus. Terima kasih.
