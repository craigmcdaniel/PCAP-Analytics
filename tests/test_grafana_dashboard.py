import json
from pathlib import Path
import unittest


class GrafanaDashboardTests(unittest.TestCase):
    def test_dashboard_queries_and_links(self):
        root = Path(__file__).resolve().parents[1]
        dashboard = json.loads((root / "grafana/osiris-dashboards/osiris-timeline.json").read_text(encoding="utf-8"))
        self.assertEqual(dashboard["uid"], "osiris-timeline")
        panels = {p["id"]: p for p in dashboard["panels"]}
        self.assertEqual(set(panels), set(range(1, 8)))
        for n in range(2, 8):
            target = panels[n]["targets"][0]
            self.assertEqual(target["url_options"]["method"], "GET")
            self.assertEqual(target["parser"], "backend")
            self.assertEqual(target["datasource"]["uid"], "thoth-history")
        for n in (4, 5):
            link = panels[n]["fieldConfig"]["defaults"]["links"][0]
            self.assertIn("${__value.time}", link["url"])
            self.assertIn("${__from}", link["url"])
            self.assertIn("${__to}", link["url"])


if __name__ == "__main__":
    unittest.main()
