import ast

def analyze_code(code):
    try:
        tree = ast.parse(code)
        return {
            "status": "ok",
            "tree": tree,
            "error": None
        }
    except SyntaxError as e:
        return {
            "status": "error",
            "tree": None,
            "error": {
                "message": str(e),
                "line": e.lineno
            }
        }