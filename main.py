import logging

from api import hire_employee, get_employee
from decorators import logging_decorator, cache_decorator
from employee import Employee
from repositories import InMemoryStaffRepository, FileStaffRepository
from services import StaffService

logging.basicConfig(level=logging.INFO)

@logging_decorator
@cache_decorator
class AppService (StaffService):
    def __init__(self):
        super().__init__(InMemoryStaffRepository())

repo = AppService()
repo.hire(Employee(0, "Ivan", ""))
repo.hire(Employee(1, "John", ""))

user = {
    "role": "admin"
}
print(repo.list())

hire_employee(user, Employee(0, "Ivan", ""))
print(get_employee(user, 0))