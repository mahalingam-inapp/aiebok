"""Lab 12.1: Enterprise AI Building Blocks"""

capabilities = ["gateway", "retrieval", "tool registry", "identity", "observability"]
products = {"aws": "bedrock", "azure": "foundry", "gcp": "vertex"}
for cap in capabilities:
    print(cap, "maps to provider-specific service behind interface")
