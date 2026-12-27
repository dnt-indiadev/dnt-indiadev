from datetime import date, timedelta
from pathlib import Path
import re
import unittest
from itertools import product
from xml.etree import ElementTree as ET

import activity
import banner


class Profile(unittest.TestCase):
    def test_streaks(self):
        self.assertEqual(activity.streaks([1, 1, 2, 0, 3]), (1, 3))
        self.assertEqual(activity.streaks([0, 0]), (0, 0))
        self.assertEqual(activity.streaks([2, 4, 0]), (0, 2))

    def test_calendar(self):
        days = [{"date": str(date(2024, 1, 1)+timedelta(days=i)), "contributionCount": i}
                for i in range(366)]
        data = {"weeks": [{"contributionDays": days}]}
        payload = {"data": {"user": {"contributionsCollection": {"contributionCalendar": data}}}}
        dates, counts = activity.calendar(payload)
        self.assertEqual(counts, list(range(2, 366)))
        for small in (False, True):
            xml = activity.dashboard(dates, [0]*364, small)
            self.assertIn("Peak 0", xml)
            ET.fromstring(xml)
        days.pop(100)
        with self.assertRaises(ValueError):
            activity.calendar(payload)
        with self.assertRaises(ValueError):
            activity.calendar({"errors": ["unavailable"]})

    def test_routes(self):
        for maze, columns in product((False, True), (52, 26)):
            path = list(activity.track(maze, columns))
            self.assertEqual(len(path), 364)
            self.assertEqual(set(path), set(product(range(columns), range(364 // columns))))
            for (x, y), (a, b) in zip(path, path[1:]):
                self.assertEqual(abs(x-a) + abs(y-b), 1)
            svg = activity.arcade([1]*364, maze, columns)
            self.assertIn("prefers-reduced-motion", svg)
            ET.fromstring(svg)

    def test_assets(self):
        root = banner.ROOT.parent
        text = (root / "README.md").read_text(encoding="utf8")
        for src in re.findall(r'src(?:set)?="(assets/[^"]+)"', text):
            ET.parse(root / src)
        for small in (False, True):
            file = banner.ROOT / ("hero-mobile.svg" if small else "hero.svg")
            self.assertEqual(file.read_text(encoding="utf8"), banner.render(small))
