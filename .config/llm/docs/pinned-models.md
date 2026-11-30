# Pinned GGUF Model Inventory & Commit Hashes
This document tracks the exact Hugging Face snapshot commits, filenames, architectures, file sizes, and security audit status for all local GGUF models installed and managed by Lemonade on this workstation.
> **Security Audit Status**: All listed GGUF files have been scanned with [`gguf-radar`](https://github.com/BenGardiner/gguf-radar) v0.1.0 on 2026-11-30. Every model passed with **CLEAN** verdict (0 malicious payloads, 0 suspicious anomalies, 0 overlay bytes, 0 nonzero slack bytes, 0 Jinja template vulnerabilities).

## Pinned Models Specification

| Lemonade Model Name | Hugging Face Repository | Pinned Commit Hash | File / Variant | Size (GB) | Architecture | Status |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **user.K2-Horizon-MoVA-36B-A4B-GGUF-Q5_K_M** | [IFM/K2-Horizon-MoVA-36B-A4B-GGUF](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF/tree/00cce3151bdce384661cb33603853ccfe6209de9) | [`00cce3151b`](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF/commit/00cce3151bdce384661cb33603853ccfe6209de9) | `K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf` | 24.62 | `k2-horizon` | **CLEAN** |
| **user.K2-Horizon-MoVA-36B-A4B-GGUF-Q5_K_M-bartowski** | [bartowski/K2-Horizon-MoVA-36B-A4B-GGUF](https://huggingface.co/bartowski/K2-Horizon-MoVA-36B-A4B-GGUF/tree/67c2e8af33a85a9cb168bbb10df0da5020b5c863) | [`67c2e8af33`](https://huggingface.co/bartowski/K2-Horizon-MoVA-36B-A4B-GGUF/commit/67c2e8af33a85a9cb168bbb10df0da5020b5c863) | `K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf` | 24.88 | `k2-horizon` | **CLEAN** |
| **user.zai-org_GLM-4.7-Flash-GGUF-Q6_K** | [bartowski/zai-org_GLM-4.7-Flash-GGUF](https://huggingface.co/bartowski/zai-org_GLM-4.7-Flash-GGUF/tree/464d07505b441959737cd04d900f047469614c8d) | [`464d07505b`](https://huggingface.co/bartowski/zai-org_GLM-4.7-Flash-GGUF/commit/464d07505b441959737cd04d900f047469614c8d) | `zai-org_GLM-4.7-Flash-Q6_K.gguf` | 23.12 | `deepseek2` | **CLEAN** |
| **user.K2-Horizon-7B-Candor-Uncensored-GGUF-Q4_K_M** | [candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF](https://huggingface.co/candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF/tree/d1ee4ed2e5a945711f7fef9cf0cd2f420f6eb3f6) | [`d1ee4ed2e5`](https://huggingface.co/candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF/commit/d1ee4ed2e5a945711f7fef9cf0cd2f420f6eb3f6) | `K2-Horizon-7B-Candor-Uncensored-Q4_K_M.gguf` | 5.21 | `k2-horizon` | **CLEAN** |
| **user.Qwen3.8-27B-Candor-Uncensored-GGUF-Q4_K_M** | [candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF](https://huggingface.co/candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF/tree/3f2265053c7b387e89a15e8270c0688b5b1b656a) | [`3f2265053c`](https://huggingface.co/candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF/commit/3f2265053c7b387e89a15e8270c0688b5b1b656a) | `Qwen3.8-27B-Candor-Uncensored-Q4_K_M.gguf` | 15.66 | `qwen35` | **CLEAN** |
| **user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M (main), user.Qwen3.8-35B-A3B-Distill-GGUF-Qwen3.8-35B-A3B-Q5_K_M.gguf** | [empero-ai/Qwen3.8-35B-A3B-Distill-GGUF](https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/tree/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5) | [`b1f9d1dcc3`](https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/commit/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5) | `Qwen3.8-35B-A3B-Q5_K_M.gguf` | 23.61 | `qwen35moe` | **CLEAN** |
| **user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M (main), user.Qwen3.8-35B-A3B-Distill-GGUF-Qwen3.8-35B-A3B-Q5_K_M.gguf** | [empero-ai/Qwen3.8-35B-A3B-Distill-GGUF](https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/tree/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5) | [`b1f9d1dcc3`](https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/commit/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5) | `mmproj-Qwen3.8-35B-A3B-F16.gguf` | 0.84 | `clip` | **CLEAN** |
| **user.Moonlight-16B-A3B-Instruct-GGUF-Q4_K_M** | [gabriellarson/Moonlight-16B-A3B-Instruct-GGUF](https://huggingface.co/gabriellarson/Moonlight-16B-A3B-Instruct-GGUF/tree/6e9f9f427482f8231466c200351d0f4d28e9f6de) | [`6e9f9f4274`](https://huggingface.co/gabriellarson/Moonlight-16B-A3B-Instruct-GGUF/commit/6e9f9f427482f8231466c200351d0f4d28e9f6de) | `Moonlight-16B-A3B-Instruct-Q4_K_M.gguf` | 9.82 | `deepseek2` | **CLEAN** |
| **user.gemma-4-12B-it-qat (main), user.gemma-4-12B-it-qat (mmproj)** | [google/gemma-4-12B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/29d097773436b69ff9feafd636ab4cf873786537) | [`29d0977734`](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/commit/29d097773436b69ff9feafd636ab4cf873786537) | `gemma-4-12b-it-qat-q4_0.gguf` | 6.50 | `gemma4` | **CLEAN** |
| **user.gemma-4-12B-it-qat (main), user.gemma-4-12B-it-qat (mmproj)** | [google/gemma-4-12B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/29d097773436b69ff9feafd636ab4cf873786537) | [`29d0977734`](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/commit/29d097773436b69ff9feafd636ab4cf873786537) | `mmproj-gemma-4-12b-it-qat-q4_0.gguf` | 0.16 | `clip` | **CLEAN** |
| **(unregistered / cached)** | [mistralai/Ministral-3-3B-Instruct-2512-GGUF](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/tree/eb599d408350ea2bb60452cb86be7c7b2fc28227) | [`eb599d4083`](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/commit/eb599d408350ea2bb60452cb86be7c7b2fc28227) | `Ministral-3-3B-Instruct-2512-BF16-mmproj.gguf` | 0.78 | `clip` | **CLEAN** |
| **(unregistered / cached)** | [mistralai/Ministral-3-3B-Instruct-2512-GGUF](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/tree/eb599d408350ea2bb60452cb86be7c7b2fc28227) | [`eb599d4083`](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/commit/eb599d408350ea2bb60452cb86be7c7b2fc28227) | `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf` | 2.00 | `mistral3` | **CLEAN** |
| **(unregistered / cached)** | [nomic-ai/nomic-embed-text-v2-moe-GGUF](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF/tree/ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80) | [`ffbcf4c99e`](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF/commit/ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80) | `nomic-embed-text-v2-moe.Q8_0.gguf` | 0.48 | `nomic-bert-moe` | **CLEAN** |
| **(unregistered / cached)** | [unsloth/Qwen3-8B-GGUF](https://huggingface.co/unsloth/Qwen3-8B-GGUF/tree/a6adef130ffb23ddaf1a62fec9dced968c9bc482) | [`a6adef130f`](https://huggingface.co/unsloth/Qwen3-8B-GGUF/commit/a6adef130ffb23ddaf1a62fec9dced968c9bc482) | `Qwen3-8B-Q4_1.gguf` | 4.89 | `qwen3` | **CLEAN** |
| **(unregistered / cached)** | [unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/tree/7ce945e58ed3f09f9cf9c33a2122d86ac979b457) | [`7ce945e58e`](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/commit/7ce945e58ed3f09f9cf9c33a2122d86ac979b457) | `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` | 17.28 | `qwen3moe` | **CLEAN** |
| **(unregistered / cached)** | [unsloth/Qwen3-Coder-Next-GGUF](https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF/tree/ce09c67b53bc8739eef83fe67b2f5d293c270632) | [`ce09c67b53`](https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF/commit/ce09c67b53bc8739eef83fe67b2f5d293c270632) | `Qwen3-Coder-Next-MXFP4_MOE.gguf` | 44.73 | `qwen3next` | **CLEAN** |
| **(unregistered / cached)** | [unsloth/Qwen3.6-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/tree/a483e9e6cbd595906af30beda3187c2663a1118c) | [`a483e9e6cb`](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/commit/a483e9e6cbd595906af30beda3187c2663a1118c) | `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf` | 20.82 | `qwen35moe` | **CLEAN** |
| **(unregistered / cached)** | [unsloth/Qwen3.6-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/tree/a483e9e6cbd595906af30beda3187c2663a1118c) | [`a483e9e6cb`](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/commit/a483e9e6cbd595906af30beda3187c2663a1118c) | `mmproj-F16.gguf` | 0.84 | `clip` | **CLEAN** |
| **(unregistered / cached)** | [unsloth/gemma-3-270m-it-GGUF](https://huggingface.co/unsloth/gemma-3-270m-it-GGUF/tree/c90975dbd40c0c7b275fefaae758c3415c906238) | [`c90975dbd4`](https://huggingface.co/unsloth/gemma-3-270m-it-GGUF/commit/c90975dbd40c0c7b275fefaae758c3415c906238) | `gemma-3-270m-it-UD-IQ2_M.gguf` | 0.17 | `gemma3` | **CLEAN** |

---

## Detailed Snapshot Inventory

### K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf

- **Lemonade Model**: `user.K2-Horizon-MoVA-36B-A4B-GGUF-Q5_K_M`
- **Hugging Face Repo**: `https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF`
- **Exact Commit SHA**: `00cce3151bdce384661cb33603853ccfe6209de9`
- **Target GGUF File**: `K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf`
- **Payload Size**: 24.62 GB
- **Architecture**: `k2-horizon`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--IFM--K2-Horizon-MoVA-36B-A4B-GGUF/snapshots/00cce3151bdce384661cb33603853ccfe6209de9/K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF/resolve/00cce3151bdce384661cb33603853ccfe6209de9/K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf`

### K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf

- **Lemonade Model**: `user.K2-Horizon-MoVA-36B-A4B-GGUF-Q5_K_M-bartowski`
- **Hugging Face Repo**: `https://huggingface.co/bartowski/K2-Horizon-MoVA-36B-A4B-GGUF`
- **Exact Commit SHA**: `67c2e8af33a85a9cb168bbb10df0da5020b5c863`
- **Target GGUF File**: `K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf`
- **Payload Size**: 24.88 GB
- **Architecture**: `k2-horizon`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--bartowski--K2-Horizon-MoVA-36B-A4B-GGUF/snapshots/67c2e8af33a85a9cb168bbb10df0da5020b5c863/K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/bartowski/K2-Horizon-MoVA-36B-A4B-GGUF/resolve/67c2e8af33a85a9cb168bbb10df0da5020b5c863/K2-Horizon-MoVA-36B-A4B-Q5_K_M.gguf`

### zai-org_GLM-4.7-Flash-Q6_K.gguf

- **Lemonade Model**: `user.zai-org_GLM-4.7-Flash-GGUF-Q6_K`
- **Hugging Face Repo**: `https://huggingface.co/bartowski/zai-org_GLM-4.7-Flash-GGUF`
- **Exact Commit SHA**: `464d07505b441959737cd04d900f047469614c8d`
- **Target GGUF File**: `zai-org_GLM-4.7-Flash-Q6_K.gguf`
- **Payload Size**: 23.12 GB
- **Architecture**: `deepseek2`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--bartowski--zai-org_GLM-4.7-Flash-GGUF/snapshots/464d07505b441959737cd04d900f047469614c8d/zai-org_GLM-4.7-Flash-Q6_K.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/bartowski/zai-org_GLM-4.7-Flash-GGUF/resolve/464d07505b441959737cd04d900f047469614c8d/zai-org_GLM-4.7-Flash-Q6_K.gguf`

### K2-Horizon-7B-Candor-Uncensored-Q4_K_M.gguf

- **Lemonade Model**: `user.K2-Horizon-7B-Candor-Uncensored-GGUF-Q4_K_M`
- **Hugging Face Repo**: `https://huggingface.co/candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF`
- **Exact Commit SHA**: `d1ee4ed2e5a945711f7fef9cf0cd2f420f6eb3f6`
- **Target GGUF File**: `K2-Horizon-7B-Candor-Uncensored-Q4_K_M.gguf`
- **Payload Size**: 5.21 GB
- **Architecture**: `k2-horizon`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--candor-lab--K2-Horizon-7B-Candor-Uncensored-GGUF/snapshots/d1ee4ed2e5a945711f7fef9cf0cd2f420f6eb3f6/K2-Horizon-7B-Candor-Uncensored-Q4_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF/resolve/d1ee4ed2e5a945711f7fef9cf0cd2f420f6eb3f6/K2-Horizon-7B-Candor-Uncensored-Q4_K_M.gguf`

### Qwen3.8-27B-Candor-Uncensored-Q4_K_M.gguf

- **Lemonade Model**: `user.Qwen3.8-27B-Candor-Uncensored-GGUF-Q4_K_M`
- **Hugging Face Repo**: `https://huggingface.co/candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF`
- **Exact Commit SHA**: `3f2265053c7b387e89a15e8270c0688b5b1b656a`
- **Target GGUF File**: `Qwen3.8-27B-Candor-Uncensored-Q4_K_M.gguf`
- **Payload Size**: 15.66 GB
- **Architecture**: `qwen35`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--candor-lab--Qwen3.8-27B-Candor-Uncensored-GGUF/snapshots/3f2265053c7b387e89a15e8270c0688b5b1b656a/Qwen3.8-27B-Candor-Uncensored-Q4_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF/resolve/3f2265053c7b387e89a15e8270c0688b5b1b656a/Qwen3.8-27B-Candor-Uncensored-Q4_K_M.gguf`

### Qwen3.8-35B-A3B-Q5_K_M.gguf

- **Lemonade Model**: `user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M (main), user.Qwen3.8-35B-A3B-Distill-GGUF-Qwen3.8-35B-A3B-Q5_K_M.gguf`
- **Hugging Face Repo**: `https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF`
- **Exact Commit SHA**: `b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5`
- **Target GGUF File**: `Qwen3.8-35B-A3B-Q5_K_M.gguf`
- **Payload Size**: 23.61 GB
- **Architecture**: `qwen35moe`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--empero-ai--Qwen3.8-35B-A3B-Distill-GGUF/snapshots/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5/Qwen3.8-35B-A3B-Q5_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/resolve/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5/Qwen3.8-35B-A3B-Q5_K_M.gguf`

### mmproj-Qwen3.8-35B-A3B-F16.gguf

- **Lemonade Model**: `user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M (main), user.Qwen3.8-35B-A3B-Distill-GGUF-Qwen3.8-35B-A3B-Q5_K_M.gguf`
- **Hugging Face Repo**: `https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF`
- **Exact Commit SHA**: `b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5`
- **Target GGUF File**: `mmproj-Qwen3.8-35B-A3B-F16.gguf`
- **Payload Size**: 0.84 GB
- **Architecture**: `clip`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--empero-ai--Qwen3.8-35B-A3B-Distill-GGUF/snapshots/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5/mmproj-Qwen3.8-35B-A3B-F16.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/resolve/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5/mmproj-Qwen3.8-35B-A3B-F16.gguf`

### Moonlight-16B-A3B-Instruct-Q4_K_M.gguf

- **Lemonade Model**: `user.Moonlight-16B-A3B-Instruct-GGUF-Q4_K_M`
- **Hugging Face Repo**: `https://huggingface.co/gabriellarson/Moonlight-16B-A3B-Instruct-GGUF`
- **Exact Commit SHA**: `6e9f9f427482f8231466c200351d0f4d28e9f6de`
- **Target GGUF File**: `Moonlight-16B-A3B-Instruct-Q4_K_M.gguf`
- **Payload Size**: 9.82 GB
- **Architecture**: `deepseek2`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--gabriellarson--Moonlight-16B-A3B-Instruct-GGUF/snapshots/6e9f9f427482f8231466c200351d0f4d28e9f6de/Moonlight-16B-A3B-Instruct-Q4_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/gabriellarson/Moonlight-16B-A3B-Instruct-GGUF/resolve/6e9f9f427482f8231466c200351d0f4d28e9f6de/Moonlight-16B-A3B-Instruct-Q4_K_M.gguf`

### gemma-4-12b-it-qat-q4_0.gguf

- **Lemonade Model**: `user.gemma-4-12B-it-qat (main), user.gemma-4-12B-it-qat (mmproj)`
- **Hugging Face Repo**: `https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf`
- **Exact Commit SHA**: `29d097773436b69ff9feafd636ab4cf873786537`
- **Target GGUF File**: `gemma-4-12b-it-qat-q4_0.gguf`
- **Payload Size**: 6.50 GB
- **Architecture**: `gemma4`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--google--gemma-4-12B-it-qat-q4_0-gguf/snapshots/29d097773436b69ff9feafd636ab4cf873786537/gemma-4-12b-it-qat-q4_0.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/resolve/29d097773436b69ff9feafd636ab4cf873786537/gemma-4-12b-it-qat-q4_0.gguf`

### mmproj-gemma-4-12b-it-qat-q4_0.gguf

- **Lemonade Model**: `user.gemma-4-12B-it-qat (main), user.gemma-4-12B-it-qat (mmproj)`
- **Hugging Face Repo**: `https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf`
- **Exact Commit SHA**: `29d097773436b69ff9feafd636ab4cf873786537`
- **Target GGUF File**: `mmproj-gemma-4-12b-it-qat-q4_0.gguf`
- **Payload Size**: 0.16 GB
- **Architecture**: `clip`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--google--gemma-4-12B-it-qat-q4_0-gguf/snapshots/29d097773436b69ff9feafd636ab4cf873786537/mmproj-gemma-4-12b-it-qat-q4_0.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/resolve/29d097773436b69ff9feafd636ab4cf873786537/mmproj-gemma-4-12b-it-qat-q4_0.gguf`

### Ministral-3-3B-Instruct-2512-BF16-mmproj.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF`
- **Exact Commit SHA**: `eb599d408350ea2bb60452cb86be7c7b2fc28227`
- **Target GGUF File**: `Ministral-3-3B-Instruct-2512-BF16-mmproj.gguf`
- **Payload Size**: 0.78 GB
- **Architecture**: `clip`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--mistralai--Ministral-3-3B-Instruct-2512-GGUF/snapshots/eb599d408350ea2bb60452cb86be7c7b2fc28227/Ministral-3-3B-Instruct-2512-BF16-mmproj.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/resolve/eb599d408350ea2bb60452cb86be7c7b2fc28227/Ministral-3-3B-Instruct-2512-BF16-mmproj.gguf`

### Ministral-3-3B-Instruct-2512-Q4_K_M.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF`
- **Exact Commit SHA**: `eb599d408350ea2bb60452cb86be7c7b2fc28227`
- **Target GGUF File**: `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf`
- **Payload Size**: 2.00 GB
- **Architecture**: `mistral3`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--mistralai--Ministral-3-3B-Instruct-2512-GGUF/snapshots/eb599d408350ea2bb60452cb86be7c7b2fc28227/Ministral-3-3B-Instruct-2512-Q4_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/resolve/eb599d408350ea2bb60452cb86be7c7b2fc28227/Ministral-3-3B-Instruct-2512-Q4_K_M.gguf`

### nomic-embed-text-v2-moe.Q8_0.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF`
- **Exact Commit SHA**: `ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80`
- **Target GGUF File**: `nomic-embed-text-v2-moe.Q8_0.gguf`
- **Payload Size**: 0.48 GB
- **Architecture**: `nomic-bert-moe`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--nomic-ai--nomic-embed-text-v2-moe-GGUF/snapshots/ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80/nomic-embed-text-v2-moe.Q8_0.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF/resolve/ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80/nomic-embed-text-v2-moe.Q8_0.gguf`

### Qwen3-8B-Q4_1.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/unsloth/Qwen3-8B-GGUF`
- **Exact Commit SHA**: `a6adef130ffb23ddaf1a62fec9dced968c9bc482`
- **Target GGUF File**: `Qwen3-8B-Q4_1.gguf`
- **Payload Size**: 4.89 GB
- **Architecture**: `qwen3`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--unsloth--Qwen3-8B-GGUF/snapshots/a6adef130ffb23ddaf1a62fec9dced968c9bc482/Qwen3-8B-Q4_1.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/unsloth/Qwen3-8B-GGUF/resolve/a6adef130ffb23ddaf1a62fec9dced968c9bc482/Qwen3-8B-Q4_1.gguf`

### Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF`
- **Exact Commit SHA**: `7ce945e58ed3f09f9cf9c33a2122d86ac979b457`
- **Target GGUF File**: `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`
- **Payload Size**: 17.28 GB
- **Architecture**: `qwen3moe`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--unsloth--Qwen3-Coder-30B-A3B-Instruct-GGUF/snapshots/7ce945e58ed3f09f9cf9c33a2122d86ac979b457/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/resolve/7ce945e58ed3f09f9cf9c33a2122d86ac979b457/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`

### Qwen3-Coder-Next-MXFP4_MOE.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF`
- **Exact Commit SHA**: `ce09c67b53bc8739eef83fe67b2f5d293c270632`
- **Target GGUF File**: `Qwen3-Coder-Next-MXFP4_MOE.gguf`
- **Payload Size**: 44.73 GB
- **Architecture**: `qwen3next`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--unsloth--Qwen3-Coder-Next-GGUF/snapshots/ce09c67b53bc8739eef83fe67b2f5d293c270632/Qwen3-Coder-Next-MXFP4_MOE.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF/resolve/ce09c67b53bc8739eef83fe67b2f5d293c270632/Qwen3-Coder-Next-MXFP4_MOE.gguf`

### Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF`
- **Exact Commit SHA**: `a483e9e6cbd595906af30beda3187c2663a1118c`
- **Target GGUF File**: `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`
- **Payload Size**: 20.82 GB
- **Architecture**: `qwen35moe`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--unsloth--Qwen3.6-35B-A3B-GGUF/snapshots/a483e9e6cbd595906af30beda3187c2663a1118c/Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/resolve/a483e9e6cbd595906af30beda3187c2663a1118c/Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`

### mmproj-F16.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF`
- **Exact Commit SHA**: `a483e9e6cbd595906af30beda3187c2663a1118c`
- **Target GGUF File**: `mmproj-F16.gguf`
- **Payload Size**: 0.84 GB
- **Architecture**: `clip`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--unsloth--Qwen3.6-35B-A3B-GGUF/snapshots/a483e9e6cbd595906af30beda3187c2663a1118c/mmproj-F16.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/resolve/a483e9e6cbd595906af30beda3187c2663a1118c/mmproj-F16.gguf`

### gemma-3-270m-it-UD-IQ2_M.gguf

- **Lemonade Model**: `(unregistered / cached)`
- **Hugging Face Repo**: `https://huggingface.co/unsloth/gemma-3-270m-it-GGUF`
- **Exact Commit SHA**: `c90975dbd40c0c7b275fefaae758c3415c906238`
- **Target GGUF File**: `gemma-3-270m-it-UD-IQ2_M.gguf`
- **Payload Size**: 0.17 GB
- **Architecture**: `gemma3`
- **Local Cache Snapshot**: `C:/Users/Ben Gardiner/.cache/huggingface/hub/models--unsloth--gemma-3-270m-it-GGUF/snapshots/c90975dbd40c0c7b275fefaae758c3415c906238/gemma-3-270m-it-UD-IQ2_M.gguf`
- **Direct HuggingFace Download URL**: `https://huggingface.co/unsloth/gemma-3-270m-it-GGUF/resolve/c90975dbd40c0c7b275fefaae758c3415c906238/gemma-3-270m-it-UD-IQ2_M.gguf`

---

## Lemonade Model Pinning Mechanics

### Can Models Be Pinned in Lemonade?

**Yes, through two complementary mechanisms:**

#### 1. Native Hugging Face Cache Snapshot Isolation (Default)
When Lemonade downloads a model from Hugging Face via `download_from_huggingface` in `src/cpp/server/model_manager.cpp`, it:
1. Queries `https://huggingface.co/api/models/{repo_id}` to retrieve the remote commit SHA (`model_info["sha"]`).
2. Creates an immutable snapshot folder: `~/.cache/huggingface/hub/models--<org>--<repo>/snapshots/<commit_hash>/`.
3. Populates `refs/main` pointing to `<commit_hash>`.
4. During subsequent model loads and inference requests, Lemonade's `ModelManager::resolve_model_path()` recursively traverses the local cache and resolves the existing `.gguf` file inside `snapshots/<commit_hash>/` without querying Hugging Face.

*Important Caveat*: Lemonade's checkpoint parser (`checkpoint_to_repo_id`) splits strictly on `:` (`<repo_id>:<variant>`) and does **not** parse HuggingFace git commit references (e.g. `repo@commit:variant` will cause HuggingFace API queries to return 404). Furthermore, invoking `lemonade pull <model>` or re-registering will query Hugging Face API for the latest `main` commit and create a new snapshot folder.

#### 2. Absolute Commit-Locked Pinning (`source: "local_path"`)
To guarantee 100% immutable pinning that completely disconnects Lemonade from remote APIs and prevents accidental auto-updates, Lemonade supports the `source: "local_path"` configuration in `~/.config/lemonade/user_models.json`:

```json
{
  "user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M": {
    "checkpoint": "C:/Users/Ben Gardiner/.cache/huggingface/hub/models--empero-ai--Qwen3.8-35B-A3B-Distill-GGUF/snapshots/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5/Qwen3.8-35B-A3B-Q5_K_M.gguf",
    "recipe": "llamacpp",
    "source": "local_path",
    "suggested": true
  }
}
```

In `src/cpp/server/model_manager.cpp`:
```cpp
// Local path models use checkpoint as-is (absolute path to file)
if (info.source == "local_path") {
    return checkpoint;
}
```
When `source: "local_path"` is present, Lemonade resolves the checkpoint path verbatim without checking Hugging Face cache structures or contacting any external network endpoint.

---

## Verifying Integrity with GGUF-Radar

To audit all local model payloads against malicious code execution, zero-scale tensor attacks, overlay data payloads, or Jinja template tampering:

```powershell
gguf-radar scan "$HOME\.cache\huggingface\hub"
```

To output the machine-readable JSON report:
```powershell
gguf-radar scan --json "$HOME\.cache\huggingface\hub"
```
