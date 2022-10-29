from abc import ABC
from dataclasses import dataclass

# create abstract dataclass
@dataclass(kw_only=True)
class AModel(ABC):
    
    database: str = ""

    def get_infos(self):
        obj = self.__dict__
        keys = [i for i in obj.keys() if obj[i] is not None and obj[i] is not ""]
        values = [i for i in obj.values() if i is not None and i is not ""]
        for i in range(len(values)):
            if isinstance(values[i], str):
                values[i] = f"'{values[i]}'"
            else:
                values[i] = str(values[i])
        return keys, values

    def create_request(self) -> str:
        req = f"INSERT INTO {self.database} "
        keys, values = self.get_infos()
        req += "(" + ", ".join(keys) + ") VALUES (" + ", ".join(values) + ")"
        return req

    def get_request(self, without_filter=False) -> str:
        req = f"SELECT * FROM {self.database}"
        if without_filter:
            return req
        req += " WHERE "
        keys, values = self.get_infos()
        req += " AND ".join([f"{keys[i]} = {values[i]}" for i in range(len(keys))])
        return req

    def delete_request(self, force=False) -> str:
        keys, values = self.get_infos()
        req = None
        if force:
            req = f"DELETE FROM {self.database} WHERE "
        else:
            req = f"UPDATE {self.database} SET archived = 1 WHERE "
        req += " AND ".join([f"{keys[i]} = {values[i]}" for i in range(len(keys))])
        return req

    def update_request(self, newData) -> str:
        req = f"UPDATE {self.database} SET "
        keys, values = self.get_infos()
        newDataKeys, newDataValues = newData.get_infos()
        req += ", ".join([f"{newDataKeys[i]} = {newDataValues[i]}" for i in range(len(newDataKeys))])
        req += " WHERE " + " AND ".join([f"{keys[i]} = {values[i]}" for i in range(len(keys))])
        return req

    def is_completed(self) -> bool:
        obj = self.__dict__
        for i in self.mandatory_params:
            if obj[i] is None or obj[i] == "":
                return False
        return True