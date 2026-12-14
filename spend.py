cap =12000.0
items = [("cloud-infra", 4200.0), ("ci-runners", 1350.0)]
spent = sum(v for _, v in items)
print("Spent:", spent, "Remaining:", round(cap - spent, 2))
import json
print(json.dumps({"team_cap": cap, "spent": spent}))
