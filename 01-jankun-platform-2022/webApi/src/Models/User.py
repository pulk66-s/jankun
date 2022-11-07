from dataclasses import dataclass, field
from Models.AModel import AModel

@dataclass(kw_only=True)
class User(AModel):
    uuid: str = None
    name: str = ""
    email: str = ""
    archived: bool = False
    database: str = field(init=False, default="User")
    discord_id: str = None
