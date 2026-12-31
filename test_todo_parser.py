import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TodoParserTest(unittest.TestCase):
    def test_search_matches_text_after_second_colon(self):
        parser = Path(__file__).resolve().with_name("todo_parser.py")
        with tempfile.TemporaryDirectory(dir=".") as directory:
            (Path(directory) / "notes.py").write_text(
                "# TODO: Parser: handle quoted fields\n"
                "# TODO: Update examples\n"
            )
            output = subprocess.check_output(
                [sys.executable, "-I", "-B", str(parser), "-i", "notes.py",
                 "-search", "quoted"],
                cwd=directory,
                text=True,
            )

        self.assertEqual(
            output,
            "File: notes.py\nLine: 1 -> TODO: Parser: handle quoted fields\n\n",
        )


if __name__ == "__main__":
    unittest.main()
