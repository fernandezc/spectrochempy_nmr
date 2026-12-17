"""Keep the typed NMR namespace aligned with the plugin's public members."""

import ast
from pathlib import Path

import spectrochempy_nmr


def test_namespace_stub_matches_public_plugin_members():
    stub = Path(spectrochempy_nmr.__file__).with_name("_namespace.pyi")
    declarations = ast.parse(stub.read_text(encoding="utf-8")).body
    reexports = {
        alias.asname
        for node in declarations
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
        if alias.asname is not None
    }
    aliases = {
        target.id
        for node in declarations
        if isinstance(node, ast.Assign)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    functions = {
        node.name for node in declarations if isinstance(node, ast.FunctionDef)
    }

    assert reexports | aliases | functions == set(dir(spectrochempy_nmr))
