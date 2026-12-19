from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile

from tools.package_python import package


class PackageTests(unittest.TestCase):
    def test_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.zip"
            self.assertEqual(len(package(Path("examples/basic/app"), path)), 64)
            with zipfile.ZipFile(path) as bundle:
                self.assertEqual(bundle.namelist(), ["handler.py"])

    def test_missing_handler_or_tests(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            output = app / "app.zip"
            with self.assertRaises(ValueError):
                package(app, output)
            (app / "handler.py").write_text("def handle(event, context): return event")
            with self.assertRaises(subprocess.CalledProcessError):
                package(app, output)
            self.assertFalse(output.exists())
