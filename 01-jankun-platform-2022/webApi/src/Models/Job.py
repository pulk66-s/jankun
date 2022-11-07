from dataclasses import dataclass, field
from Models.AModel import AModel
from typing import List

@dataclass(kw_only=True)
class Job(AModel):

    database: str = field(init=False, default="Job")
    uuid: str = ""
    name: str = None
    template: str = None
    archived: bool = False
    binary_name: str = None
    binary_link: str = None
