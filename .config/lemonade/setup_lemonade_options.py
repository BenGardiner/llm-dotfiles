"""Setup script to configure per-model context window sizes and performance options in Lemonade Server.

Ensures that Qwen3-Coder-30B runs at 128K context (to avoid GPU/RAM buffer crashes),
Qwen3.8-35B-A3B-Distill runs at 256K context with multi-head unified KV caching
(--parallel 3 --kv-unified --cache-ram 32768) for Goose architect + fast-coder + cache-head warming,
Qwen3.6-35B / GLM-4.7-Flash run at full context headroom (202K-256K),
and all ROCm GGUF models (including Gemma-4-12B-QAT, Qwen3-8B, K2-Horizon, DeepSeek, Qwen4-UD)
are configured with FlashAttention and Q8_0 KV cache quantization.

Syncs both ~/.config/lemonade/recipe_options.json and any embedded recipe_options
inside ~/.config/lemonade/user_models.json, then pushes live updates via REST API.
"""

import os
import json
import subprocess
import urllib.request
import urllib.error

ROCM_OPTIMIZED_ARGS = "--n-gpu-layers 99 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --parallel 1"
ROCM_MULTIHEAD_ARGS = "--n-gpu-layers 99 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --parallel 3 --kv-unified --cache-ram 32768 --batch-size 4096 --ubatch-size 1024"

RECIPE_OPTIONS = {
    "builtin.Qwen3-Coder-30B-A3B-Instruct-GGUF": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.Qwen3-Coder-Next-GGUF": {
        "ctx_size": 65536,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.Qwen3.6-35B-A3B-GGUF": {
        "ctx_size": 262144,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M": {
        "ctx_size": 262144,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_MULTIHEAD_ARGS,
        "merge_args": True,
    },
    "user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M": {
        "ctx_size": 262144,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_MULTIHEAD_ARGS,
        "merge_args": True,
    },
    "Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M": {
        "ctx_size": 262144,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_MULTIHEAD_ARGS,
        "merge_args": True,
    },
    "builtin.Qwen3-8B-GGUF": {
        "ctx_size": 32768,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.Gemma-3-4b-it-GGUF": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.Gemma-4-E2B-it-GGUF": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.Gemma-4-E2B-it-GGUF": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "Gemma-4-E2B-it-GGUF": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.Ministral-3-3B-Instruct-2512-GGUF": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.K2-Horizon-0.9B-GGUF": {
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.K2-Horizon-3.7B-GGUF": {
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.K2-Horizon-7B-GGUF": {
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "builtin.qwen3-8b-FLM": {"ctx_size": 65536},
    "builtin.Qwen3-4B-Hybrid": {"ctx_size": 32768},
    "builtin.Qwen2.5-Coder-7B-Instruct-NPU": {"ctx_size": 32768},
    "builtin.qwen3.8-mtp-27b-FLM": {"ctx_size": 8192},
    "builtin.Qwen3.8-27B-GGUF": {
        "ctx_size": 8192,
        "llamacpp_args": "--reasoning off --spec-type draft-mtp --parallel 1",
        "merge_args": False,
    },
    "builtin.zai-org_GLM-4.7-Flash-GGUF-Q6_K": {
        "ctx_size": 202752,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.K2-Horizon-MoVA-36B-A4B-GGUF-Q5_K_M": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.K2-Horizon-7B-Candor-Uncensored-GGUF-Q4_K_M": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.zai-org_GLM-4.7-Flash-GGUF-Q6_K": {
        "ctx_size": 202752,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.Qwen4-35B-A3B-GGUF-UD-Q5_K_M": {
        "ctx_size": 262144,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_MULTIHEAD_ARGS,
        "merge_args": True,
    },
    "user.DeepSeek-R1-Distill-Qwen-32B-GGUF-Q4_K_M": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.Qwen2.5-Coder-7B-GGUF": {
        "ctx_size": 32768,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.Qwen2.5-Coder-7B-Instruct-GGUF": {
        "ctx_size": 32768,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.gemma-4-12B-it-qat": {
        "ctx_size": 131072,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
    "user.Qwen2.5-Coder-7B-Instruct-GGUF-Q4_K_M": {
        "ctx_size": 32768,
        "llamacpp_backend": "rocm",
        "llamacpp_args": ROCM_OPTIMIZED_ARGS,
        "merge_args": True,
    },
}

def update_file_config():
    user_profile = os.environ.get("USERPROFILE") or os.path.expanduser("~")
    config_dir = os.path.join(user_profile, ".config", "lemonade")
    os.makedirs(config_dir, exist_ok=True)
    config_file = os.path.join(config_dir, "recipe_options.json")

    existing = {}
    if os.path.exists(config_file):
        try:
            with open(config_file, "r", encoding="utf-8") as f:
                existing = json.load(f)
        except Exception as e:
            print(f"Warning: could not read existing {config_file}: {e}")

    existing.update(RECIPE_OPTIONS)
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2)

    print(f"[OK] Wrote per-model context and performance configuration to: {config_file}")

    # Sync embedded recipe_options in user_models.json (which can shadow recipe_options.json)
    user_models_file = os.path.join(config_dir, "user_models.json")
    if os.path.exists(user_models_file):
        try:
            with open(user_models_file, "r", encoding="utf-8") as f:
                user_models = json.load(f)
            updated_models = []
            for model_name, entry in user_models.items():
                if not isinstance(entry, dict):
                    continue
                opts = RECIPE_OPTIONS.get(f"user.{model_name}") or RECIPE_OPTIONS.get(model_name)
                if opts and "recipe_options" in entry:
                    entry["recipe_options"] = dict(opts)
                    updated_models.append(model_name)
            if updated_models:
                with open(user_models_file, "w", encoding="utf-8") as f:
                    json.dump(user_models, f, indent=2)
                print(f"[OK] Synced embedded recipe_options in {user_models_file} for: {', '.join(updated_models)}")
        except Exception as e:
            print(f"Warning: could not sync {user_models_file}: {e}")

def update_live_server(base_url="http://127.0.0.1:13305"):
    print(f"Checking live Lemonade server at {base_url}...")
    try:
        req = urllib.request.Request(f"{base_url}/api/v1/models")
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"[Notice] Lemonade server not currently reachable on {base_url}. File config was saved and will apply upon start.")
        return

    # Push full option dictionary per model
    for key, opts in RECIPE_OPTIONS.items():
        if key.startswith("builtin."):
            model_name = key[len("builtin."):]
        elif key.startswith("user."):
            model_name = key[len("user."):]
        else:
            model_name = key
        url = f"{base_url}/v1/models/{model_name}/options"
        payload = json.dumps(opts).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                result = json.loads(resp.read().decode("utf-8"))
                saved = result.get("saved", {})
                print(f"  [Live Updated] {model_name} -> {saved}")
        except Exception as e:
            print(f"  [Warning] Failed to update options for {model_name} via API: {e}")

    # Only unload active ROCm models if Goose is not actively running
    try:
        import psutil
        goose_running = any("goose" in p.name().lower() for p in psutil.process_iter(['name']))
    except Exception:
        goose_running = False

    if not goose_running:
        for m in ["Qwen3-Coder-30B-A3B-Instruct-GGUF", "Qwen3.6-35B-A3B-GGUF", "Qwen3-8B-GGUF"]:
            try:
                subprocess.run(["lemonade.exe", "unload", m], capture_output=True, text=True, check=False)
                print(f"  [Live Reload] Unloaded {m} to ensure fresh launch with full GPU offload.")
            except Exception as e:
                print(f"  [Notice] Could not run lemonade.exe unload {m}: {e}")
    else:
        print("  [Notice] Goose is actively running. Skipping model unload to avoid interrupting the active session.")

    # Verify
    try:
        with urllib.request.urlopen(f"{base_url}/api/v1/models", timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8")).get("data", [])
            print("\nCurrent active models in Lemonade:")
            for m in data:
                mid = m.get("id")
                if any(k in mid for k in ["Qwen", "GLM", "K2", "DeepSeek", "Gemma"]):
                    print(f"  - {mid}: context_length = {m.get('context_length')}")
    except Exception:
        pass

if __name__ == "__main__":
    update_file_config()
    update_live_server()
