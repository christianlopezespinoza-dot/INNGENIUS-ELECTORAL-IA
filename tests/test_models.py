from inngenius_code_checker.models import Issue, CheckResult, Report, Severity
def test_issue(): assert Issue(rule_id="T", message="m", severity=Severity.WARNING).to_dict()["rule_id"]=="T"
def test_result(): assert CheckResult(file_path="a.py", passed=True, score=90).passed
def test_report(): assert Report(total_files=2).total_files==2
