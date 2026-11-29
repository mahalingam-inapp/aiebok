"""Lab 3.2: Corpora and Text Pipelines"""

import unicodedata

samples = ("caf\u00e9", "cafe\u0301", "PT\u200bO policy")
normalized = [unicodedata.normalize("NFC", text) for text in samples]
assert samples[0] != samples[1] and normalized[0] == normalized[1]
assert "\u200b" in normalized[2]
for raw, nfc in zip(samples, normalized):
    print(ascii(raw), "->", ascii(nfc), len(raw), len(nfc))
