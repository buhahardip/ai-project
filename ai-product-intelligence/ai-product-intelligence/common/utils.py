import hashlib, json, random, time
from typing import Dict, Any

def jitter_delay(base: float = 0.5, max_extra: float = 1.5) -> float:
    import random
    return base + random.random() * max_extra

def stable_id(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]

def redact(s: str) -> str:
    # simplistic redaction for logs
    return s.replace("\n", " ").replace("\r", " ")[:512]

def feature_flags() -> Dict[str, Any]:
    return {
        "use_embeddings": False,
        "use_gpu": False,
    }
