import subprocess
import sys
import unittest
from pathlib import Path


class CaptionCliTests(unittest.TestCase):
    def test_help_does_not_require_model_download(self):
        script = Path(__file__).with_name("caption_image.py")
        result = subprocess.run(
            [sys.executable, str(script), "--help"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("pretrained BLIP model", result.stdout)


if __name__ == "__main__":
    unittest.main()
