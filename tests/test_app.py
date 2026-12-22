"""Run with: python -m unittest discover tests"""
import json
import unittest
from datetime import date

from src.ai import parse_response
from src.organise import group_for

NOTES = "Sipho will fix the form by 12 January. Someone should test backups soon."


def reply(**task):
    return json.dumps({"summary": "s", "action_items": [{"task": "t", **task}]})


class Tests(unittest.TestCase):
    def test_keeps_stated_details_inside_code_fences(self):
        raw = "```json\n" + reply(owner="Sipho", due_text="12 January",
                                  due_date="2027-01-12") + "\n```"
        task = parse_response(raw, NOTES)["action_items"][0]
        self.assertEqual((task["owner"], task["due_date"]), ("Sipho", "2027-01-12"))

    def test_rejects_invented_details(self):
        raw = reply(owner="Thandi", due_text="next Friday", due_date="2027-01-01")
        task = parse_response(raw, NOTES)["action_items"][0]
        self.assertEqual((task["owner"], task["due_date"]), ("TBD", "TBD"))

    def test_bad_reply(self):
        with self.assertRaises(ValueError):
            parse_response("Sorry, I can't.", NOTES)

    def test_overdue(self):
        task = {"done": False, "due_date": "2027-01-01"}
        self.assertEqual(group_for(task, date(2027, 1, 2)), "Overdue")


if __name__ == "__main__":
    unittest.main()
