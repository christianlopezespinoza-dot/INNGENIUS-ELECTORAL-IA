from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional
class Severity(str, Enum):
    INFO="INFO"; WARNING="WARNING"; ERROR="ERROR"; CRITICAL="CRITICAL"
@dataclass
class Issue:
    rule_id:str; message:str; severity:Severity; line:Optional[int]=None; file:Optional[str]=None
    def to_dict(self): return {"rule_id": self.rule_id}
@dataclass
class CheckResult:
    file_path:str; passed:bool; issues:List[Issue]=field(default_factory=list); score:float=0.0; lines_of_code:int=0
@dataclass
class Report:
    total_files:int=0; passed_files:int=0; failed_files:int=0; average_score:float=0.0; results:List[CheckResult]=field(default_factory=list)
