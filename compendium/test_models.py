"""Independent numerical checks against the examples in the chapter."""
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import solve_ivp

from models import (Consumer, D, attack, closed, eigenvalues, equilibrium,
                    fluxes, invasion, lake, species1, species2)


class ChapterExamples(unittest.TestCase):
    def test_closed_litre(self):
        for u in np.arange(1, 3.01, .25):
            for m in np.arange(1, 3.01, .25):
                cell = Consumer(2*u, 1, .2*m, .5)
                assert_allclose(cell.growth(cell.threshold()), 0, atol=1e-12)
                assert_allclose(sum(closed(0, [4, .5, 0], cell)), 0, atol=1e-12)
        self.assertTrue(np.isinf(Consumer(1, 1, .2, .5).threshold(.4)))

    def test_competition(self):
        for rate, expected in [(.3, [.75, 2/3]), (.4, [1, 1]), (.6, [21/13, 7/3])]:
            assert_allclose([s.threshold(rate) for s in (species1, species2)], expected)
        assert_allclose(invasion(.4), [0, 0], atol=1e-12)
        for rate in np.arange(.1, .61, .05):
            one, two = invasion(rate)
            if not np.isclose(rate, .4):
                self.assertLess(one * two, 0)
                self.assertGreater(one * (rate - .4), 0)
        self.assertLess(invasion(.6, .08)[1], 0)
        self.assertGreater(invasion(.6, .09)[1], 0)
        with self.assertRaises(ValueError):
            invasion(.9)

    def test_budgets(self):
        for grazed, stocks, exports in [
            (False, [20/3, 4/3, 40/3, 8/3, 0], [4.8, 2.4]),
            (True, [20/3, 8/3, 40/3, 10/9, 2/9], [4.4, 2.8]),
        ]:
            x = equilibrium(grazed)
            assert_allclose(x, stocks)
            assert_allclose(lake(0, x), 0, atol=1e-12)
            f = fluxes(x)
            assert_allclose([f['biomass'], f['dissolved']], exports)
            assert_allclose(f['respiration'], 4.8)
            self.assertLess(max(eigenvalues(x, grazed).real), 0)
        assert_allclose(.2*attack*equilibrium(False)[3]-D, .42)
        with self.assertRaises(ValueError):
            equilibrium(True, .05)

    def test_transients(self):
        for y in np.linspace(.1, .4, 13):
            sol = solve_ivp(lake, (0, 180), equilibrium(True), args=(y,),
                            max_step=.25, rtol=1e-9, atol=1e-11)
            self.assertTrue(sol.success)
            self.assertGreaterEqual(sol.y.min(), 0)
            assert_allclose(sol.y[:, -1], equilibrium(True, y), atol=1e-4)
            f = fluxes(sol.y, y)
            assert_allclose(lake(0, sol.y, y).sum(axis=0),
                            12 - f['respiration'] - f['biomass'] - f['dissolved'],
                            atol=1e-12)


if __name__ == '__main__':
    unittest.main()
