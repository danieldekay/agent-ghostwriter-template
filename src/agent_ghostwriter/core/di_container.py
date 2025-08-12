"""Dependency injection container for SOLID architecture."""

from collections.abc import Callable
from typing import Any, TypeVar

T = TypeVar("T")


class DIContainer:
    """Simple dependency injection container."""

    def __init__(self) -> None:
        """Initialize container."""
        self._services: dict[type, Any] = {}
        self._factories: dict[type, Callable[[], Any]] = {}
        self._singletons: dict[type, Any] = {}

    def register_singleton(self, interface: type[T], implementation: T) -> None:
        """Register a singleton instance."""
        self._singletons[interface] = implementation

    def register_factory(
        self, interface: type[T], factory: Callable[[], T]
    ) -> None:
        """Register a factory function."""
        self._factories[interface] = factory

    def register_transient(self, interface: type[T], implementation: type[T]) -> None:
        """Register a transient service (new instance each time)."""
        self._services[interface] = implementation

    def get(self, interface: type[T]) -> T:
        """Get service instance."""
        # Check singletons first
        if interface in self._singletons:
            return self._singletons[interface]

        # Check factories
        if interface in self._factories:
            instance = self._factories[interface]()
            return instance

        # Check transient services
        if interface in self._services:
            implementation = self._services[interface]
            instance = implementation()
            return instance

        raise ValueError(f"Service {interface} not registered")

    def resolve_dependencies(self, cls: type[T]) -> T:
        """Auto-resolve dependencies based on type hints."""
        # This would be more complex in a real implementation
        # For now, just create instance
        return cls()


# Global container instance
container = DIContainer()
