from dataclasses import dataclass, field
from Models.AModel import AModel

@dataclass(kw_only=True)
class User(AModel):
    uuid: str = None
    name: str = ""
    email: str = ""
    database: str = field(init=False, default="User")
