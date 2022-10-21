from abc import ABC
from dataclasses import dataclass

# create abstract dataclass
@dataclass(kw_only=True)
class AModel(ABC):
    
    database: str = ""

    def create_request(self) -> str:
        obj = self.__dict__
        req = f"INSERT INTO {self.database} "
        keys = [i for i in obj.keys() if obj[i] is not None]
        values = [i for i in obj.values() if i is not None]
        for i in range(len(values)):
            if isinstance(values[i], str):
                values[i] = f"'{values[i]}'"
        req += "(" + ", ".join(keys) + ") VALUES (" + ", ".join(values) + ")"
        return req