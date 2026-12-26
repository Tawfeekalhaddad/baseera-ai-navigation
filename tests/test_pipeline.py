import unittest
from src.pipeline import BaseeraNavigator


class TestBaseeraPipeline(unittest.TestCase):
    def test_obstacle_warning_and_ble_zone(self):
        nav = BaseeraNavigator()
        res = nav.process_step(
            frame_meta={
                "objects": [
                    {"label": "stairs", "confidence": 0.91, "bbox": [0, 0, 100, 100], "distance_m": 1.5}
                ],
                "signs": ["Floor 2"],
            },
            odom_xy=(1.0, 2.0),
            rssi_map={"zone_a": -82, "zone_b": -55},
        )
        self.assertEqual(res["pose"]["zone"], "zone_b")
        self.assertIn("Caution: stairs 1.5m ahead", res["guidance"])
        self.assertIn("Floor 2", res["guidance"])


if __name__ == "__main__":
    unittest.main()
