import logging

from api import hire_employee, get_employee
from decorators import LoggingDecorator, CachingDecorator
from employee import Employee
from repositories import InMemoryStaffRepository, FileStaffRepository
from services import StaffService

logging.basicConfig(level=logging.INFO)

repo = LoggingDecorator(CachingDecorator(StaffService(InMemoryStaffRepository())))
repo.hire(Employee(0, "Ivan", ""))
repo.hire(Employee(1, "John", ""))

user = {
    "role": "admin"
}
print(repo.list())

hire_employee(user, Employee(0, "Ivan", ""))
print(get_employee(user, 0))