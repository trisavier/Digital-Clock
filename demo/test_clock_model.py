import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clock_model import ClockModel


class ClockModelTests(unittest.TestCase):
    def test_six_digit_display_sources(self):
        m = ClockModel()
        m.hh, m.mm, m.ss = 12, 34, 56
        self.assertEqual(m.display, "12:34:56")
        m.mode, m.alarm_hh, m.alarm_mm = 3, 6, 7
        self.assertEqual(m.display, "06:07:00")
        m.mode, m.timer_mm, m.timer_ss = 5, 2, 9
        m.timer_hh = 12
        self.assertEqual(m.display, "12:02:09")
        m.mode, m.stopwatch_hh, m.stopwatch_mm, m.stopwatch_ss = 7, 23, 8, 42
        self.assertEqual(m.display, "23:08:42")

    def test_midnight_and_alarm_stop(self):
        m = ClockModel().preset("midnight")
        for _ in range(3):
            m.tick()
        self.assertEqual(m.display, "00:00:00")
        m.preset("alarm")
        for _ in range(3):
            m.tick()
        self.assertEqual(m.display, "06:00:00")
        self.assertTrue(m.alarm_out)
        m.press("stop")
        self.assertFalse(m.alarm_out)
        self.assertTrue(m.alarm_suppressed)

    def test_background_timer_done_and_stop_arbitration(self):
        m = ClockModel().preset("timer")
        m.timer_ss = 2
        m.press("stop")
        m.press("mode")
        m.tick().tick()
        self.assertTrue(m.timer_done)
        self.assertTrue(m.alarm_out)
        m.press("stop")
        self.assertFalse(m.timer_done)
        self.assertFalse(m.stopwatch_running)

    def test_stopwatch_continues_after_leaving_screen(self):
        m = ClockModel().preset("stopwatch")
        m.press("stop").tick().press("mode").tick()
        self.assertEqual(m.stopwatch_ss, 2)
        self.assertEqual(m.display, "00:00:02")

    def test_finish_setting_uses_mode_transitions_and_resumes_clock(self):
        m = ClockModel()
        m.press("mode").press("up").press("next").press("up")
        self.assertEqual((m.mode, m.hh, m.mm, m.ss), (2, 1, 1, 0))
        m.tick()
        self.assertEqual(m.ss, 0)  # SET_TIME_MINUTE khóa bộ đếm theo RTL.
        self.assertEqual(m.return_to_clock(), 4)
        self.assertEqual(m.mode, 0)
        self.assertTrue(m.count_enabled)
        m.tick()
        self.assertEqual(m.display, "01:01:01")

    def test_hour_navigation_borrow_and_stopwatch_carry(self):
        m = ClockModel().preset("timer")
        m.press("next").press("next")
        self.assertEqual(m.mode, 8)
        m.press("up")
        self.assertEqual(m.display, "01:00:06")
        m.timer_ss = 0
        m.press("stop").tick()
        self.assertEqual(m.display, "00:59:59")
        m.preset("stopwatch")
        m.stopwatch_hh, m.stopwatch_mm, m.stopwatch_ss = 23, 59, 59
        m.press("stop").tick()
        self.assertEqual(m.display, "00:00:00")


if __name__ == "__main__":
    unittest.main()
