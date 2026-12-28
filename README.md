# Tugas Prototype dan Praktik Bab 8 (KreditKita)

Implementasi berurutan Praktik 1 sampai 8 pada Bab 8 beserta Tugas kecil dan prototipe (Bab 6) dari modul *End-to-End Data Science*. Seluruh angka pada dokumen ini dan di dalam `praktik_bab8.ipynb` diambil langsung dari eksekusi lokal, bukan disalin dari modul.

## Versi lingkungan

- Python: `3.14.0`
- `numpy`: `2.4.3`
- `pandas`: `3.0.3`
- `scikit-learn`: `1.9.0`
- `joblib`: `1.5.3`
- `streamlit`: `1.58.0`

## Penjelasan dataset (`kredit_mentah.csv`)

Proyek ini tidak mengunduh dataset eksternal. Data dibangkitkan langsung oleh kode **Praktik 1** di `praktik_bab8.ipynb` menggunakan seed tetap (`numpy.random.default_rng(7)`) untuk simulasi pinjaman online fiktif **KreditKita**.

- **Ukuran awal:** 5.040 baris dan 10 kolom (5.000 baris dasar + 40 baris duplikat). Setelah pembersihan duplikat menjadi 5.000 baris unik (4.000 data latih, 1.000 data uji pada split stratified 80/20).
- **Data kotor yang sengaja disisipkan untuk latihan audit (Praktik 2):**
  - 150 nilai kosong (`NaN`) pada `pendapatan_bulanan`
  - 100 nilai kosong (`NaN`) pada `pekerjaan`
  - 5 nilai outlier ekstrem (`9e9` / Rp 9 miliar) pada `pendapatan_bulanan`
  - 40 baris duplikat
- **Distribusi target:** `gagal_bayar` bernilai `1` (gagal bayar) atau `0` (lancar), dengan prevalensi kelas positif `0.193` (kelas tidak seimbang).

| Kolom | Tipe | Keterangan |
| --- | --- | --- |
| `usia` | Numerik | Usia pemohon (21 sampai 65 tahun) |
| `pendapatan_bulanan` | Numerik | Pendapatan per bulan dalam Rupiah |
| `jumlah_pinjaman` | Numerik | Nominal pinjaman yang diajukan (Rp 5 juta sampai 60 juta) |
| `tenor_bulan` | Numerik | Durasi cicilan dalam bulan (`3`, `6`, `12`, `24`) |
| `riwayat_telat` | Numerik | Jumlah riwayat keterlambatan pembayaran |
| `pekerjaan` | Kategori | Jenis pekerjaan (`karyawan`, `wiraswasta`, `freelance`, `lainnya`) |
| `kota_tier` | Numerik | Kategori tier kota (`1`, `2`, `3`) |
| `punya_rumah` | Biner | Status kepemilikan rumah (`0` = tidak, `1` = ya) |
| `rasio_cicilan` | Numerik | Fitur turunan: `(jumlah_pinjaman / tenor_bulan) / pendapatan_bulanan` |
| `gagal_bayar` | Biner (target) | Status gagal bayar (`1`) atau tidak (`0`) |

## Struktur file

```text
tugas-prototype-kreditkita/
├── praktik_bab8.ipynb      # Praktik 1-8 berurutan + jawaban refleksi + Tugas kecil
├── kredit_mentah.csv       # Dihasilkan oleh Praktik 1
├── model_kredit.joblib     # Dihasilkan oleh Praktik 8 (pipeline + threshold + versi)
├── predict.py              # Fungsi nilai_pengajuan(data) dengan validasi & 3 alasan utama
├── test_predict.py         # Unit test unittest untuk predict.py
├── app.py                  # Aplikasi demo Streamlit (Bab 6.3 + alasan utama Bab 6.2)
├── MODEL_CARD.md           # Model card sesuai template Bab 12
├── README.md               # Panduan dan perbandingan hasil vs modul
├── requirements.txt        # Versi library yang terpasang
└── screenshots/            # Tangkapan layar uji aplikasi Streamlit
```

## Cara menjalankan

1. Pasang dependensi:

   ```bash
   pip install -r requirements.txt
   ```

2. Jalankan ulang notebook dari awal sampai akhir (membuat ulang `kredit_mentah.csv` dan `model_kredit.joblib`):

   ```bash
   python -m nbconvert --to notebook --execute --inplace praktik_bab8.ipynb --ExecutePreprocessor.timeout=600
   ```

   Atau buka `praktik_bab8.ipynb` di Jupyter Notebook / VS Code lalu pilih Run All.

3. Jalankan unit test untuk `predict.py`:

   ```bash
   python -m unittest test_predict -v
   ```

4. Jalankan fungsi inferensi secara langsung:

   ```bash
   python predict.py
   ```

5. Jalankan aplikasi demo Streamlit:

   ```bash
   streamlit run app.py
   ```

## Deploy ke GitHub dan Streamlit Community Cloud

Pastikan file berikut ikut diunggah ke repositori GitHub:

- `app.py` (entry point aplikasi Streamlit)
- `predict.py` (modul inferensi dan validasi input)
- `model_kredit.joblib` (artefak model tersimpan)
- `requirements.txt` (daftar dependensi)

Pada Streamlit Community Cloud, pilih repositori, branch utama, dan atur **Main file path** ke `app.py`.

`praktik_bab8.ipynb` juga bersifat mandiri sehingga dapat dijalankan langsung di Google Colab tanpa perlu mengunggah `predict.py` secara terpisah.

## Perbandingan hasil aktual vs modul

| Praktik | Item | Output modul | Hasil aktual | Keterangan |
| --- | --- | --- | --- | --- |
| Praktik 2 | Shape awal | `(5040, 10)` | `(5040, 10)` | Sama |
| Praktik 2 | Nilai kosong | `pendapatan_bulanan: 150, pekerjaan: 100` | `pendapatan_bulanan: 150, pekerjaan: 100` | Sama |
| Praktik 2 | Duplikat | `40` | `40` | Sama |
| Praktik 2 | Prevalensi gagal bayar | `0.193` | `0.193` | Sama |
| Praktik 2 | Shape setelah bersih | `(5000, 10)` | `(5000, 10)` | Sama |
| Praktik 4 | Dummy (CV 5-fold) | `AUC 0.500+/-0.000 PR-AUC 0.193 recall 0.000` | `AUC 0.500+/-0.000 PR-AUC 0.193 recall 0.000` | Sama |
| Praktik 4 | LogReg (CV 5-fold) | `AUC 0.850+/-0.024 PR-AUC 0.702 recall 0.478` | `AUC 0.850+/-0.024 PR-AUC 0.702 recall 0.478` | Sama |
| Praktik 4 | RandomForest (CV 5-fold) | `AUC 0.839+/-0.026 PR-AUC 0.682 recall 0.660` | `AUC 0.839+/-0.026 PR-AUC 0.682 recall 0.660` | Sama |
| Praktik 4 | HistGB (CV 5-fold) | `AUC 0.817+/-0.026 PR-AUC 0.659 recall 0.468` | `AUC 0.817+/-0.026 PR-AUC 0.659 recall 0.468` | Sama |
| Praktik 5 | GridSearch HistGB | `{'model__learning_rate': 0.05, 'model__max_depth': 3, 'model__max_iter': 100} 0.845` | `{'model__learning_rate': 0.05, 'model__max_depth': 3, 'model__max_iter': 100} 0.845` | Sama |
| Praktik 6 | Test set AUC / PR-AUC | `0.846` / `0.71` | `0.846` / `0.71` | Sama |
| Praktik 6 | Threshold `0.05` | `766`, recall `0.938`, prec `0.236`, `1225.0` | `766`, recall `0.938`, prec `0.236`, `1225.0` | Sama |
| Praktik 6 | Threshold `0.09` | `517`, recall `0.87`, prec `0.325`, `1331.0` | `517`, recall `0.87`, prec `0.325`, `1331.0` | Sama |
| Praktik 6 | Threshold `0.15` | `335`, recall `0.767`, prec `0.442`, `1293.0` | `335`, recall `0.767`, prec `0.442`, `1293.0` | Sama |
| Praktik 6 | Threshold `0.2` | `267`, recall `0.71`, prec `0.513`, `1240.0` | `267`, recall `0.71`, prec `0.513`, `1240.0` | Sama |
| Praktik 6 | Threshold `0.3` | `198`, recall `0.637`, prec `0.621`, `1155.0` | `198`, recall `0.637`, prec `0.621`, `1155.0` | Sama |
| Praktik 6 | Threshold `0.5` | `123`, recall `0.492`, prec `0.772`, `922.0` | `123`, recall `0.492`, prec `0.772`, `922.0` | Sama |
| Praktik 7 | Confusion matrix (`th=0.09`) | `[[458 349], [25 168]]` | `[[458 349], [25 168]]` | Sama |
| Praktik 7 | Accuracy (`th=0.09`) | `0.626` | `0.626` | Sama |
| Praktik 7 | Recall / Precision kelas 1 | `0.870` / `0.325` | `0.870` / `0.325` | Sama |
| Praktik 7 | Permutation importance teratas | `rasio_cicilan 0.312`, `riwayat_telat 0.030`, `punya_rumah 0.013` | `rasio_cicilan 0.312`, `riwayat_telat 0.030`, `punya_rumah 0.013` | Sama |
| Praktik 8 | Prediksi contoh freelancer | `0.817 TOLAK/REVIEW` | `0.817 TOLAK/REVIEW` | Sama |

Catatan: pada saat eksekusi `nbconvert`, tidak ada `ConvergenceWarning` maupun `FutureWarning` dari `scikit-learn` atau `pandas`. Muncul peringatan infrastruktur dari `zmq` (`RuntimeWarning: Proactor event loop...`), `IPKernelApp` (TCP tanpa enkripsi), dan `KeyError` pada `loky/resource_tracker.py` saat pembersihan folder sementara di Windows; semuanya tidak memengaruhi hasil kode dan proses keluar dengan kode 0.

## Penyimpangan disengaja dari teks modul

1. **Header print Praktik 6:** teks kode modul tertulis `print("threshold dihubungi? -> ditolak recall precision manfaat(Rp juta)")`, yang merupakan typo terhadap output modul. Diperbaiki menjadi `print("th ditolak recall precision manfaat(Rp juta)")`.
2. **Validasi input di `predict.py`:** memakai `raise ValueError(...)` alih-alih `assert` (seperti contoh Bab 6.2), karena pernyataan `assert` dilewati ketika Python dijalankan dengan flag `-O`. Selain usia (21 sampai 65) dan pendapatan > 0, ditambahkan pemeriksaan kelengkapan kolom wajib, jumlah pinjaman > 0, dan tenor dalam `{3, 6, 12, 24}`.
3. **Penambahan `alasan_utama` di `predict.py` dan `app.py`:** `app.py` memanggil `nilai_pengajuan` (bukan `predict_proba` langsung) dan menampilkan tiga fitur dengan kontribusi absolut terbesar (`koefisien x nilai fitur hasil transformasi`) agar sesuai dengan komponen "alasan utama" pada Bab 6.2 dan petunjuk D3.
4. **Judul `app.py`:** menggunakan tanda hubung biasa (`-`) bukan en dash agar konsisten dengan gaya teks proyek.

## Hasil uji aplikasi Streamlit

Aplikasi `app.py` telah diuji untuk dua skenario input:

- **Skenario 1 (berisiko tinggi, contoh Praktik 8):** usia 29, pendapatan Rp 6.000.000, pinjaman Rp 25.000.000, tenor 6 bulan, riwayat telat 2, pekerjaan `freelance`, tier kota 2, punya rumah tidak dicentang. Hasil tampil: `81.7%`, `Rekomendasi: TOLAK / kirim ke review manual`, alasan utama `num__rasio_cicilan: +1.550`, `num__riwayat_telat: +0.892`, `num__punya_rumah: +0.314`. Cocok dengan `python predict.py`.
- **Skenario 2 (berisiko rendah):** usia 45, pendapatan Rp 15.000.000, pinjaman Rp 5.000.000, tenor 12 bulan, riwayat telat 0, pekerjaan `karyawan`, tier kota 1, punya rumah dicentang. Hasil tampil: `2.0%`, `Rekomendasi: SETUJUI`, alasan utama `num__rasio_cicilan: -1.404`, `num__punya_rumah: -0.386`, `num__riwayat_telat: -0.305`. Cocok dengan `predict.py`.

Tidak ada error atau exception yang tampil pada halaman di kedua skenario.
