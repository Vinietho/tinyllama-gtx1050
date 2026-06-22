# TinyLlama on GTX 1050 (2GB VRAM)

Optimized local AI coding assistant running TinyLlama 1.1B Q4_0 on NVIDIA GTX 1050 with 2GB VRAM.

## Results

| Metric | Value |
|--------|-------|
| Speed | **77.9 tok/s** |
| Context | 4096 tokens |
| VRAM | 1363 MiB |
| Quality | 85% (17/20 coding tasks) |
| Model | TinyLlama 1.1B Q4_0 (608 MB) |
| Engine | llama.cpp b9754 (CUDA 12.4) |

## Quick Start

### 1. Download Model
```bash
# Download TinyLlama 1.1B Q4_0 GGUF
# Place in llama-cpp/ directory
```

### 2. Start Server
```bash
llama-server.exe -m tinyllama-q4_0.gguf -fa on -b 512 -t 4 --ctx-size 4096 --port 8080 --parallel 1 -fit off --no-warmup
```

### 3. Use Client
```bash
# Completion-style prompt (best quality)
python ai_client.py "def sum_two(a, b):"

# Natural language (auto-converted)
python ai_client.py "напиши функцию сложения двух чисел"

# Execute and test
python ai_client.py --execute "def sum_two(a, b):" "assert sum_two(2,3)==5"
```

## Key Optimizations

### Completion-Style Prompts
The single biggest optimization. Using `"def func():\n    return "` instead of `"Write a function that..."` improves quality from 40% to 100%.

### Flash Attention
`-fa on` enables Flash Attention for faster inference on Pascal GPUs.

### Optimal Batch Size
`-b 512` is optimal for GTX 1050. Larger or smaller batches reduce performance.

### -fit off Flag
Required for GPU offload in llama.cpp b9754. Without it, server crashes with "failed to fit params to free device memory".

## Acceleration Tests (June 2026)

| Config | Speed (tok/s) | VRAM | Verdict |
|--------|--------------|------|---------|
| Baseline (f16 KV, ctx 4096) | **77.9** | 1363 MiB | Best speed |
| q8_0 KV cache | 20.9 | 1501 MiB | **AVOID** — 73% slower |
| q4_0 KV cache, ctx 4096 | 61.2 | 1441 MiB | 21% slower |
| **q4_0 KV cache, ctx 8192** | **71.9** | **1465 MiB** | **Best balance** |
| ngram-cache spec | 73.1 | — | 6% slower |
| ngram-simple spec | 77.3 | — | Same as baseline |
| small batch (256/128) | 75.8 | — | 3% slower |
| large batch (1024/512) | 73.1 | — | 6% slower |

## Files

- `ai_client.py` - Python client with auto-conversion
- `prompt_router.py` - Dynamic prompt routing
- `memory_setup.py` - SQLite knowledge base setup
- `memory.db` - Knowledge base (10 examples)
- `start_server.bat` - Server launcher
- `benchmark_results.json` - Test results
- `FINAL_REPORT.md` - Detailed report

## Requirements

- Windows 10/11
- NVIDIA GPU with CUDA 12.4 support
- Python 3.10+
- llama.cpp b9754 with CUDA

## License

MIT
