import ast
from inngenius_code_checker.rules import *
from inngenius_code_checker.models import Severity, Issue
def ctx(s): return RuleContext(s, "t.py", ast.parse(s))
def test_path(): assert len(check_absolute_paths(ctx('x="/home/u/a"')))==1
def test_no_path(): assert len(check_absolute_paths(ctx('x="./a"')))==0
def test_eval(): assert any(i.severity==Severity.CRITICAL for i in check_forbidden_calls(ctx('eval("1")')))
def test_random(): assert len(check_random_without_seed(ctx('import random\nrandom.randint(1,2)')))==1
def test_seed(): assert len(check_random_without_seed(ctx('import random\nrandom.seed(1)\nrandom.randint(1,2)')))==0
def test_doc(): assert len(check_missing_docstrings(ctx('def f():\n return 1')))==1
def test_score(): assert calculate_score([Issue(rule_id="A", message="x", severity=Severity.INFO)])==98
def test_floor(): assert calculate_score([Issue(rule_id="X", message="x", severity=Severity.CRITICAL) for _ in range(10)])==0.0
