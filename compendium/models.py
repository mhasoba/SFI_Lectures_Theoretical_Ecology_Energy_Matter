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


# Figure 3 uses a separate parameter set.
producer = Consumer(1.0875, 3, .1, .6, .2)
specialist = Consumer(5.4, 32/3, .12, .625)
D, inflow, attack = .3, 40., 1.35


def equilibrium(grazed, yield3=.2):
    """Solve the positive balances for the chosen community."""
    R = producer.threshold(D)
    B1 = D * (inflow - R) / producer.uptake(R)
    F = producer.leak * producer.uptake(R) * B1
    if grazed:
        if not 0 < yield3 <= 1:
            raise ValueError("Grazer yield must be in (0, 1].")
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


def fluxes(state, yield3=.2):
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


def lake(t, state, yield3=.2):
    R, P, B1, B2, B3 = state
    f = fluxes(state, yield3)
    return np.array([D*(inflow-R) - f['uptake'],
                     f['release'] - D*P - f['specialist'],
                     (producer.growth(R)-D)*B1,
                     (specialist.growth(P)-D)*B2 - f['grazing'],
                     yield3*f['grazing'] - D*B3])


def eigenvalues(state, grazed, yield3=.2):
    """Complex-step Jacobian restricted to the species present."""
    n = 5 if grazed else 4
    columns = [lake(0, state + 1j*1e-20*v, yield3).imag[:n]/1e-20
               for v in np.eye(5)[:n]]
    return np.linalg.eigvals(np.column_stack(columns))
