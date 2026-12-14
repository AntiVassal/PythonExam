import logging

from decorators import LoggingDecorator, CachingDecorator
from employee import Employee
from repositories import InMemoryStaffRepository, FileStaffRepository
from services import StaffService

logging.basicConfig(level=logging.INFO)

repo = LoggingDecorator(CachingDecorator(StaffService(InMemoryStaffRepository())))
repo.hire(Employee(0, "Ivan", ""))
repo.hire(Employee(1, "John", ""))

print(repo.list())