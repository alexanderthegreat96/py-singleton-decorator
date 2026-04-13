import threading
from functools import wraps
from typing import Any, Callable, Dict, Type, TypeVar

# Generic Class Type
T = TypeVar("T")


# Decorator Using Generic Class Type
# And pass the arguments for the class
def singleton(cls: Type[T]) -> Callable[..., T]:
    instances: Dict[Type[T], T] = {}
    lock = threading.Lock()

    @wraps(cls)
    def get_instance(*args: Any, **kwargs: Any) -> T:
        if cls not in instances:
            with lock:
                if cls not in instances:
                    instances[cls] = cls(*args, **kwargs)
        elif args or kwargs:
            # need to ensure that we do not call the class again using
            # arguments
            raise RuntimeError(
                f"Attempted to re-initialize {cls.__name__} with arguments. "
                f"Singletons must be accessed without arguments after the first initialization."
            )
        return instances[cls]

    return get_instance
