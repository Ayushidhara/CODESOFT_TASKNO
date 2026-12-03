import unittest

if __package__:
    from .face_utils import safe_subject_name
else:
    from face_utils import safe_subject_name


class FaceUtilityTests(unittest.TestCase):
    def test_subject_name_is_sanitized(self):
        self.assertEqual(safe_subject_name("  Alex Smith  "), "Alex_Smith")

    def test_subject_name_rejects_empty_or_path_only_input(self):
        for value in ("", " ../ ", "!!!"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                safe_subject_name(value)

    def test_subject_name_is_bounded(self):
        self.assertLessEqual(len(safe_subject_name("a" * 100)), 64)


if __name__ == "__main__":
    unittest.main()
