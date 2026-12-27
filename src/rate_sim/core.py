from __future__ import annotations

from collections import deque
from typing import List

def simulate_token_bucket(timestamps: List[float], rate_per_sec: float, capacity: float) -> dict:
    tokens = capacity
    last_t = timestamps[0] if timestamps else 0.0
    allowed = dropped = 0
    for t in sorted(timestamps):
        tokens = min(capacity, tokens + (t - last_t) * rate_per_sec)
        last_t = t
        if tokens >= 1.0:
            tokens -= 1.0
            allowed += 1
        else:
            dropped += 1
    total = allowed + dropped
    return {"algorithm": "token_bucket", "total": total, "allowed": allowed, "dropped": dropped, "drop_rate": round(dropped / max(total, 1), 4)}

def simulate_sliding_window(timestamps: List[float], max_requests: int, window_sec: float) -> dict:
    win: deque[float] = deque()
    allowed = dropped = 0
    for t in sorted(timestamps):
        while win and t - win[0] >= window_sec:
            win.popleft()
        if len(win) < max_requests:
            win.append(t)
            allowed += 1
        else:
            dropped += 1
    total = allowed + dropped
    return {"algorithm": "sliding_window", "total": total, "allowed": allowed, "dropped": dropped, "drop_rate": round(dropped / max(total, 1), 4)}

def simulate_leaky_bucket(timestamps: List[float], leak_rate_per_sec: float, capacity: float) -> dict:
    level = 0.0
    last_t = timestamps[0] if timestamps else 0.0
    allowed = dropped = 0
    for t in sorted(timestamps):
        level = max(0.0, level - (t - last_t) * leak_rate_per_sec)
        last_t = t
        if level + 1.0 <= capacity:
            level += 1.0
            allowed += 1
        else:
            dropped += 1
    total = allowed + dropped
    return {"algorithm": "leaky_bucket", "total": total, "allowed": allowed, "dropped": dropped, "drop_rate": round(dropped / max(total, 1), 4)}

def compare_all(timestamps: List[float], rate: float = 5.0, burst: float = 5.0, window: float = 1.0) -> List[dict]:
    return [
        simulate_token_bucket(timestamps, rate, burst),
        simulate_leaky_bucket(timestamps, rate, burst),
        simulate_sliding_window(timestamps, max(1, int(rate * window)), window),
    ]
