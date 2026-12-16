import unittest
from loader import load_schedule


class TestScheduleLoader(unittest.TestCase):

    def test_1_old_format(self):
        payload = {"startsAt": "2026-12-16T19:30:00+03:00"}
        self.assertEqual(load_schedule(payload), "2026-12-16T19:30:00+03:00")

    def test_2_new_format(self):
        payload = {"startAt": "2026-12-16T19:30:00+03:00"}
        self.assertEqual(load_schedule(payload), "2026-12-16T19:30:00+03:00")

    def test_3_conflict(self):
        payload = {
            "startsAt": "2026-12-16T19:30:00+03:00",
            "startAt": "2026-12-16T20:00:00+03:00",
        }
        with self.assertRaisesRegex(ValueError, "Конфликт"):
            load_schedule(payload)

    def test_4_missing_time(self):
        payload = {"title": "Ночное наблюдение"}
        with self.assertRaisesRegex(KeyError, "Отсутствует"):
            load_schedule(payload)

    def test_5_both_equal(self):
        payload = {
            "startsAt": "2026-12-16T19:30:00+03:00",
            "startAt": "2026-12-16T19:30:00+03:00",
        }
        self.assertEqual(load_schedule(payload), "2026-12-16T19:30:00+03:00")


if __name__ == "__main__":
    unittest.main(verbosity=2)
