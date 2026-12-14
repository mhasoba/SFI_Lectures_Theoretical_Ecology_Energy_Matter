"""Independent numerical checks against the examples in the chapter."""
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import solve_ivp

from models import (Consumer, D, attack, closed, eigenvalues, equilibrium,
                    fluxes, invasion, lake, species1, species2, enrichment,
                    entry_points, mode_crossing, pulse_response, jacobian, producer, specialist)


class ChapterExamples(unittest.TestCase):
    def test_ridge(self):
        for y in np.linspace(.05, .4, 101):
            peak = mode_crossing(y)
            x = equilibrium(True, y, peak/D)
            eig = eigenvalues(x, True, y, peak/D)
            block = jacobian(x, y, peak/D)[np.ix_([1, 3, 4], [1, 3, 4])]
            roots = np.linalg.eigvals(block)
            self.assertGreater(max(roots.imag), .01)
            assert_allclose(roots.real, eig.real.max(), atol=1e-10)
            grid = np.r_[np.geomspace(D*entry_points(y)[2]+1e-6, 180, 90),
                         peak-.001, peak+.001]
            self.assertLess(enrichment(grid, y)[2].max(), -eig.real.max())

    def test_recovery_measures(self):
        for y, times in [(.1, [16.49, 3.72]), (.2, [4.99, 9.19])]:
            rates = enrichment([12, 24], y)[2]
            assert_allclose(1/rates, times, atol=.01)
        for I, first, last in [(12, 8.05, 7.18), (24, 3.37, 23.35)]:
            t, states, g = pulse_response(I)
            self.assertTrue((states > 0).all())
            assert_allclose(t[g >= 0][0], first, atol=.04)
            assert_allclose(t[abs(g) > .05][-1], last, atol=.04)
        for y in (.05, .1, .2, .4):
            threshold = 4 + 2/(3*y)
            assert_allclose(D*entry_points(y)[-1], threshold)
            self.assertEqual(equilibrium(yield3=y, inflow=threshold/D)[4], 0)
            self.assertGreater(equilibrium(yield3=y, inflow=(threshold+.001)/D)[4], 0)
        with self.assertRaises(ValueError):
            pulse_response(12, percent=0)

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

    def test_entry(self):
        bounds = [20/3, 40/3, 220/9]
        assert_allclose(entry_points(), bounds)
        for i, r in enumerate(bounds):
            for delta in (-1e-5, 0, 1e-5):
                x = equilibrium(inflow=r+delta)
                self.assertTrue(np.all(x >= 0))
                self.assertEqual(np.count_nonzero(x[2:]), i + int(delta > 0))
                assert_allclose(lake(0, x, inflow=r+delta), 0, atol=1e-12)
                rate = eigenvalues(x, inflow=r+delta).real.max()
                if delta:
                    self.assertLess(rate, 0)
                else:
                    assert_allclose(rate, 0, atol=1e-12)
                # Evaluate the missing species on the lower branch.
                R, P, B1, B2, _ = equilibrium(False, inflow=r+delta)
                invader = [producer.growth(r+delta), specialist.growth(.2*(r+delta-20/3)),
                           .2*attack*B2][i] - D
                if delta:
                    self.assertGreater(invader*delta, 0)
                else:
                    assert_allclose(invader, 0, atol=1e-12)
        with self.assertRaises(ValueError):
            equilibrium(inflow=-1)

    def test_enrichment(self):
        supply = D*np.array([25, 35, 40, 80])
        states, resp, rates = enrichment(supply)
        assert_allclose(resp, [2.55072, 4.05461, 4.8, 10.60256], atol=5e-6)
        assert_allclose(rates, [.015282, .224746, .200364, .108836], atol=1e-6)
        for r in np.linspace(0, 200, 401):
            x = equilibrium(inflow=r)
            assert_allclose(lake(0, x, inflow=r), 0, atol=1e-12)
            f = fluxes(x, inflow=r)
            assert_allclose(f['respiration'] + D*x.sum(), D*r)
            if x[-1] == 0:
                continue
            _, P, _, B, Z = x
            slope = 5.4*(32/3)/(32/3+P)**2
            A, u, b = D + slope*B, 5.4*P/(32/3+P), .625*slope*B
            c, d = attack*B, .2*attack*Z
            J = jacobian(x, inflow=r)
            assert_allclose(J[np.ix_([0, 2], [1, 3, 4])], 0)
            block = J[np.ix_([1, 3, 4], [1, 3, 4])]
            assert_allclose(np.poly(block), [1, A, c*d+u*b, A*c*d], atol=1e-12)
            self.assertLess(np.linalg.eigvals(J).real.max(), 0)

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
