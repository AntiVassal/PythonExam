import functools
import logging

import employee
from employee import Employee
from services import StaffServiceInterface


class StaffServiceDecorator(StaffServiceInterface):
    def __init__(self, inner: StaffServiceInterface):
        self._inner = inner

    def hire(self, employee: Employee):
        return self._inner.hire(employee)

    def fire(self, employee: int):
        return self._inner.fire(employee)

    def find(self, employee: int):
        return self._inner.find(employee)

    def list(self):
        return self._inner.list()

class LoggingDecorator(StaffServiceDecorator):
    def hire(self, employee: Employee):
        logging.info(f"Hire: {employee.id}")
        return super().hire(employee)

    def fire(self, employee: int):
        logging.info("Fire: {employee}")
        return super().fire(employee)

class CachingDecorator(StaffServiceDecorator):
    def __init__(self, inner: StaffServiceInterface):
        super().__init__(inner)
        self._cache = {}

    def find(self, employee: int):
        if employee not in self._cache:
            self._cache[employee] = super().find(employee)
        return self._cache[employee]

    def fire(self, employee: int):
        super().fire(employee)
        self._cache.pop(employee)

class RetryDecorator(StaffServiceDecorator):
    def __init__(self, inner: StaffServiceInterface, attempts: int):
        super().__init__(inner)
        self.attempts = attempts

    def _retry(self, fn, *args):
        for i in range(1, self.attempts):
            try:
                return fn(*args)
            except OSError:
                if i == self.attempts - 1:
                    raise

    def find(self, employee: int):
        return self._retry(super().find, employee)
    def list(self):
        return self._retry(super().list)

class AccessDecorator(StaffServiceDecorator):
    def __init__(self, inner: StaffServiceInterface, role: str):
        super().__init__(inner)
        self._role = role

    def hire(self, employee: Employee):
        self._check()
        return super().hire(employee)

    def fire(self, employee: int):
        self._check()
        return super().fire(employee)

    def _check(self):
        if self._role != "admin":
            raise PermissionError()


def log(level="INFO"):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            lvl = getattr(logging, level)
            logging.log(lvl, f"{func.__name__}({args[1:]})")
            result = func(*args, **kwargs)
            logging.log(lvl, f"{func.__name__} = {result}")
            return result

        return wrapper
    return decorator

def require_role(*roles):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user, *args, **kwargs):
            if user["role"] not in roles:
                raise PermissionError()
            return func(user, *args, **kwargs)
        return wrapper
    return decorator

