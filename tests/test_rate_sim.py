import unittest
from rate_sim.core import compare_all, simulate_sliding_window, simulate_token_bucket

class TestRateSim(unittest.TestCase):
    def test_burst_and_window_behavior(self):
        burst = [0.01 * i for i in range(10)]
        tb = simulate_token_bucket(burst, rate_per_sec=1.0, capacity=4.0)
        self.assertEqual(tb["allowed"], 4)
        self.assertEqual(tb["dropped"], 6)
        sw = simulate_sliding_window([0.0, 0.2, 0.4, 1.05], max_requests=2, window_sec=1.0)
        self.assertEqual(sw["allowed"], 3)
        self.assertEqual(len(compare_all(burst, rate=2.0, burst=3.0)), 3)
