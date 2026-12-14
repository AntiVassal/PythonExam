from decorators import log, require_role
from repositories import InMemoryStaffRepository, FileStaffRepository
from services import StaffService

service = StaffService(InMemoryStaffRepository())

@log(level="INFO")
@require_role("admin", "hr")
def hire_employee(user, employee):
    service.hire(employee)

@log(level="DEBUG")
def get_employee(user, employee):
    return service.find(employee)