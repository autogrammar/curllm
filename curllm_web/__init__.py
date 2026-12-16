"""Web client for curllm. CLI discovery does not initialize Flask."""

import sys
from types import ModuleType

from curllm_web.main import main

__all__ = ["app", "main"]


class _WebPackage(ModuleType):
    # Importing curllm_web.app binds that module on its parent. A module-level
    # __getattr__ alone would then return a module instead of the Flask object.
    def __getattribute__(self, name: str):
        if name == "app":
            from curllm_web.app import app

            return app
        return super().__getattribute__(name)


sys.modules[__name__].__class__ = _WebPackage
