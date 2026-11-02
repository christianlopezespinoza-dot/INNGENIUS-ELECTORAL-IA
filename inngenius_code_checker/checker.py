from pathlib import Path
import ast
from .models import CheckResult, Report, Issue, Severity
from .rules import RuleContext, check_syntax, calculate_score, ALL_RULES
class CodeChecker:
    def __init__(self, max_score_threshold=70.0): self.max_score_threshold=max_score_threshold
    def check_file(self, fp):
        fp=Path(fp)
        if not fp.exists(): return CheckResult(file_path=str(fp), passed=False, issues=[Issue(rule_id="IO_001", message="no", severity=Severity.ERROR, file=str(fp))], score=0.0)
        src=fp.read_text(encoding="utf-8")
        syn=check_syntax(src, str(fp))
        if syn: return CheckResult(file_path=str(fp), passed=False, issues=syn, score=0.0, lines_of_code=0)
        tree=ast.parse(src); ctx=RuleContext(src, str(fp), tree); issues=[]
        for fn in ALL_RULES: issues.extend(fn(ctx))
        score=calculate_score(issues); block=any(i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues)
        return CheckResult(file_path=str(fp), passed=not block and score>=self.max_score_threshold, issues=issues, score=score, lines_of_code=0)
    def check_directory(self, d, pattern="*.py", recursive=True):
        d=Path(d); files=list(d.rglob(pattern)) if recursive else list(d.glob(pattern)); files=[f for f in files if f.is_file()]
        results=[self.check_file(f) for f in files]; total=len(results); passed=sum(1 for r in results if r.passed)
        return Report(total_files=total, passed_files=passed, failed_files=total-passed, average_score=sum(r.score for r in results)/total if total else 0.0, results=results)
    def check_source_string(self, src, filename="<string>"):
        syn=check_syntax(src, filename)
        if syn: return CheckResult(file_path=filename, passed=False, issues=syn, score=0.0, lines_of_code=0)
        tree=ast.parse(src); ctx=RuleContext(src, filename, tree); issues=[]
        for fn in ALL_RULES: issues.extend(fn(ctx))
        score=calculate_score(issues); block=any(i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues)
        return CheckResult(file_path=filename, passed=not block and score>=self.max_score_threshold, issues=issues, score=score, lines_of_code=0)
