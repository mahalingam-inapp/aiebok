"""Lab 5.3: Context Construction"""

def pack(budget, required, evidence):
    used = sum(size for _, size in required)
    if used > budget:
        return None
    selected = [name for name, _ in required]
    for name, size in evidence:
        if used + size <= budget:
            selected.append(name)
            used += size
    return selected, used

required = [("system", 30), ("authorization", 20), ("user request", 40)]
evidence = [("passage too large", 80), ("short passage", 10)]
assert pack(100, required, evidence) == (["system", "authorization", "user request", "short passage"], 100)
assert pack(80, required, evidence) is None
print(pack(100, required, evidence))
