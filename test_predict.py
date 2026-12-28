import unittest

import joblib
import pandas as pd

from predict import ARTEFAK, nilai_pengajuan


def _contoh_freelancer() -> dict:
    return {
        "usia": 29,
        "pendapatan_bulanan": 6_000_000,
        "jumlah_pinjaman": 25_000_000,
        "tenor_bulan": 6,
        "riwayat_telat": 2,
        "pekerjaan": "freelance",
        "kota_tier": 2,
        "punya_rumah": 0,
    }


class TestNilaiPengajuan(unittest.TestCase):
    def test_contoh_freelancer_sesuai_artefak(self):
        data = _contoh_freelancer()
        hasil = nilai_pengajuan(data)

        art = joblib.load(ARTEFAK)
        baris = dict(data)
        baris["rasio_cicilan"] = round(25_000_000 / 6 / 6_000_000, 3)
        p_langsung = float(art["model"].predict_proba(pd.DataFrame([baris]))[0, 1])

        self.assertEqual(hasil["keputusan"], "TOLAK/REVIEW")
        self.assertEqual(hasil["probabilitas_gagal_bayar"], round(p_langsung, 3))
        self.assertEqual(hasil["versi_model"], art["versi"])

    def test_alasan_utama_berjumlah_tiga(self):
        hasil = nilai_pengajuan(_contoh_freelancer())
        self.assertEqual(len(hasil["alasan_utama"]), 3)
        for item in hasil["alasan_utama"]:
            self.assertIn("fitur", item)
            self.assertIn("kontribusi", item)

    def test_usia_di_luar_rentang_ditolak(self):
        data = _contoh_freelancer()
        data["usia"] = 70
        with self.assertRaises(ValueError):
            nilai_pengajuan(data)

    def test_pendapatan_nol_ditolak(self):
        data = _contoh_freelancer()
        data["pendapatan_bulanan"] = 0
        with self.assertRaises(ValueError):
            nilai_pengajuan(data)

    def test_kolom_hilang_ditolak(self):
        data = _contoh_freelancer()
        del data["pekerjaan"]
        with self.assertRaises(ValueError):
            nilai_pengajuan(data)


if __name__ == "__main__":
    unittest.main()
