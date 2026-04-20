import ast

class BugDetector(ast.NodeVisitor):
    def __init__(self):
        self.issues = []

    def visit_FunctionDef(self, node):
        if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
            self.issues.append(f"Function '{node.name}' is empty")
        self.generic_visit(node)

    def visit_Compare(self, node):
        # Detect == None
        if isinstance(node.ops[0], ast.Eq):
            if isinstance(node.comparators[0], ast.Constant) and node.comparators[0].value is None:
                self.issues.append("Use 'is None' instead of '== None'")
        self.generic_visit(node)

    def visit_While(self, node):
        # Detect while True
        if isinstance(node.test, ast.Constant) and node.test.value is True:
            self.issues.append("Potential infinite loop: 'while True'")
        self.generic_visit(node)


def run_rules(tree):
    detector = BugDetector()
    detector.visit(tree)
    return detector.issues