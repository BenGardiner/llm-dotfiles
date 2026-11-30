# Archived GGUF Chat Templates & Override Catalog

This directory contains the exact, pristine Jinja2 chat templates extracted directly from local GGUF models. They are preserved with cryptographic checksums, formatting specifications, and override guidelines so they can be loaded as drop-in replacement templates for `llama.cpp`, `llama-server.exe`, Lemonade, vLLM, and autonomous agent frameworks.

## 1. Chat Template Inventory

| Template File | Source Model & Hugging Face Repo | Pinned Commit | Style | Tools | Reasoning / `<think>` | Vision | System | SHA-256 (First 12) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| [`gemma-3-270m-it.jinja`](gemma-3-270m-it.jinja) | [unsloth/gemma-3-270m-it-GGUF](https://huggingface.co/unsloth/gemma-3-270m-it-GGUF) | [`c90975db`](https://huggingface.co/unsloth/gemma-3-270m-it-GGUF/commit/c90975dbd40c0c7b275fefaae758c3415c906238) | Gemma | No | No | Yes | Yes | `af95fbef33b7` |
| [`gemma-4-12b-it.jinja`](gemma-4-12b-it.jinja) | [google/gemma-4-12B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf) | [`29d09777`](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/commit/29d097773436b69ff9feafd636ab4cf873786537) | Generic | Yes | Yes | Yes | Yes | `ae53464bf3be` |
| [`glm-4.7-flash.jinja`](glm-4.7-flash.jinja) | [bartowski/zai-org_GLM-4.7-Flash-GGUF](https://huggingface.co/bartowski/zai-org_GLM-4.7-Flash-GGUF) | [`464d0750`](https://huggingface.co/bartowski/zai-org_GLM-4.7-Flash-GGUF/commit/464d07505b441959737cd04d900f047469614c8d) | GLM | Yes | Yes | No | Yes | `d63ad536c3c8` |
| [`k2-horizon-7b-candor.jinja`](k2-horizon-7b-candor.jinja) | [candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF](https://huggingface.co/candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF) | [`d1ee4ed2`](https://huggingface.co/candor-lab/K2-Horizon-7B-Candor-Uncensored-GGUF/commit/d1ee4ed2e5a945711f7fef9cf0cd2f420f6eb3f6) | Generic | Yes | Yes | No | Yes | `5008a8535f85` |
| [`k2-horizon-mova-36b-bartowski.jinja`](k2-horizon-mova-36b-bartowski.jinja) | [bartowski/K2-Horizon-MoVA-36B-A4B-GGUF](https://huggingface.co/bartowski/K2-Horizon-MoVA-36B-A4B-GGUF) | [`67c2e8af`](https://huggingface.co/bartowski/K2-Horizon-MoVA-36B-A4B-GGUF/commit/67c2e8af33a85a9cb168bbb10df0da5020b5c863) | Generic | Yes | Yes | No | Yes | `a892cd0b0195` |
| [`k2-horizon-mova-36b-ifm.jinja`](k2-horizon-mova-36b-ifm.jinja) | [IFM/K2-Horizon-MoVA-36B-A4B-GGUF](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF) | [`00cce315`](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF/commit/00cce3151bdce384661cb33603853ccfe6209de9) | Generic | Yes | Yes | No | Yes | `f6e3cd6dbf0f` |
| [`ministral-3-3b-instruct.jinja`](ministral-3-3b-instruct.jinja) | [mistralai/Ministral-3-3B-Instruct-2512-GGUF](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF) | [`eb599d40`](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF/commit/eb599d408350ea2bb60452cb86be7c7b2fc28227) | Mistral / Llama | Yes | No | Yes | Yes | `d28d7df94f0f` |
| [`moonlight-16b-instruct.jinja`](moonlight-16b-instruct.jinja) | [gabriellarson/Moonlight-16B-A3B-Instruct-GGUF](https://huggingface.co/gabriellarson/Moonlight-16B-A3B-Instruct-GGUF) | [`6e9f9f42`](https://huggingface.co/gabriellarson/Moonlight-16B-A3B-Instruct-GGUF/commit/6e9f9f427482f8231466c200351d0f4d28e9f6de) | Generic | No | No | No | Yes | `0af7f5845651` |
| [`qwen3-8b.jinja`](qwen3-8b.jinja) | [unsloth/Qwen3-8B-GGUF](https://huggingface.co/unsloth/Qwen3-8B-GGUF) | [`a6adef13`](https://huggingface.co/unsloth/Qwen3-8B-GGUF/commit/a6adef130ffb23ddaf1a62fec9dced968c9bc482) | ChatML / Qwen | Yes | Yes | No | Yes | `5da44855ab7e` |
| [`qwen3-coder-30b.jinja`](qwen3-coder-30b.jinja) | [unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF) | [`7ce945e5`](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/commit/7ce945e58ed3f09f9cf9c33a2122d86ac979b457) | ChatML / Qwen | Yes | No | No | Yes | `87710339d25b` |
| [`qwen3-coder-next.jinja`](qwen3-coder-next.jinja) | [unsloth/Qwen3-Coder-Next-GGUF](https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF) | [`ce09c67b`](https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF/commit/ce09c67b53bc8739eef83fe67b2f5d293c270632) | ChatML / Qwen | Yes | No | No | Yes | `7fe136834ecf` |
| [`qwen3.6-35b.jinja`](qwen3.6-35b.jinja) | [unsloth/Qwen3.6-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF) | [`a483e9e6`](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/commit/a483e9e6cbd595906af30beda3187c2663a1118c) | ChatML / Qwen | Yes | Yes | Yes | Yes | `55d4931433fe` |
| [`qwen3.8-27b-candor.jinja`](qwen3.8-27b-candor.jinja) | [candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF](https://huggingface.co/candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF) | [`3f226505`](https://huggingface.co/candor-lab/Qwen3.8-27B-Candor-Uncensored-GGUF/commit/3f2265053c7b387e89a15e8270c0688b5b1b656a) | ChatML / Qwen | Yes | Yes | Yes | Yes | `c3cf9e34abf4` |
| [`qwen3.8-35b-distill.jinja`](qwen3.8-35b-distill.jinja) | [empero-ai/Qwen3.8-35B-A3B-Distill-GGUF](https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF) | [`b1f9d1dc`](https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF/commit/b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5) | ChatML / Qwen | Yes | Yes | Yes | Yes | `e84f32a23fdd` |
| [`surya-ocr-2.5.jinja`](surya-ocr-2.5.jinja) | [datalab-to/surya-ocr-2.5-gguf](https://huggingface.co/datalab-to/surya-ocr-2.5-gguf) | [`eb78671a`](https://huggingface.co/datalab-to/surya-ocr-2.5-gguf/commit/eb78671ae9af9bdddfac2e25507c55337b6098e2) | ChatML / Qwen | No | No | Yes | Yes | `86f17a85672e` |

---

## 2. Using Templates as Overrides

In many runtime scenarios, overriding the default chat template is necessary:
1. **Suppressing `<think>` tokens** on reasoning models during compaction turns or benchmark sweeps.
2. **Aligning tool call schemas** so agent harnesses (e.g. Goose, Aider, OpenHands) receive pristine JSON instead of unstructured Markdown text.
3. **Preserving Token-0 System Prompts** to guarantee exact KV cache prefix hits across conversational turns.
4. **Fixing buggy upstream templates** without re-quantizing or re-downloading multi-gigabyte GGUF weight files.

### A. Llama.cpp / Llama-Server Override
`llama-server.exe` supports overriding the template via the `--chat-template-file` flag:

```powershell
llama-server.exe `
  -m "$HOME\.cache\huggingface\hub\models--empero-ai--Qwen3.8-35B-A3B-Distill-GGUF\snapshots\b1f9d1dcc3de8aa867669b0ab919384aeeb9b8d5\Qwen3.8-35B-A3B-Q5_K_M.gguf" `
  --chat-template-file "$HOME\.config\llm\templates\qwen3.8-35b-distill.jinja" `
  --port 8080
```

### B. Lemonade Integration via `recipe_options.json`
To inject a custom override template in Lemonade, pass `--chat-template-file` inside `llamacpp_args` in `~/.config/lemonade/recipe_options.json`:

```json
{
  "user.Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M": {
    "ctx_size": 262144,
    "llamacpp_backend": "rocm",
    "llamacpp_args": "--n-gpu-layers 99 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --parallel 2 --chat-template-file C:/Users/Ben Gardiner/.config/llm/templates/qwen3.8-35b-distill.jinja",
    "merge_args": true
  }
}
```

### C. Direct Jinja2 Rendering in Python / Agent Harnesses
To render conversations client-side using Jinja2:

```python
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

env = Environment(loader=FileSystemLoader(Path.home() / ".config/llm/templates"))
template = env.get_template("qwen3-coder-30b.jinja")

messages = [
    {"role": "system", "content": "You are an autonomous engineering assistant."},
    {"role": "user", "content": "Refactor the network parsing module."}
]

prompt = template.render(
    messages=messages,
    tools=[],
    add_generation_prompt=True
)
print(prompt)
```

---

## 3. Customization & Modification Recipes

### Suppressing Thinking Tokens in Qwen3 / Gemma4
In `qwen3.8-35b-distill.jinja` or `gemma-4-12b-it.jinja`, models output chain-of-thought enclosed in `<think>...</think>`. To disable thinking output during compaction:

1. Locate the block:
   ```jinja
   {% if enable_thinking is defined and not enable_thinking %}
   ```
2. Set the default variable at the top of your custom `.jinja` file:
   ```jinja
   {% set enable_thinking = false %}
   ```
3. Save as `qwen3.8-35b-distill-no-think.jinja` and point `llama-server` to the modified template.

### Tool Call JSON Schema Optimization
Many coding models format tool calls using custom markers. By adjusting the macro:
```jinja
{%- for tool in tools %}
...
{%- endfor %}
```
you can adapt tool definitions between Anthropic format, OpenAI JSON format, or plain text signatures.
