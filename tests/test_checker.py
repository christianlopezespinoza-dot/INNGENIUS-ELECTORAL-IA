import pytest
from inngenius_code_checker.checker import CodeChecker
@pytest.fixture
def checker(): return CodeChecker()
def test_valid(checker):
    r=checker.check_source_string("import random\nrandom.seed(1)\ndef f():\n    \"\"\"d\"\"\"\n    return 1", "v.py")
    assert r.passed
def test_syntax(checker):
    r=checker.check_source_string("def foo(:", "b.py")
    assert not r.passed
def test_path(checker):
    r=checker.check_source_string('x="/home/user/a.csv"', "p.py")
    assert any(i.rule_id=="PATH_001" for i in r.issues)
def test_forbidden(checker):
    r=checker.check_source_string('import os\nos.system("ls")', "d.py")
    assert any(i.rule_id=="SECURITY_001" for i in r.issues)
def test_random(checker):
    r=checker.check_source_string('import random\nrandom.random()', "r.py")
    assert any(i.rule_id=="REPRO_001" for i in r.issues)
def test_seed(checker):
    r=checker.check_source_string('import random\nrandom.seed(1)\nrandom.random()\ndef f():\n """d"""\n pass', "s.py")
    assert not any(i.rule_id=="REPRO_001" for i in r.issues)
def test_doc(checker):
    r=checker.check_source_string('def f():\n return 1', "doc.py")
    assert any(i.rule_id=="STYLE_001" for i in r.issues)
def test_not_exists(checker):
    assert not checker.check_file("/no.py").passed
def test_dir(tmp_path, checker):
    (tmp_path/"a.py").write_text('import random\nrandom.seed(1)\ndef f():\n """d"""\n return 1')
    (tmp_path/"b.py").write_text('import os\nos.system("ls")')
    assert checker.check_directory(tmp_path).total_files==2
def test_score(checker):
    r=checker.check_source_string('import os\nos.system("ls")\neval("2")', "w.py")
    assert r.score<=60
