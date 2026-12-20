"""Checks for the parts that run without Blender.

    python -m unittest discover -s tests
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from carforge import profiles, vault  # noqa: E402
from carforge.shapes import rounded_rect, superellipse  # noqa: E402
from carforge.spec import CarSpec, hex_to_linear  # noqa: E402


class VaultTests(unittest.TestCase):
    def test_every_car_note_loads(self):
        names = vault.list_cars()
        self.assertGreaterEqual(len(names), 4)
        for name in names:
            with self.subTest(car=name):
                spec = vault.load_spec(name)
                self.assertEqual(spec.name, name)
                self.assertEqual(spec.validate(), [])
                self.assertEqual(profiles.shape_problems(spec), [])

    def test_frontmatter_block_and_inline_lists(self):
        data = vault.parse_frontmatter(
            '---\ntags:\n  - car\n  - red\nlength: 4.2\ncolor: "#ff0000"\nxs: [1, 2]\n---\nbody')
        self.assertEqual(data["tags"], ["car", "red"])
        self.assertEqual(data["length"], 4.2)
        self.assertEqual(data["color"], "#ff0000")
        self.assertEqual(data["xs"], [1, 2])

    def test_unknown_keys_ignored_and_types_coerced(self):
        spec = CarSpec.from_dict({"length": "5", "spoke_count": 6.0, "tags": ["car"], "status": "done"})
        self.assertEqual(spec.length, 5.0)
        self.assertEqual(spec.spoke_count, 6)

    def test_bad_value_message(self):
        with self.assertRaises(ValueError):
            CarSpec.from_dict({"length": "long"})


class ShapeTests(unittest.TestCase):
    def test_arch_check_catches_big_wheels(self):
        spec = CarSpec(wheel_radius=0.45, nose_height=0.6)
        self.assertTrue(profiles.shape_problems(spec))

    def test_order_check(self):
        self.assertTrue(CarSpec(roof_front=0.2).validate())

    def test_profiles_meet_at_cabin_ends(self):
        spec = CarSpec()
        for t in (spec.windshield_base, spec.rear_base):
            self.assertAlmostEqual(profiles.roof_height(spec, t), profiles.belt_height(spec, t), places=6)
        mid = (spec.roof_front + spec.roof_rear) / 2
        self.assertAlmostEqual(profiles.roof_height(spec, mid), spec.height, places=6)

    def test_sections(self):
        pts = superellipse(20, 0.9, 0.2, 1.0, 4)
        self.assertEqual(len(pts), 20)
        self.assertAlmostEqual(max(y for y, _ in pts), 0.9, places=6)
        self.assertAlmostEqual(min(z for _, z in pts), 0.2, places=6)
        rr = rounded_rect(0.2, 0.33, -0.1, 0.1, 0.05)
        self.assertAlmostEqual(max(r for r, _ in rr), 0.33, places=6)

    def test_hex_colors(self):
        self.assertEqual(hex_to_linear("#ffffff"), (1.0, 1.0, 1.0, 1.0))
        r, g, b, _ = hex_to_linear("#808080")
        self.assertAlmostEqual(r, 0.2158605, places=5)


if __name__ == "__main__":
    unittest.main()
