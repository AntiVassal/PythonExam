import json
from abc import ABC, abstractmethod
from dataclasses import asdict
from pathlib import Path
from typing import List, Dict

import employee
from employee import Employee


class StaffRepository(ABC):
    @abstractmethod
    def add(self, employee: employee.Employee) -> None:
        pass

    @abstractmethod
    def get(self, employee_id: int) -> employee.Employee | None:
        pass

    @abstractmethod
    def list(self) -> List[employee.Employee]:
        pass

    @abstractmethod
    def delete(self, employee_id: int) -> None:
        pass

class InMemoryStaffRepository(StaffRepository):
    def __init__(self):
        self._data: Dict[int, employee.Employee] = {}

    def add(self, employee: employee.Employee) -> None:
        self._data[employee.id] = employee

    def get(self, employee_id: int) -> employee.Employee:
        return self._data.get(employee_id)

    def list(self) -> List[employee.Employee]:
        return list(self._data.values())

    def delete(self, employee_id: int) -> None:
        del self._data[employee_id]

class FileStaffRepository(StaffRepository):
    def __init__(self, path: str):
        self._path = Path(path)
        if not self._path.exists():
            self._save({})

    def _load(self) -> dict[int, employee.Employee]:
        raw = json.loads(self._path.read_text(encoding="utf-8"))
        return {int(k): employee.Employee(**v) for k, v in raw.items()}

    def _save(self, data: Dict[int, employee.Employee]) -> None:
        raw = {k: asdict(v) for k, v in data.items()}
        self._path.write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")

    def add(self, employee: employee.Employee) -> None:
        data = self._load()
        data[employee.id] = employee
        self._save(data)

    def get(self, employee_id: int) -> Employee | None:
        return self._load().get(employee_id)

    def list(self) -> List[employee.Employee]:
        return list(self._load().values())

    def delete(self, employee_id: int) -> None:
        data = self._load()
        data.pop(employee_id)
        self._save(data)