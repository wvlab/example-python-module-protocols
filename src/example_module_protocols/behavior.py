from abc import abstractmethod
from typing import Protocol, runtime_checkable

@runtime_checkable
class Proto(Protocol):
    @abstractmethod
    def foo(self, x: int) -> str: ...

def consume(proto: Proto) -> str:
    return proto.foo(5)
