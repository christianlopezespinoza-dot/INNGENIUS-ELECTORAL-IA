import ast, re
from .models import Issue, Severity
ABSOLUTE_PATH_PATTERNS=[r"/home/"]
FORBIDDEN={"os.system":"bad","eval":"bad"}
SEED_FUNCS={"seed"}
class RuleContext:
    def __init__(self,s,f,t): self.source=s; self.file_path=f; self.tree=t; self.lines=s.splitlines()
def check_syntax(s,f):
    try: ast.parse(s); return []
    except SyntaxError as e: return [Issue(rule_id="SYNTAX_001", message=str(e), severity=Severity.ERROR, line=e.lineno, file=f)]
def check_absolute_paths(ctx):
    issues=[]
    for idx,line in enumerate(ctx.lines, start=1):
        for pat in ABSOLUTE_PATH_PATTERNS:
            if re.search(pat, line):
                issues.append(Issue(rule_id="PATH_001", message="ruta", severity=Severity.WARNING, line=idx, file=ctx.file_path)); break
    return issues
def check_forbidden_calls(ctx):
    issues=[]
    class V(ast.NodeVisitor):
        def visit_Call(self,node):
            name=""
            if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                name=f"{node.func.value.id}.{node.func.attr}"
            elif isinstance(node.func, ast.Name):
                name=node.func.id
            if name in FORBIDDEN:
                sev=Severity.CRITICAL if name in ("eval",) else Severity.ERROR
                issues.append(Issue(rule_id="SECURITY_001", message=FORBIDDEN[name], severity=sev, line=getattr(node,"lineno",None), file=ctx.file_path))
            self.generic_visit(node)
    V().visit(ctx.tree); return issues
def check_random_without_seed(ctx):
    has=False; uses=False
    class V(ast.NodeVisitor):
        def visit_Call(self,node):
            nonlocal has, uses
            if isinstance(node.func, ast.Attribute):
                if node.func.attr in SEED_FUNCS: has=True
                if isinstance(node.func.value, ast.Name) and node.func.value.id=="random" and node.func.attr in ("random","randint"): uses=True
            if isinstance(node.func, ast.Name) and node.func.id=="seed": has=True
            self.generic_visit(node)
    V().visit(ctx.tree)
    return [Issue(rule_id="REPRO_001", message="random", severity=Severity.ERROR, file=ctx.file_path)] if uses and not has else []
def check_missing_docstrings(ctx):
    issues=[]
    class V(ast.NodeVisitor):
        def visit_FunctionDef(self,node):
            if ast.get_docstring(node) is None and not node.name.startswith("_"):
                issues.append(Issue(rule_id="STYLE_001", message="nodoc", severity=Severity.INFO, line=node.lineno, file=ctx.file_path))
            self.generic_visit(node)
    V().visit(ctx.tree); return issues
def calculate_score(issues):
    pen={Severity.INFO:2, Severity.WARNING:5, Severity.ERROR:15, Severity.CRITICAL:30}
    s=100.0
    for i in issues: s-=pen.get(i.severity,5)
    return max(0.0, min(100.0, s))
ALL_RULES=[check_absolute_paths, check_forbidden_calls, check_random_without_seed, check_missing_docstrings]
