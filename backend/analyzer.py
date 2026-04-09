import re

def analyze_code(code):
    issues = []

    # PYTHON
    if re.search(r'def .*\):return', code):
        issues.append("One-line function (Python)")

    if re.search(r'for\s+\w+\s+in\s+range\(.*len\(.*\)\)', code):
        issues.append("Non-pythonic loop (Python)")

    if "eval(" in code:
        issues.append("Security risk: eval() (Python)")

    if "exec(" in code:
        issues.append("Security risk: exec() (Python)")

    if re.search(r'password\s*=', code, re.IGNORECASE):
        issues.append("Hardcoded credentials")

    if re.search(r'\b[a-zA-Z]\s*=', code):
        issues.append("Poor variable naming")

    # JAVASCRIPT
    if "var " in code:
        issues.append("Use let/const instead of var (JavaScript)")

    if "==" in code:
        issues.append("Use === instead of == (JavaScript)")

    # JAVA
    if "for(int" in code and ".length" in code:
        issues.append("Use enhanced for-loop (Java)")

    # C/C++
    if "for(int" in code and "<" in code:
        issues.append("C-style loop detected (C/C++)")

    # SQL
    if "SELECT *" in code.upper():
        issues.append("Avoid SELECT * (SQL performance issue)")

    # HTML
    if "<br>" in code:
        issues.append("Use <br/> for better HTML compatibility")

    # GENERAL
    lines = code.split("\n")

    for line in lines:
        if len(line) > 100:
            issues.append("Line too long (>100 chars)")
            break

    if "print(" in code:
        issues.append("Debug print found")

    if not issues:
        issues.append("Code looks good")

    return list(set(issues))