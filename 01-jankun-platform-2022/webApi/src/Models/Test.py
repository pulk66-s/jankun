from dataclasses import dataclass, field
from Models.AModel import AModel

@dataclass(kw_only=True)
class Test(AModel):
    database: str = field(init=False, default="Test")
    uuid: str = None
    name: str = None
    str_input: str = None
    str_input_file: str = None
    str_output: str = None
    str_output_file: str = None
    job_uuid: str = None
    archived: bool = False
    valid: bool = False
