import unittest
from unittest.mock import patch

from zulint.custom_rules import RuleList


class RuleListTest(unittest.TestCase):
    def test_default_exclusion(self) -> None:
        for rule_list in (
            RuleList(["py"], []),
            RuleList(["py"], [], exclude_files_in=None),
        ):
            with self.subTest(rule_list=rule_list):
                with patch.object(
                    rule_list, "custom_check_file", return_value=True
                ) as check_file:
                    self.assertTrue(rule_list.check({"py": ["app/file.py"]}))
                self.assertEqual(check_file.call_args.args[:2], ("app/file.py", "py"))

    def test_excluded_prefix(self) -> None:
        rule_list = RuleList(["py"], [], exclude_files_in="app/")
        with patch.object(
            rule_list, "custom_check_file", return_value=True
        ) as check_file:
            self.assertTrue(
                rule_list.check(
                    {"py": ["app/file.py", "app/nested/file.py", "application/file.py"]}
                )
            )
        self.assertEqual(check_file.call_count, 1)
        self.assertEqual(check_file.call_args.args[:2], ("application/file.py", "py"))

    def test_exclusion_applies_to_all_languages(self) -> None:
        rule_list = RuleList(["py", "js"], [], exclude_files_in="generated/")
        with patch.object(rule_list, "custom_check_file") as check_file:
            self.assertFalse(
                rule_list.check(
                    {"py": ["generated/file.py"], "js": ["generated/file.js"]}
                )
            )
        check_file.assert_not_called()

    def test_empty_prefix(self) -> None:
        rule_list = RuleList(["py"], [], exclude_files_in="")
        with patch.object(rule_list, "custom_check_file") as check_file:
            self.assertFalse(rule_list.check({"py": ["app/file.py"]}))
        check_file.assert_not_called()

    def test_custom_check_file_is_excluded(self) -> None:
        rule_list = RuleList(["py"], [])
        with patch.object(rule_list, "custom_check_file") as check_file:
            self.assertFalse(rule_list.check({"py": ["tools/custom_check.py"]}))
        check_file.assert_not_called()
