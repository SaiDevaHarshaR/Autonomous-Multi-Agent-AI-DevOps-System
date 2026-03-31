import re

def parse_logs(logs: str):
    errors = re.findall(r"ERROR: (.*)", logs)
    warnings = re.findall(r"WARNING: (.*)", logs)

    return {
        "errors": errors,
        "warnings": warnings,
        "summary": f"{len(errors)} errors, {len(warnings)} warnings"
    }