#!/usr/bin/env python3
"""Process inspector and mutual exclusion safety guardrail for AMD Strix Halo.

Enforces that llama-server.exe (ROCm GPU inference) and flm.exe (Ryzen AI NPU inference)
never run concurrently, preventing memory bus contention and driver lockups.
Also reports top memory consuming processes.
"""

import sys
import psutil

def check_mutual_exclusion():
    gpu_procs = []
    npu_procs = []
    
    for p in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            name = (p.info['name'] or '').lower()
            if 'llama-server' in name or 'lemonade' in name:
                gpu_procs.append((p.info['pid'], p.info['name']))
            elif 'flm' in name:
                npu_procs.append((p.info['pid'], p.info['name']))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    print("=== Inference Process Co-Residency Check ===")
    if gpu_procs:
        print(f"[GPU Inference Active] {len(gpu_procs)} process(es):")
        for pid, name in gpu_procs:
            print(f"  - PID {pid}: {name}")
    else:
        print("[GPU Inference Idle] No llama-server / lemonade active.")

    if npu_procs:
        print(f"[NPU Inference Active] {len(npu_procs)} process(es):")
        for pid, name in npu_procs:
            print(f"  - PID {pid}: {name}")
    else:
        print("[NPU Inference Idle] No flm.exe active.")

    if gpu_procs and npu_procs:
        print("\n[ALERT / CAUTION] Mutual exclusion violation detected!")
        print("Both GPU and NPU inference engines are active simultaneously.")
        print("Terminate one engine before starting heavy inference to prevent memory bus lockup.")
        return False
    
    print("\n[OK] Mutual exclusion verified: No GPU/NPU co-residency conflict.")
    return True

def show_top_memory():
    print("\n--- Top 15 Memory Consuming Processes ---")
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            info = p.info
            if info['memory_info']:
                procs.append((info['memory_info'].rss, info['pid'], info['name']))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    procs.sort(reverse=True)
    for rss, pid, name in procs[:15]:
        print(f"{name:30} (PID {pid:6}): {rss / (1024**3):6.2f} GB RAM")

    mem = psutil.virtual_memory()
    print(f"\nTotal RAM: {mem.total / (1024**3):.2f} GB | Used: {mem.used / (1024**3):.2f} GB ({mem.percent}%) | Available: {mem.available / (1024**3):.2f} GB")

if __name__ == "__main__":
    ok = check_mutual_exclusion()
    show_top_memory()
    sys.exit(0 if ok else 1)
