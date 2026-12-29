"""Exercise the example without downloading a table or writing Test.png."""

from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class VisualizationTest(unittest.TestCase):
    def plot(self, table):
        example = Path(__file__).resolve().parents[1] / 'examples' / 'visualization.py'
        with patch.object(pd, 'read_html', return_value=[table]), patch.object(plt, 'savefig'):
            runpy.run_path(str(example))
        figure = plt.gcf()
        self.addCleanup(plt.close, figure)
        return figure.axes[0].collections[0].get_offsets()

    def test_one_spoke_per_validated_column(self):
        # WikiDataSource drops the two metadata rows.
        table = pd.DataFrame({
            'A': [0, 0, 9, 11],
            'Label': ['unit', 'type', 'first', 'second'],
            'B': [0, 0, 12, 10],
        })
        points = self.plot(table)
        np.testing.assert_allclose(points[:, 0], [np.pi, np.pi, 2 * np.pi, 2 * np.pi])
        np.testing.assert_allclose(points[:, 1], [0.12, 0.14, 0.12, 0.14])

    def test_no_applicable_columns(self):
        table = pd.DataFrame({'Label': ['unit', 'type', 'first', 'second']})
        self.assertEqual(len(self.plot(table)), 0)
