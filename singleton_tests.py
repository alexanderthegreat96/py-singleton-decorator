import threading
from typing import List

import pytest

from singleton import singleton


def test_singleton_identity():
    """Verify that multiple calls return the exact same object instance."""

    @singleton
    class TestConfig:
        def __init__(self):
            self.value = 42

    obj1 = TestConfig()
    obj2 = TestConfig()

    assert obj1 is obj2
    assert obj1.value == obj2.value
    obj1.value = 100
    assert obj2.value == 100


def test_singleton_arguments_error():
    @singleton
    class Database:
        def __init__(self, name: str):
            self.name = name

    db = Database(name="prod_db")
    assert Database() is db

    with pytest.raises(RuntimeError, match="Attempted to re-initialize"):
        Database(name="new_db")


def test_singleton_thread_safety():
    """Stress test the singleton with multiple threads trying to initialize it simultaneously."""

    @singleton
    class HeavyResource:
        def __init__(self):
            import time

            time.sleep(0.01)
            self.id = threading.get_ident()

    instances: List[HeavyResource] = []

    def create_instance():
        inst = HeavyResource()
        instances.append(inst)

    threads = [threading.Thread(target=create_instance) for _ in range(50)]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    first_instance = instances[0]
    for i in instances:
        assert i is first_instance


def test_inheritance_check():
    """Verify that a singleton can still behave like its parent class."""

    class Base:
        def greet(self):
            return "hello"

    @singleton
    class Child(Base):
        pass

    c = Child()
    assert c.greet() == "hello"
    assert isinstance(c, Base)
