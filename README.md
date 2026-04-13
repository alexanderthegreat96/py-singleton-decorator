# Python Singleton Decorator
This module provides a singleton decorator using generic class type to manage and ensure that a given class is instantiated only once. It utilizes Python's `threading.Lock` to handle concurrency issues in a multi-threaded environment.

## Usage

### Basic Example

```python
import threading
from functools import wraps
from typing import Any, Callable, Dict, Type, TypeVar

# Generic Class Type
T = TypeVar("T")


# Decorator Using Generic Class Type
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
            raise RuntimeError(
                f"Attempted to re-initialize {cls.__name__} with arguments. "
                f"Singletons must be accessed without arguments after the first initialization."
            )
        return instances[cls]

    return get_instance


# Example usage
@singleton
class MySingletonClass:
    def __init__(self, value: int):
        self.value = value

    def display_value(self) -> None:
        print(f"Value of {self.__class__.__name__}: {self.value}")


# First instance creation
obj1 = MySingletonClass(42)
obj1.display_value()  # Output: Value of MySingletonClass: 42

# Second instance creation (same as first)
obj2 = MySingletonClass(100)
obj2.display_value()  # Output: Value of MySingletonClass: 42

try:
    obj3 = MySingletonClass(200, additional_arg=50)  # Raises RuntimeError
except RuntimeError as e:
    print(e)  # Output: Attempted to re-initialize MySingletonClass with arguments. Singletons must be accessed without arguments after the first initialization.
```

### Explanation

- **Generic Class Type**: The `T` is a type variable that allows the decorator to work with any class type, not just specific classes like in a statically typed language.

- **Decorator Logic**:
  - It maintains a dictionary `instances` to store instances of the class.
  - A lock `lock` ensures thread-safe access to the dictionary.
  - The `get_instance` function checks if an instance of the class exists. If not, it initializes and stores the instance in the dictionary. If the class is already instantiated and arguments are provided, it raises a `RuntimeError`.

- **Usage**: The decorator can be applied to any class to ensure that only one instance is created, no matter how many times it is accessed or how its constructor arguments change.

This approach ensures that singleton instances are managed efficiently in concurrent environments, making it suitable for applications where singletons play a crucial role, such as managing global resources or configuration settings.
