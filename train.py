"""
🎓 My First G.O.D Training Script
==================================
Script ini akan dijalankan oleh Validator di GPU mereka.
Tugasnya: melatih (fine-tune) model AI menggunakan dataset yang diberikan.

Alur kerja:
1. Validator kasih: model name, dataset, waktu limit
2. Script ini: load model → load data → train → save hasil
3. Validator: ambil hasil → evaluate → kasih score
"""

# ============================================================
# BAGIAN 1: Import Library (Memanggil "alat-alat" yang dibutuhkan)
# ============================================================

import os        # Untuk baca environment variables & manipulasi folder
import json      # Untuk baca/tulis file JSON (format data)
import time      # Untuk tracking waktu (berapa lama training)
from pathlib import Path  # Untuk manipulasi path folder yang lebih mudah

# ============================================================
# BAGIAN 2: Fungsi Utama Training
# ============================================================

def train():
    """
    Fungsi utama yang melakukan proses training.
    Ini yang akan dipanggil saat validator menjalankan script kamu.
    """

    # ----------------------------------------------------------
    # LANGKAH 1: Baca Parameter dari Validator
    # ----------------------------------------------------------
    # Validator mengirim parameter via environment variables.
    # os.environ.get("NAMA", "nilai_default") artinya:
    #   "Cari variabel bernama NAMA, kalau tidak ada pakai nilai_default"

    task_id = os.environ.get("TASK_ID", "unknown_task")
    # ↑ ID unik turnamen ini (seperti nomor ujian)

    model_name = os.environ.get("MODEL", "Qwen/Qwen2.5-0.5B")
    # ↑ Nama model AI yang harus dilatih (dari Hugging Face)

    dataset_path = os.environ.get("DATASET", "")
    # ↑ Lokasi file dataset (data untuk belajar)

    hours_to_complete = float(os.environ.get("HOURS_TO_COMPLETE", "1.0"))
    # ↑ Berapa jam waktu yang diberikan untuk training

    expected_repo_name = os.environ.get("EXPECTED_REPO_NAME", "trained_model")
    # ↑ Nama folder output yang diharapkan validator

    # ----------------------------------------------------------
    # LANGKAH 2: Tentukan Lokasi Output
    # ----------------------------------------------------------
    # WAJIB: Model harus disimpan di path ini agar validator bisa menemukannya
    # Format: /app/checkpoints/{task_id}/{expected_repo_name}

    output_path = f"/app/checkpoints/{task_id}/{expected_repo_name}"

    # Untuk testing lokal (bukan di validator), pakai folder lokal
    if not os.path.exists("/app/checkpoints"):
        output_path = f"checkpoints/{task_id}/{expected_repo_name}"

    # Buat folder output kalau belum ada
    os.makedirs(output_path, exist_ok=True)

    # ----------------------------------------------------------
    # LANGKAH 3: Tampilkan Informasi Training
    # ----------------------------------------------------------
    print("=" * 60)
    print("🚀 MEMULAI TRAINING - My G.O.D Trainer")
    print("=" * 60)
    print(f"📋 Task ID:        {task_id}")
    print(f"🤖 Model:          {model_name}")
    print(f"📚 Dataset:        {dataset_path}")
    print(f"⏰ Time Limit:     {hours_to_complete} hours")
    print(f"💾 Output Path:    {output_path}")
    print(f"📁 Expected Name:  {expected_repo_name}")
    print("=" * 60)

    # ----------------------------------------------------------
    # LANGKAH 4: Proses Training (Simulasi)
    # ----------------------------------------------------------
    # Di versi dummy ini, kita simulasi proses training.
    # Di versi nyata, kamu akan:
    #   - Load model dari HuggingFace
    #   - Load dataset
    #   - Configure LoRA (teknik fine-tuning efisien)
    #   - Run training loop
    #   - Save model

    start_time = time.time()  # Catat waktu mulai

    print("\n📚 Langkah 1: Loading dataset...")
    time.sleep(1)  # Simulasi waktu loading
    print("   ✅ Dataset loaded successfully")

    print("\n🤖 Langkah 2: Loading model...")
    time.sleep(1)  # Simulasi waktu loading model
    print(f"   ✅ Model '{model_name}' loaded successfully")

    print("\n🔧 Langkah 3: Configuring LoRA adapter...")
    time.sleep(1)  # Simulasi konfigurasi
    print("   ✅ LoRA configured (r=8, alpha=32)")

    print("\n🏋️ Langkah 4: Training...")
    # Simulasi 3 epoch training
    # Epoch = satu putaran penuh membaca semua data
    for epoch in range(1, 4):
        # Loss = ukuran kesalahan model (makin kecil makin bagus)
        loss = 2.5 - (epoch * 0.6)
        accuracy = 0.5 + (epoch * 0.15)
        print(f"   Epoch {epoch}/3 - Loss: {loss:.2f} - Accuracy: {accuracy:.2f}")
        time.sleep(1)

    # Hitung total waktu training
    training_time = time.time() - start_time

    print(f"\n💾 Langkah 5: Saving model to {output_path}...")

    # ----------------------------------------------------------
    # LANGKAH 5: Save Model & Metadata
    # ----------------------------------------------------------
    # Di versi nyata, kamu save model weights + tokenizer.
    # Di sini kita save file JSON sebagai placeholder.

    # Save model info (metadata)
    model_info = {
        "model_name": model_name,
        "task_id": task_id,
        "final_loss": 0.7,
        "final_accuracy": 0.95,
        "epochs_completed": 3,
        "training_time_seconds": round(training_time, 2),
        "lora_config": {
            "r": 8,
            "lora_alpha": 32,
            "target_modules": ["q_proj", "v_proj"],
            "lora_dropout": 0.05
        },
        "status": "success"
    }

    # Tulis metadata ke file JSON
    with open(f"{output_path}/model_info.json", "w") as f:
        json.dump(model_info, f, indent=2)

    # Buat file adapter_config.json (wajib ada untuk LoRA)
    adapter_config = {
        "base_model_name_or_path": model_name,
        "task_type": "CAUSAL_LM",
        "r": 8,
        "lora_alpha": 32,
        "lora_dropout": 0.05,
        "target_modules": ["q_proj", "v_proj"],
        "bias": "none",
        "fan_in_fan_out": False,
        "modules_to_save": None
    }

    with open(f"{output_path}/adapter_config.json", "w") as f:
        json.dump(adapter_config, f, indent=2)

    # ----------------------------------------------------------
    # LANGKAH 6: Selesai!
    # ----------------------------------------------------------
    print("   ✅ Model saved successfully!")
    print("\n" + "=" * 60)
    print("✅ TRAINING SELESAI!")
    print(f"⏱️  Total time: {training_time:.2f} seconds")
    print(f"💾 Model saved to: {output_path}")
    print("=" * 60)

    return model_info


# ============================================================
# BAGIAN 3: Entry Point (Titik Masuk Program)
# ============================================================
# Ketika Python menjalankan file ini, kode di bawah yang dieksekusi pertama

if __name__ == "__main__":
    # ↑ Baris ini artinya: "Kalau file ini dijalankan langsung (bukan di-import)"
    result = train()  # Panggil fungsi train()
    print(f"\n📊 Final Result: {json.dumps(result, indent=2)}")