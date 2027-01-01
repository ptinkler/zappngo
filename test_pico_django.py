import os
import unittest

os.environ["DJANGO_SETTINGS_MODULE"] = "pico_django"

import django
from django.core.management import call_command
from django.test import SimpleTestCase

django.setup()


class HelloTest(SimpleTestCase):
    def test_says_hello(self):
        self.assertEqual(self.client.get("/").content, b"Hello, World!")
        self.assertEqual(self.client.get("/Pete").content, b"Hello, Pete!")

    def test_other_paths_are_not_found(self):
        self.assertEqual(self.client.get("/a/b").status_code, 404)

    def test_settings_are_valid(self):
        call_command("check")

    def test_zappa_loads(self):
        from zappa import cli, handler  # noqa: F401


if __name__ == "__main__":
    unittest.main()
