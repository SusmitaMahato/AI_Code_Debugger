def format_issues(issues):
    if not issues:
        return "No issues found 🎉"

    output = ""
    for i, issue in enumerate(issues, 1):
        output += f"{i}. {issue}\n"

    return output