import re

def refactor_code(code):

    # PYTHON FIX
    code = re.sub(
        r'def (\w+)\((.*?)\):return (.*)',
        r'def \1(\2) -> int:\n    """Refactored function"""\n    return \3',
        code
    )

    code = re.sub(
        r'for\s+(\w+)\s+in\s+range\(.*len\((\w+)\)\):',
        r'for item in \2:',
        code
    )

    code = re.sub(r'print\(\w+\[\w+\]\)', r'print(item)', code)

    code = re.sub(r'eval\((.*?)\)', r'"Avoid using eval()"', code)
    code = re.sub(r'exec\((.*?)\)', r'"Avoid using exec()"', code)

    # JAVASCRIPT FIX
    code = code.replace("var ", "let ")
    code = code.replace("==", "===")

    # JAVA FIX
    code = re.sub(
        r'for\s*\(int\s+\w+=0;\s*\w+<(\w+)\.length;\s*\w+\+\+\)',
        r'for (int item : \1)',
        code
    )

    # SQL FIX
    code = code.replace("SELECT *", "SELECT column_name")

    # HTML FIX
    code = code.replace("<br>", "<br/>")

    # GENERAL
    code = re.sub(r',', ', ', code)
    code = re.sub(r'\+', ' + ', code)

    return "# Refactored Code\n" + code