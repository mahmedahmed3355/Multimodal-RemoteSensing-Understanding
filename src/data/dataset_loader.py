# src/data/dataset_loader.py
import json
from pathlib import Path
from typing import List, Dict, Optional
import random

def load_jsonl(path: str) -> List[Dict]:
    p = Path(path)
    out = []
    if not p.exists():
        return out
    with p.open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            out.append(json.loads(line))
    return out

def save_jsonl(items: List[Dict], path: str):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('w', encoding='utf-8') as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + '\n')

def train_val_split(items: List[Dict], split: float = 0.8, seed: int = 42):
    random.seed(seed)
    data = items.copy()
    random.shuffle(data)
    n = int(len(data) * split)
    return data[:n], data[n:]

