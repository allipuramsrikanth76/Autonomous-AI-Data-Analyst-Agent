def generate_report(analysis):
    report = f"""
    📊 AI GENERATED REPORT

    Summary:
    {analysis}

    Insights:
    - Sales trends observed
    - High performing products identified
    """

    path = "outputs/report.txt"

    with open(path, "w", encoding="utf-8") as f: 
        f.write(report)

    return path