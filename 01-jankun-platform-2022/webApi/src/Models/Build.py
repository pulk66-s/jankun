from Models.AModel import AModel
from dataclasses import dataclass

@dataclass(kw_only=True)
class Build(AModel):
    projectName: str
    projectFolderLink: str
    discord_id: str = None
