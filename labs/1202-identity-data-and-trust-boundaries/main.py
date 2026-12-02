"""Lab 12.2: Identity, Data, and Trust Boundaries"""

boundaries = ["user->gateway", "gateway->retrieval", "tool->HR API"]
for b in boundaries:
    print(b, "requires authZ check")
