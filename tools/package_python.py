"""Preview for one dependency-free Python Lambda handler on a disposable runner."""
import argparse
import ast
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import zipfile


def package(app, output, stage='all'):
    handler = app / "handler.py"
    if app.is_symlink() or not handler.is_file() or any(
        p.is_symlink() or not p.is_file() or (p != handler and not p.match("test_*.py"))
        for p in app.iterdir()
    ):
        raise ValueError("expected handler.py and flat tests only")
    source = handler.read_bytes()
    tree = ast.parse(source)
    if not any(isinstance(node, ast.FunctionDef) and node.name == "handle" for node in tree.body):
        raise ValueError("missing handler")
    if stage not in ("all", "build", "test"):
        raise ValueError("unsupported phase")
    if stage != "build":
        run_tests(app)
        if handler.read_bytes() != source:
            raise ValueError("source changed during tests")
    if stage == "test":
        return
    entry = zipfile.ZipInfo("handler.py")
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    with zipfile.ZipFile(output, "x") as bundle:
        bundle.writestr(entry, source)
    with zipfile.ZipFile(output) as bundle:
        if bundle.namelist() != ["handler.py"] or bundle.read("handler.py") != source:
            raise ValueError("invalid package")
    return sha256(output.read_bytes()).hexdigest()


def run_tests(app):
    subprocess.run([sys.executable, "-I", "-B", "-c",
                    "import unittest,sys; sys.path.insert(0,'.'); "
                    "tests=unittest.defaultTestLoader.discover('.'); "
                    "result=unittest.TextTestRunner().run(tests); "
                    "sys.exit(not (result.wasSuccessful() and result.testsRun > len(result.skipped)))"],
                   check=True, cwd=app, timeout=60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("app", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--stage", choices=["all", "build", "test"], default="all")
    args = parser.parse_args()
    digest = package(args.app, args.output, args.stage)
    if digest:
        print(digest)
