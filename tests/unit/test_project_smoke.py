import importlib


def test_core_project_packages_are_importable():
    """Verify that the initial application packages can be imported."""
    packages = [
        "app",
        "app.api",
        "app.core",
        "app.models",
        "app.orchestration",
        "app.services",
        "app.voice",
    ]
    for package_name in packages:
        module = importlib.import_module(package_name)
        assert module is not None, f"Failed to import {package_name}"
