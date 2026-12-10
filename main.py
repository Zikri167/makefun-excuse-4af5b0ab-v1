"""Alasan terlambat satu baris — dipilih lewat turnamen pairwise AB+BA.

Program ini sengaja kecil: satu baris teks, satu file keluaran, nol drama
tambahan. Baris pemenang turnamen ditulis apa adanya ke /output/entry.txt.
"""

from pathlib import Path

# Baris juara turnamen v1 (39 match, judge Nemotron Ultra), lalu
# diperketat pada revisi ini: pengumuman kondektur dipadatkan dan
# pangkat bebek dibuat eksplisit agar twist birokratisnya mendarat
# lebih cepat tanpa penjelasan tambahan sesudah punchline.
baris_pemenang_duck_seniority = (
    "Our conductor blamed the delay on a duck with seniority, "
    "and the duck outranked everyone holding a ticket."
)

tujuan_keluaran = Path("/output/entry.txt")
batas_karakter_maksimum = 200


def periksa_baris_tepat_satu(teks_alasan: str) -> int:
    """Pastikan teks memenuhi gerbang: 1-200 karakter, tepat satu baris.

    Mengembalikan jumlah karakter agar pemanggil bisa mencatatnya
    tanpa menghitung ulang.
    """
    jumlah_karakter = len(teks_alasan)
    assert 1 <= jumlah_karakter <= batas_karakter_maksimum, jumlah_karakter
    assert "\n" not in teks_alasan and "\r" not in teks_alasan
    assert teks_alasan.strip() == teks_alasan and teks_alasan.strip()
    return jumlah_karakter


def tulis_alasan_ke_output() -> int:
    jumlah_karakter = periksa_baris_tepat_satu(baris_pemenang_duck_seniority)
    tujuan_keluaran.parent.mkdir(parents=True, exist_ok=True)
    tujuan_keluaran.write_text(baris_pemenang_duck_seniority, encoding="utf-8")
    return jumlah_karakter


if __name__ == "__main__":
    tulis_alasan_ke_output()
