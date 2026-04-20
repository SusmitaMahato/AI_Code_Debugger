def format_issues(issues):
    if not issues:
        return "No issues found"
    return "\n".join([f"- {issue}" for issue in issues])