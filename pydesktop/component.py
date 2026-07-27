from collections.abc import Callable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def component(func: Callable[P, R]) -> Callable[P, R]:
    """Mark a Python function as a reusable PyDesktop component."""

    if not callable(func):
        raise TypeError("component expects a callable")
    return func
