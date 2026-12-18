import unittest
from rally import window


class ReturnTests(unittest.TestCase):
    def shot(self, vx, speed=80):
        return window(300, 260, 80, vx, 200, 280, 60, speed, 150)

    def test_right_bounce(self):
        self.assertEqual(self.shot(100), (1, 240, (210, 230)))

    def test_several_walls(self):
        self.assertEqual(self.shot(1300), self.shot(100))

    def test_negative_velocity(self):
        self.assertEqual(self.shot(-460), (1, 200, (170, 230)))

    def test_edge_contact(self):
        self.assertEqual(self.shot(100, 60)[2], (210, 210))
        self.assertIsNone(self.shot(100, 59)[2])

    def test_wall(self):
        self.assertEqual(self.shot(40, 120)[2], (270, 270))

    def test_bad_number(self):
        with self.assertRaises(ValueError):
            self.shot(float('nan'))
