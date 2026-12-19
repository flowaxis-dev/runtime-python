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

    def test_isolated_stages(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path("examples/basic/app")
            one, two = Path(tmp) / "one.zip", Path(tmp) / "two.zip"
            package(app, one, "test")
            self.assertFalse(one.exists())
            self.assertEqual(package(app, one, "build"), package(app, two))
            with zipfile.ZipFile(one) as archive:
                self.assertEqual(archive.infolist()[0].date_time, (1980, 1, 1, 0, 0, 0))

    def test_disallow_extra_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "handler.py").write_text("def handle(e, c): return e")
            (app / "requirements.txt").touch()
            with self.assertRaises(ValueError):
                package(app, app / "out.zip", "build")
