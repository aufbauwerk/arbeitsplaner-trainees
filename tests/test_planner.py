import unittest
import planner

class TestFilter(unittest.TestCase):
    def test_person(self):
        for person in planner.person:
            for tag in planner.tag:
                for woche in planner.woche:

                    tagesplan = planner.erstelle_tagesplan(person, tag, woche)
                    self.assertTrue((tagesplan["Person"]== person ).all())
                    self.assertTrue((tagesplan["Tag"]== tag ).all())
                    self.assertTrue((tagesplan["Woche"]== woche ).all())
    