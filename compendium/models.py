"""Carbon in mg C per litre, time in days. See the chapter for assumptions."""
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Consumer:
    qmax: float
    K: float
    m: float
    Y: float
    leak: float = 0.

    def uptake(self, R):
        return self.qmax * R / (self.K + R)

    def growth(self, R):
        return self.Y * ((1 - self.leak) * self.uptake(R) - self.m)

    def threshold(self, D=0.):
        required = self.m + D / self.Y
        margin = (1 - self.leak) * self.qmax - required
        return self.K * required / margin if margin > 0 else np.inf


def closed(t, state, cell):
    """Sugar, biomass and cumulative respired carbon for a non-leaking cell."""
    R, B, _ = state
    uptake = cell.uptake(R) * B
    production = cell.growth(R) * B
    return [-uptake, production, uptake - production]


# Figure 2 specifies Y*qmax and Y*m. Y = 0.5 is one possible factorisation.
species1 = Consumer(4, 3, .2, .5)
species2 = Consumer(2, 1, .2, .5)


def invasion(D, extra=0., inflow=4.):
    """Net growth of 1 in resident 2, then 2 in resident 1 (additive subsidy)."""
    r1, r2 = species1.threshold(D), species2.threshold(D)
    if max(r1, r2) >= inflow:
        raise ValueError("Both residents must persist separately.")
    return species1.growth(r2) - D, species2.growth(r1) + extra - D


# Figures 3 and 4 use a separate parameter set.
producer = Consumer(1.0875, 3, .1, .6, .2)
specialist = Consumer(5.4, 32/3, .12, .625)
D, inflow, attack = .3, 40., 1.35


def entry_points(yield3=.2):
    """Incoming sugar concentrations at zero invasion growth, in food-chain order."""
    if not 0 < yield3 <= 1:
        raise ValueError("Grazer yield must be in (0, 1].")
    R = producer.threshold(D)
    P = specialist.threshold(D)
    second = R + P / producer.leak
    third = second + specialist.uptake(P) / (producer.leak * yield3 * attack)
    return np.array([R, second, third])


def equilibrium(grazed=None, yield3=.2, inflow=inflow):
    """Auto-select the uninvadable branch, or require a grazer / exclude it."""
    if not np.isfinite(inflow) or inflow < 0:
        raise ValueError("Supply concentration must be finite and non-negative.")
    R, second, third = entry_points(yield3)
    # Treat round-off at a branch intersection as zero invader biomass.
    tol = 16 * np.finfo(float).eps * max(1., inflow)
    if grazed and inflow <= third + tol:
        raise ValueError("Grazer cannot persist at this supply and yield.")
    if inflow <= R + tol:
        return np.array([inflow, 0., 0., 0., 0.])
    B1 = D * (inflow - R) / producer.uptake(R)
    F = producer.leak * producer.uptake(R) * B1
    if inflow <= second + tol:
        return np.array([R, F/D, B1, 0., 0.])
    if grazed is None:
        grazed = inflow > third + tol
    if grazed:
        B2 = D / (yield3 * attack)
        # F = D*P + q2(P)*B2 gives a quadratic with one positive root.
        b = D * specialist.K + specialist.qmax * B2 - F
        P = (np.sqrt(b*b + 4*D*F*specialist.K) - b) / (2*D)
        B3 = (specialist.growth(P) - D) / attack
        if B3 <= 0:
            raise ValueError("Grazer cannot persist at this yield.")
    else:
        P = specialist.threshold(D)
        B2 = (F - D*P) / specialist.uptake(P)
        B3 = 0.
    return np.array([R, P, B1, B2, B3])


def fluxes(state, yield3=.2, inflow=inflow):
    R, P, B1, B2, B3 = state
    U = producer.uptake(R)*B1
    F = producer.leak*U
    V = specialist.uptake(P)*B2
    G = attack*B2*B3
    C1 = U - F - producer.growth(R)*B1
    C2 = V - specialist.growth(P)*B2
    C3 = (1 - yield3)*G
    return dict(supply=D*inflow, sugar=D*R, uptake=U, release=F, product=D*P,
                specialist=V, grazing=G, resp1=C1, resp2=C2, resp3=C3,
                export1=D*B1, export2=D*B2, export3=D*B3,
                biomass=D*(B1+B2+B3), dissolved=D*(R+P), respiration=C1+C2+C3)


def lake(t, state, yield3=.2, inflow=inflow):
    R, P, B1, B2, B3 = state
    f = fluxes(state, yield3, inflow)
    return np.array([D*(inflow-R) - f['uptake'],
                     f['release'] - D*P - f['specialist'],
                     (producer.growth(R)-D)*B1,
                     (specialist.growth(P)-D)*B2 - f['grazing'],
                     yield3*f['grazing'] - D*B3])


def jacobian(state, yield3=.2, inflow=inflow):
    """Full Jacobian, including growth directions of absent species."""
    # For analytic rates Im f(x + ihv)/h gives the directional derivative without subtraction.
    columns = [lake(0, state + 1j*1e-20*v, yield3, inflow).imag/1e-20
               for v in np.eye(5)]
    return np.column_stack(columns)


def eigenvalues(state, grazed=True, yield3=.2, inflow=inflow):
    """Full spectrum by default. grazed=False excludes only the grazer."""
    J = jacobian(state, yield3, inflow)
    return np.linalg.eigvals(J if grazed else J[:4, :4])


def enrichment(inputs, yield3=.2):
    """External carbon fluxes in, stocks, respiration and full-chain return rates out."""
    concentrations = np.asarray(inputs) / D
    stocks = np.array([equilibrium(yield3=yield3, inflow=r) for r in concentrations])
    respiration = fluxes(stocks.T, yield3, concentrations)['respiration']
    recovery = np.array([-eigenvalues(x, True, yield3, r).real.max() if x[4] > 0
                         else np.nan for r, x in zip(concentrations, stocks)])
    return stocks, respiration, recovery


def pulse_response(supply, yield3=.2, percent=1., duration=40.):
    """Return time, states and grazer deviation in units of the initial removal."""
    from scipy.integrate import solve_ivp

    if not 0 < percent < 100 or duration <= 0:
        raise ValueError("Choose a removal between 0 and 100% and a positive duration.")
    r = supply / D
    x = equilibrium(True, yield3, r)
    loss = percent*x[4]/100
    start = x.copy()
    start[4] -= loss
    sol = solve_ivp(lake, (0, duration), start, args=(yield3, r), rtol=1e-11,
                    atol=1e-14, max_step=.2, t_eval=np.linspace(0, duration, 1201))
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.t, sol.y, (sol.y[4]-x[4])/loss


def mode_crossing(yield3):
    """Candidate maximum for the chapter parameters. Check dominance separately."""
    from scipy.optimize import brentq

    def condition(I):
        x = equilibrium(True, yield3, I/D)
        J = jacobian(x, yield3, I/D)
        A, u, b = -J[1, 1], -J[1, 3], J[3, 1]
        cd = -J[3, 4]*J[4, 3]
        # Substitute z = -A/3 in the downstream characteristic polynomial.
        return 2*A*A + 18*cd - 9*u*b

    limit = D*entry_points(yield3)[2]
    # There can be two roots at low yield. Bracket the high-input crossing.
    if not .05 <= yield3 <= .4:
        raise ValueError("Tested yield range is 0.05 to 0.40.")
    hi = 180.
    for lo in np.geomspace(hi, limit+1e-6, 100)[1:]:
        if condition(lo) <= 0:
            return brentq(condition, lo, hi)
        hi = lo
    raise ValueError("No mode crossing found.")
