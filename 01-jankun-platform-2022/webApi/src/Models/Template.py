from dataclasses import dataclass
from Models.AModel import AModel

@dataclass(kw_only=True)
class Template(AModel):
    
    name: str
    templateFolderLink: str
    job_uuid: str
