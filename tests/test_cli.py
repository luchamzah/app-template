import contextlib
import io
import unittest
from unittest.mock import patch

from app_template.__main__ import main


class MainTests(unittest.TestCase):
    def test_default_greeting(self):
        output = io.StringIO()
        with patch("sys.argv", ["app-template"]), contextlib.redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue(), "Hello, World!\n")

    def test_custom_name(self):
        output = io.StringIO()
        with patch("sys.argv", ["app-template", "--name", "Ada"]), contextlib.redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue(), "Hello, Ada!\n")


if __name__ == "__main__":
    unittest.main()
