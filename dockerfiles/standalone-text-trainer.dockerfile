# ============================================================
# 🐳 DOCKERFILE untuk G.O.D Text Trainer
# ============================================================
# File ini mendefinisikan "kotak virtual" (container) yang berisi
# semua tools yang dibutuhkan untuk menjalankan train.py
#
# Analogi: Ini seperti "resep dapur lengkap" - kompor, bahan,
# panci, semuanya ada di dalam satu kotak!
# ============================================================

# BARIS 1: Base Image (Fondasi)
# -----------------------------
# FROM = "Mulai dari image apa?"
# python:3.11-slim = Python 3.11 versi ringan (kecil, cepat download)
# Ini seperti: "Mulai dari dapur yang sudah ada Python-nya"
FROM python:3.11-slim

# BARIS 2: Set Working Directory
# ------------------------------
# WORKDIR = "Di folder mana kita kerja?"
# /workspace = folder kerja utama di dalam container
# Semua perintah selanjutnya akan dijalankan dari folder ini
WORKDIR /workspace

# BARIS 3: Install System Dependencies
# -------------------------------------
# RUN = "Jalankan perintah ini saat build Docker"
# apt-get = package manager Linux (seperti pip tapi untuk OS)
# Kita install:
#   - git: untuk clone repository
#   - curl: untuk download file dari internet
#   - build-essential: compiler C/C++ (dibutuhkan beberapa package Python)
RUN apt-get update && apt-get install -y \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*
# ↑ rm -rf /var/lib/apt/lists/* = bersihkan cache supaya image lebih kecil

# BARIS 4: Copy requirements.txt ke container
# -------------------------------------------
# COPY = "Salin file dari komputer host ke dalam container"
# Kita copy requirements.txt dulu (sebelum copy kode lainnya)
# Kenapa? Supaya kalau kita ubah train.py tapi tidak ubah dependencies,
# Docker bisa pakai cache (lebih cepat rebuild!)
COPY requirements.txt .

# BARIS 5: Install Python Dependencies
# ------------------------------------
# pip install = install semua library yang ada di requirements.txt
# --no-cache-dir = jangan simpan cache (hemat space)
RUN pip install --no-cache-dir -r requirements.txt

# BARIS 6: Copy semua kode ke container
# --------------------------------------
# . = semua file di folder saat ini
# /workspace/ = tujuan di dalam container
COPY . /workspace/

# BARIS 7: Set Environment Variables (opsional)
# ---------------------------------------------
# ENV = "Set variabel lingkungan default"
# Ini bisa di-override oleh validator saat menjalankan container
ENV PYTHONUNBUFFERED=1
# ↑ PYTHONUNBUFFERED=1 artinya: print output langsung (jangan buffer)
# Supaya log training muncul real-time, tidak numpuk di akhir

# BARIS 8: Entry Point (Perintah Default)
# ---------------------------------------
# ENTRYPOINT = "Perintah apa yang dijalankan saat container start?"
# python train.py = jalankan script training kita
ENTRYPOINT ["python", "train.py"]

# ============================================================
# CARA PAKAI DOCKERFILE INI:
# ============================================================
#
# 1. Build image (buat "kotak"):
#    docker build -t my-god-trainer -f dockerfiles/standalone-text-trainer.dockerfile .
#
# 2. Run container (jalankan "kotak"):
#    docker run --gpus all my-god-trainer
#
# 3. Run dengan environment variables (seperti validator lakukan):
#    docker run --gpus all \
#      -e TASK_ID="test-001" \
#      -e MODEL="Qwen/Qwen2.5-0.5B" \
#      -e HOURS_TO_COMPLETE="1.0" \
#      my-god-trainer
#
# ============================================================