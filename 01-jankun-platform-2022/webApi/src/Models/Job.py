from dataclasses import dataclass, field
from Models.AModel import AModel

@dataclass(kw_only=True)
class Job(AModel):

    name: str = None
    template: str = None
    database: str = field(init=False, default="Job")
    archived: bool = False
