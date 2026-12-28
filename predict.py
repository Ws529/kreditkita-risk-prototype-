from functools import lru_cache
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ARTEFAK = Path(__file__).with_name("model_kredit.joblib")
KOLOM_WAJIB = (
    "usia",
    "pendapatan_bulanan",
    "jumlah_pinjaman",
    "tenor_bulan",
    "riwayat_telat",
    "pekerjaan",
    "kota_tier",
    "punya_rumah",
)
TENOR_VALID = {3, 6, 12, 24}


@lru_cache(maxsize=1)
def _muat_artefak() -> dict:
    return joblib.load(ARTEFAK)


def _validasi_input(data: dict) -> dict:
    kurang = [k for k in KOLOM_WAJIB if k not in data]
    if kurang:
        raise ValueError(f"Kolom wajib tidak lengkap: {', '.join(kurang)}")

    usia = data["usia"]
    pendapatan = data["pendapatan_bulanan"]
    pinjaman = data["jumlah_pinjaman"]
    tenor = data["tenor_bulan"]

    if not (21 <= usia <= 65):
        raise ValueError(f"Usia harus di antara 21 dan 65, diterima {usia}")
    if pendapatan <= 0:
        raise ValueError(f"Pendapatan bulanan harus > 0, diterima {pendapatan}")
    if pinjaman <= 0:
        raise ValueError(f"Jumlah pinjaman harus > 0, diterima {pinjaman}")
    if tenor not in TENOR_VALID:
        raise ValueError(
            f"Tenor bulan harus salah satu dari {sorted(TENOR_VALID)}, diterima {tenor}"
        )

    baris = dict(data)
    if "rasio_cicilan" not in baris or baris["rasio_cicilan"] is None:
        baris["rasio_cicilan"] = round(pinjaman / tenor / pendapatan, 3)
    return baris


def _alasan_utama(pipe, x: pd.DataFrame, jumlah: int = 3) -> list[dict]:
    pre = pipe[:-1]
    model = pipe[-1]
    xt = pre.transform(x)
    # OneHotEncoder dapat mengembalikan matriks sparse tergantung versi/konfigurasi.
    if hasattr(xt, "toarray"):
        xt = xt.toarray()
    kontribusi = np.asarray(xt)[0] * model.coef_[0]
    nama_fitur = pre.get_feature_names_out()
    urutan = np.argsort(np.abs(kontribusi))[::-1][:jumlah]
    return [
        {"fitur": str(nama_fitur[i]), "kontribusi": round(float(kontribusi[i]), 3)}
        for i in urutan
    ]


def nilai_pengajuan(data: dict) -> dict:
    baris = _validasi_input(data)
    art = _muat_artefak()
    x = pd.DataFrame([baris])
    pipe = art["model"]
    p = float(pipe.predict_proba(x)[0, 1])
    return {
        "probabilitas_gagal_bayar": round(p, 3),
        "keputusan": "TOLAK/REVIEW" if p >= art["threshold"] else "SETUJUI",
        "alasan_utama": _alasan_utama(pipe, x, jumlah=3),
        "versi_model": art["versi"],
    }


if __name__ == "__main__":
    contoh = {
        "usia": 29,
        "pendapatan_bulanan": 6_000_000,
        "jumlah_pinjaman": 25_000_000,
        "tenor_bulan": 6,
        "riwayat_telat": 2,
        "pekerjaan": "freelance",
        "kota_tier": 2,
        "punya_rumah": 0,
    }
    print(nilai_pengajuan(contoh))
