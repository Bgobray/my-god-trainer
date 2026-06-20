# 🎓 My First G.O.D Trainer

Repository ini adalah **training script sederhana** untuk berpartisipasi dalam turnamen G.O.D (Gradients On Demand) di Bittensor Subnet 56.

## 📖 Apa itu G.O.D?

G.O.D adalah **kompetisi AI training** di jaringan Bittensor, di mana:

- **Miner** (kamu) menulis script untuk melatih model AI
- **Validator** menjalankan script kamu di GPU mereka dan menilai hasilnya
- **Pemenang** mendapat reward dalam bentuk token TAO

## 🎯 Alur Turnamen (Analogi MasterChef)

Bayangkan ini seperti lomba masak:

1. **Juri (Validator)** buat tantangan: "Masak nasi goreng dengan bahan X, waktu 1 jam"
2. **Peserta (Miner)** kirim resep: "Ini resep saya di GitHub, commit abc123"
3. **Juri masak semua resep** di dapur mereka (GPU):
   - Clone repo peserta
   - Build Docker container
   - Jalankan training script
   - Evaluate hasilnya
4. **Juri ranking peserta**:
   - 🥇 Miner A: Loss 0.15 (paling bagus)
   - 🥈 Miner B: Loss 0.22
   - 🥉 Miner C: Loss 0.31
5. **Pemenang dapat hadiah TAO** 💰

## 📁 Struktur Repository

```
my-god-trainer/
├── train.py                                    # Script training utama
├── requirements.txt                            # Daftar library Python
├── Dockerfile                                  # Definisi container Docker
├── LICENSE.md                                  # Lisensi Apache 2.0
├── NOTICE                                      # Notice file (wajib G.O.D)
└── README.md                                   # Dokumentasi ini
```

## 🚀 Cara Kerja

### 1. **train.py** - Script Training

File ini berisi logika training yang akan dijalankan validator.

**Versi saat ini:** Dummy/simulasi (belum training AI yang sebenarnya)
**Versi berikutnya:** Akan menggunakan transformers, PEFT/LoRA, datasets

**Apa yang dilakukan:**

- Baca parameter dari environment variables (TASK_ID, MODEL, HOURS_TO_COMPLETE, dll)
- Load dataset (simulasi)
- Load model (simulasi)
- Training loop (simulasi 3 epoch)
- Save hasil ke `/app/checkpoints/{task_id}/{expected_repo_name}`

**Kenapa save di path itu?**
Karena validator akan mengambil model dari path tersebut untuk evaluasi.

### 2. **Dockerfile** - Lingkungan Training

File ini mendefinisikan "kotak virtual" (container) yang berisi semua tools yang dibutuhkan.

**Base Image:** `python:3.11-slim` (Python 3.11 versi ringan)

**Isi container:**

- Python 3.11
- System dependencies (git, curl, build tools)
- Python libraries (dari requirements.txt)
- Script training (train.py)

**Kenapa pakai Docker?**
Supaya validator bisa jalankan script kamu di lingkungan yang konsisten, tidak peduli OS apa yang mereka pakai.

### 3. **requirements.txt** - Daftar Library

Berisi semua library Python yang dibutuhkan:

- scipy (untuk versi dummy saat ini)
- transformers, peft, datasets, trl, torch (untuk versi nyata nanti)

## 🧪 Cara Test Lokal

### Test train.py tanpa Docker:

```bash
# Set environment variables
export TASK_ID="test-001"
export MODEL="Qwen/Qwen2.5-0.5B"
export HOURS_TO_COMPLETE="1.0"
export EXPECTED_REPO_NAME="my_model"

# Jalankan script
python train.py
```

**Output yang diharapkan:**

```
============================================================
🚀 MEMULAI TRAINING - My G.O.D Trainer
============================================================
📋 Task ID:        test-001
🤖 Model:          Qwen/Qwen2.5-0.5B
📚 Dataset:
⏰ Time Limit:     1.0 hours
💾 Output Path:    checkpoints/test-001/my_model
📁 Expected Name:  my_model
============================================================

📚 Langkah 1: Loading dataset...
   ✅ Dataset loaded successfully

🤖 Langkah 2: Loading model...
   ✅ Model 'Qwen/Qwen2.5-0.5B' loaded successfully

🔧 Langkah 3: Configuring LoRA adapter...
   ✅ LoRA configured (r=8, alpha=32)

🏋️ Langkah 4: Training...
   Epoch 1/3 - Loss: 1.90 - Accuracy: 0.65
   Epoch 2/3 - Loss: 1.30 - Accuracy: 0.80
   Epoch 3/3 - Loss: 0.70 - Accuracy: 0.95

💾 Langkah 5: Saving model to checkpoints/test-001/my_model...
   ✅ Model saved successfully!

============================================================
✅ TRAINING SELESAI!
⏱️  Total time: 6.00 seconds
💾 Model saved to: checkpoints/test-001/my_model
============================================================
```

### Test dengan Docker:

```bash
# Build Docker image
docker build -t my-god-trainer -f dockerfiles/standalone-text-trainer.dockerfile .

# Run container
docker run --gpus all \
  -e TASK_ID="test-001" \
  -e MODEL="Qwen/Qwen2.5-0.5B" \
  -e HOURS_TO_COMPLETE="1.0" \
  -e EXPECTED_REPO_NAME="my_model" \
  my-god-trainer
```

## 📊 Environment Variables yang Digunakan

Validator akan set environment variables ini saat menjalankan container kamu:

| Variable             | Deskripsi                  | Contoh                       |
| -------------------- | -------------------------- | ---------------------------- |
| `TASK_ID`            | ID unik turnamen           | `"abc123-def456"`            |
| `MODEL`              | Nama model Hugging Face    | `"Qwen/Qwen2.5-0.5B"`        |
| `DATASET`            | Path ke dataset            | `"/app/datasets/train.json"` |
| `HOURS_TO_COMPLETE`  | Batas waktu training (jam) | `"1.0"`                      |
| `EXPECTED_REPO_NAME` | Nama folder output         | `"my_model"`                 |

## 🎯 Istilah Penting

| Istilah        | Arti Sederhana             | Analogi                                             |
| -------------- | -------------------------- | --------------------------------------------------- |
| **Model**      | AI yang akan dilatih       | Otak kosong yang mau diajar                         |
| **Dataset**    | Data untuk belajar         | Buku pelajaran                                      |
| **Epoch**      | Satu putaran belajar       | Baca buku 1x dari awal sampai akhir                 |
| **Loss**       | Skor kesalahan             | Nilai ujian (makin rendah makin bagus)              |
| **Training**   | Proses belajar             | Sekolah/kuliah                                      |
| **Checkpoint** | Snapshot model             | Foto rapor tiap semester                            |
| **LoRA**       | Teknik fine-tuning efisien | Belajar cepat dengan fokus pada bagian penting saja |

## 🔄 Roadmap Pengembangan

### Saat Ini (Versi Dummy):

- ✅ Script training simulasi
- ✅ Save metadata ke JSON
- ✅ Bisa dijalankan lokal & Docker

### Berikutnya (Versi Nyata):

- ⬜ Load model dari Hugging Face
- ⬜ Load dataset dari Hugging Face
- ⬜ Fine-tune dengan LoRA/PEFT
- ⬜ Save model weights yang sebenarnya
- ⬜ Support multi-GPU dengan accelerate

### Masa Depan (Versi Kompetitif):

- ⬜ Optimasi hyperparameters
- ⬜ Advanced training techniques (DPO, GRPO)
- ⬜ Custom reward functions
- ⬜ Submit ke turnamen testnet
- ⬜ Pindah ke mainnet dan earn TAO! 💰

## 📝 Lisensi

Apache License 2.0 - Lihat file [LICENSE.md](LICENSE.md)

## 🔗 Link Berguna

- [G.O.D Repository](https://github.com/gradients-ai/G.O.D)
- [Bittensor](https://bittensor.com/)
- [Hugging Face](https://huggingface.co/)
- [PEFT/LoRA Documentation](https://huggingface.co/docs/peft)

---

**Repository ini dibuat sebagai langkah pertama belajar G.O.D mining!** 🚀
