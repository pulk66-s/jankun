from dataclasses import dataclass
from Models.AModel import AModel

@dataclass(kw_only=True)
class Job(AModel):
    
    name: str = None
    template: str = None
