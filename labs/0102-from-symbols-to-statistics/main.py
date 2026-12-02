"""Lab 1.2: From Symbols to Statistics"""

def keyword_route(text):
    return "priority" if "urgent" in text.lower() else "routine"

def verified_route(passenger_trapped):
    if passenger_trapped is None:
        return "review"
    return "priority" if passenger_trapped else "routine"

cases = [("Urgent schedule question", False),
         ("Passenger trapped in lift", True),
         ("Lift stopped; status unknown", None)]
for text, passenger_trapped in cases:
    print(text, keyword_route(text), verified_route(passenger_trapped))
assert verified_route(None) == "review"
