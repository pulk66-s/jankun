from Models.AModel import AModel
from dataclasses import dataclass

@dataclass(kw_only=True)
class Build(AModel):
    job_uuid: str
    projectFolderLink: str
    discord_id: str = None
