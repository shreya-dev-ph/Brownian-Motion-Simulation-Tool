'''in progress'''

import json
from pathlib import Path

current_file = __file__
file_path = Path(current_file)
absolute_path = file_path.resolve()
base_dir = absolute_path.parent

with open(base_dir / "dependency_tree.json", encoding="utf-8-sig") as file:
    dependencies = json.load(file)

with open(base_dir / "vulnerability_report.json", encoding="utf-8-sig") as file:
    vulnerabilities = json.load(file)

with open(base_dir / "sbom.json", encoding="utf-8-sig") as file:
    sbom = json.load(file)

print(type(dependencies))
print(type(vulnerabilities))
print(type(sbom))
