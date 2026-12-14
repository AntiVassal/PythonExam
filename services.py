from abc import ABC, abstractmethod

from employee import Employee
from repositories import StaffRepository


class StaffServiceInterface(ABC):
    @abstractmethod
    def hire(self, employee: Employee) -> None:
        pass

    @abstractmethod
    def fire(self, employee: int) -> None:
        pass

    @abstractmethod
    def find(self, employee: int) -> Employee:
        pass

    def list(self) -> list[Employee]:
        pass


class StaffService(StaffServiceInterface):
    def __init__(self, repo: StaffRepository):
        self._repo = repo

    def hire(self, employee: Employee) -> None:
        if not employee.name.strip():
            raise Exception('Employee name cannot be empty')
        if self._repo.get(employee.id) is not None:
            raise Exception('Employee already exists')
        self._repo.add(employee)

    def fire(self, employee: int) -> None:
        self.find(employee)
        self._repo.delete(employee)

    def find(self, employee: int) -> Employee:
        employee = self._repo.get(employee)
        if employee is None:
            raise Exception('Employee not found')

        return employee

    def list(self) -> list[Employee]:
        return self._repo.list()