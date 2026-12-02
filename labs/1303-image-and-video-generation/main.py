"""Lab 13.3: Image and Video Generation"""

rubric = {"brand_match": 0.9, "safety": 1.0, "provenance": 1.0, "aesthetic": 0.85}
gates = {"safety": 1.0, "provenance": 1.0}
release = all(rubric[k] >= gates[k] for k in gates)
print({"release": release, "scores": rubric})
