#!/usr/bin/env python3
"""Throughput Benchmark Script for Lemonade Server on AMD Strix Halo.

Measures prompt prefill throughput (prompt tok/s), decode throughput (generation tok/s),
and Time-To-First-Token (TTFT) across varying context lengths.
"""

import time
import json
import argparse
import urllib.request
import urllib.error

def send_chat_completion(base_url, model, prompt, max_tokens=64):
    url = f"{base_url}/api/v1/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.0,
        "stream": True,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    
    t0 = time.perf_counter()
    first_token_time = None
    token_count = 0
    full_text = []

    with urllib.request.urlopen(req, timeout=300) as resp:
        for line in resp:
            line_str = line.decode("utf-8").strip()
            if not line_str.startswith("data: ") or line_str == "data: [DONE]":
                continue
            chunk = json.loads(line_str[6:])
            choices = chunk.get("choices", [])
            if not choices:
                continue
            delta = choices[0].get("delta", {}).get("content", "")
            if delta:
                if first_token_time is None:
                    first_token_time = time.perf_counter()
                token_count += 1
                full_text.append(delta)

    t_end = time.perf_counter()
    ttft_ms = (first_token_time - t0) * 1000 if first_token_time else 0.0
    total_time = t_end - t0
    decode_time = (t_end - first_token_time) if first_token_time else 0.0
    decode_tok_s = (token_count / decode_time) if decode_time > 0 else 0.0

    return {
        "ttft_ms": ttft_ms,
        "total_time_s": total_time,
        "decode_time_s": decode_time,
        "tokens_generated": token_count,
        "decode_tok_s": decode_tok_s,
    }

def main():
    parser = argparse.ArgumentParser(description="Benchmark throughput on Lemonade")
    parser.add_argument("--base-url", default="http://127.0.0.1:13305", help="Lemonade API base URL")
    parser.add_argument("--model", default="Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M", help="Model ID")
    parser.add_argument("--lengths", type=int, nargs="+", default=[256, 1024, 4096, 16384], help="Prompt token lengths to evaluate")
    parser.add_argument("--gen-tokens", type=int, default=64, help="Tokens to generate")
    args = parser.parse_args()

    print(f"=== Lemonade Throughput Benchmark: {args.model} ===")
    print(f"Endpoint: {args.base_url}")
    print(f"Eval lengths: {args.lengths} | Generation target: {args.gen_tokens} tokens\n")
    print(f"{'Target Tokens':<15} | {'TTFT (ms)':<12} | {'Decode (tok/s)':<15} | {'Total Time (s)':<14}")
    print("-" * 62)

    sample_sentence = "The quick brown fox jumps over the lazy dog and traverses the system memory bus. "
    for length in args.lengths:
        # Approximate ~4 chars per token
        approx_repeats = max(1, (length * 4) // len(sample_sentence))
        prompt = (sample_sentence * approx_repeats) + f"\n\nSummarize the above in {args.gen_tokens} tokens:"
        
        try:
            res = send_chat_completion(args.base_url, args.model, prompt, max_tokens=args.gen_tokens)
            print(f"{length:<15} | {res['ttft_ms']:<12.1f} | {res['decode_tok_s']:<15.2f} | {res['total_time_s']:<14.2f}")
        except Exception as e:
            print(f"{length:<15} | ERROR: {e}")

if __name__ == "__main__":
    main()
