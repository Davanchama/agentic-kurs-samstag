import tempfile
import unittest
from pathlib import Path

from db import UserDatabase


class TestUserDatabase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp_dir.name) / "test_users.db"
        self.db = UserDatabase(self.db_path)

    def tearDown(self) -> None:
        self._tmp_dir.cleanup()

    def test_create_and_verify_user(self) -> None:
        self.db.create_user("alice@example.com", "secret123")
        self.assertTrue(self.db.user_exists("alice@example.com"))
        self.assertTrue(self.db.verify_login("alice@example.com", "secret123"))
        self.assertFalse(self.db.verify_login("alice@example.com", "wrong"))

    def test_persists_across_instances(self) -> None:
        self.db.create_user("bob@example.com", "hunter2")
        reopened = UserDatabase(self.db_path)
        self.assertTrue(reopened.verify_login("bob@example.com", "hunter2"))

    def test_duplicate_email_raises_value_error(self) -> None:
        self.db.create_user("carol@example.com", "pass1")
        with self.assertRaises(ValueError):
            self.db.create_user("carol@example.com", "pass2")

    def test_unknown_user_cannot_log_in(self) -> None:
        self.assertFalse(self.db.verify_login("nobody@example.com", "anything"))


if __name__ == "__main__":
    unittest.main()
