from typing import assert_never, assert_type
from example_module_protocols import behavior
from example_module_protocols.implementations import bar

def assert_subtype[T](val: T, typ: type[T]) -> None:
    _ = (val, typ)

def main() -> None:
    print(behavior.consume(bar))
    _: behavior.Proto = bar
    return


if __name__ == "__main__":
    main()
