# Rock Paper Scissors Hand Gesture (OpenCV & MediaPipe)

Proyek sederhana ini mengimplementasikan permainan Gunting Batu Kertas (Rock Paper Scissors) secara real-time menggunakan webcam Anda. Deteksi gestur tangan dilakukan menggunakan MediaPipe Hands, dan antarmuka visual dibangun menggunakan OpenCV.

## Fitur Utama

- **Deteksi Tangan Real-Time**: Melacak tangan secara akurat melalui webcam.
- **Pengenalan Gestur**: Mendeteksi 3 gestur utama:
  - **Batu (Rock)**: Tangan mengepal (semua jari tertutup).
  - **Kertas (Paper)**: Telapak tangan terbuka (semua jari terbuka).
  - **Gunting (Scissors)**: Hanya jari telunjuk dan tengah yang terbuka.
- **Logika Permainan**: Komputer memilih gestur secara acak dan menentukan pemenang secara otomatis.
- **Countdown Interaktif**: Hitung mundur 3... 2... 1... GO! sebelum menangkap gestur pemain.
- **Sistem Skor**: Mencatat skor pemain dan komputer selama sesi permainan berlangsung.

## Struktur Proyek

```text
rock-paper-scissors-opencv/
├── main.py             # Entry point utama & visualisasi game loop
├── hand_detector.py    # Logika deteksi tangan & klasifikasi gestur
├── game_logic.py       # Logika aturan RPS & kalkulasi skor
├── requirements.txt    # Daftar dependensi library
├── README.md           # Panduan penggunaan proyek
└── .gitignore          # File untuk mengabaikan build / env cache
```

## Prasyarat & Instalasi

1. Pastikan Anda telah menginstal **Python 3.8** atau versi yang lebih baru di sistem Anda.
2. Clone atau salin proyek ini ke komputer lokal Anda.
3. Buka terminal atau Command Prompt pada direktori proyek, lalu instal pustaka yang diperlukan dengan menjalankan:

```bash
pip install -r requirements.txt
```

## Cara Bermain

Jalankan game menggunakan perintah berikut:

```bash
python main.py
```

### Kontrol Keyboard:
- **`SPACE` (Spasi)**: Memulai ronde baru dengan hitung mundur 3 detik.
- **`R`**: Mereset skor Player dan Computer kembali ke `0`.
- **`ESC`**: Keluar dari aplikasi.

### Tips Deteksi Gestur yang Optimal:
- Hadapkan telapak tangan tegak lurus (vertikal menghadap ke arah kamera).
- Pastikan pencahayaan cukup dan tangan berada dalam frame kamera.
- Jika gestur tidak valid atau tangan keluar dari jangkauan kamera saat hitung mundur selesai, ronde akan dianggap tidak sah / "TIDAK ADA GESTUR!".
