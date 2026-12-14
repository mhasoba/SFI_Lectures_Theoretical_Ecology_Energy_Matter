# Phase diagrams for the lake chapter

The fourth draft implements the two-panel figure and the notebook exercises below. This plan records the original rationale and numerical checks.

Revision proposal following [the fluxes and stability revision](fluxes-and-stability.md) at `3676433`. The third draft has four figures, 4,006 body words and 22 pages including references. Figure 4 already gives a one-dimensional enrichment experiment. [Notebook 3](../compendium/notebooks/03_community.ipynb) already plots the grazer boundary and varies yield at fixed input. Extend these calculations.

## What should a student be able to explain?

> We doubled the sugar supply to two lakes. Both supported more grazers. In one lake the grazers recovered faster after a small disturbance. In the other they recovered more slowly. How could we have predicted which was which?

Keep the substrate, dilution and all traits except grazer yield fixed. Change the incoming carbon flux from 12 to 24 mg C per litre per day in each lake. Compare a grazer retaining a tenth of the carbon it eats with one retaining a fifth. Establish a new equilibrium at each supply before applying the same small proportional pulse. Yield here is a biomass carbon conversion fraction. The experiment does not independently vary useful energy per unit carbon.

## 1. Validate the two-dimensional calculation

Extend [models.py](../compendium/models.py) and [test_models.py](../compendium/test_models.py) first. Use the same model for the printed panels and notebook. Take external input $I=D R_{in}$ along the horizontal axis and grazer yield $Y_3$ vertically. Keep $D=0.3$ per day. Start with the existing plot ranges of 0–26 and 0.05–0.40.

**Feasibility.** With producer release fraction $\ell=0.2$, by-product supply is $F=\ell(I-DR_1^*)$ on the positive producer branch. In the ungrazed lake the specialist holds the by-product at $P_0$ and has biomass $(F-DP_0)/q_2(P_0)$. Use the rare grazer condition $Y_3 a B_2>D$ to obtain

$$
I_{\rm crit}=DR_1^*+\frac{DP_0}{\ell}
 +\frac{Dq_2(P_0)}{\ell a Y_3}
 =4+\frac{2}{3Y_3}.
$$

For these parameters producer and specialist entry occur at 2 and 4. The full chain is feasible strictly above the grazer curve in supply. For example, reducing yield from 0.20 to 0.10 raises the minimum input from 7.33 to 10.67. Check each threshold from below, at equality and from above. Verify the stock and flux balances and invasion rates. Label the resident community selected when missing species can arrive. A feasible grazer-free equilibrium can still exist where a grazer would invade.

**Recovery.** Within the positive three-consumer region calculate $\rho=-\max_i\mathrm{Re}\,\lambda_i$ from the full five-variable Jacobian. Mask the rest. Test the existing fixed-yield section against Figure 4 and the fixed-input section against Notebook 3. Recheck these preliminary calculations independently with pulse simulations. Times are asymptotic e-folding times, not times to full recovery.

| Grazer yield | Input | Recovery rate per day | Timescale in days |
|---:|---:|---:|---:|
| 0.10 | 12 | 0.0607 | 16.5 |
| 0.10 | 24 | 0.269 | 3.7 |
| 0.20 | 12 | 0.2004 | 5.0 |
| 0.20 | 24 | 0.1088 | 9.2 |

**Where is recovery fastest?** Preliminary numerical maxima at fixed yield occur near inputs 27.97, 14.68, 10.27 and 6.26 for yields 0.10, 0.15, 0.20 and 0.40 respectively. At 0.05 the estimated maximum lies near 77.8. Search beyond the plotting window and refine each candidate against a denser grid. Trace only resolved interior maxima. A maximum along a row can differ from one along a column. Do not infer a universal optimal yield or a change of stability from a crest in the surface.

For the optional mathematical exercise, follow the real mode and the oscillatory pair of the downstream block in Notebook 3. The trial maxima occur where their real parts coincide. With the notebook's cubic, their common real part would be $-A/3$ by the trace. Substitution gives the candidate condition $2A^2+18cd-9ub=0$. Verify that a complex pair exists, that the upstream block decays faster, and that the dominant decay rate increases then decreases across each candidate. Keep the interpretation conditional on those checks. This crossing need not produce a bifurcation.

## 2. Prototype Figure 5 in Notebook 3

Use two vertically aligned panels with identical axes, legible in greyscale at the publisher's text width. A student should be able to trace both input changes with a finger.

- **A. Who can persist?** Draw the three analytical boundaries and label washout, producer alone, both bacteria, and both bacteria with the grazer. Use a key if the first two regions are narrow. Specify the equilibrium and invasion assumptions in the caption.
- **B. How fast is recovery?** Use labelled contours of recovery rate per day. Leave infeasible cells blank and repeat the grazer boundary. Add a thin line for the supply giving fastest recovery at each yield only if it helps readers explain the two experiments. Distinguish that line from the feasibility boundary.
- Mark the four worked points and two horizontal arrows from 12 to 24. Identify the 0.20 row as the slice shown in Figure 4. Avoid mixing rate and time on the colour scale. Check that the 0.10 arrow ends before its maximum and that both 0.20 points lie beyond theirs.

Keep Figure 4 for its accessible introduction to rates, stocks and flows. Add Figure 5 after the recovery argument if it earns its space. If print size or pagination makes the comparison hard to read, simplify Figure 4 or put the full contour map in the notebook and retain the two contrasting predictions in the chapter.

## 3. Integrate the argument into the chapter

In [chapter.tex](../manuscript/chapter.tex), ask how much extra sugar would compensate for halving grazer yield immediately after deriving the invasion condition. Give the numerical boundary in the main text and leave its derivation with the exercises. Revisit the question after Figure 4. Let students predict the second lake's response before reading the four recovery times. Explain that the low-yield grazer initially lives close to its entry threshold, whereas the higher-yield chain is already on the declining side of the recovery curve. Ask which measurement would be missing if we knew only the carbon supply.

Allow 140–180 new body words and a 60–80 word caption. Recover about 100 words by combining the two explanations of damping, shortening the comparison with the ungrazed budget and moving detailed reading instructions to the notebook. Keep the carbon atom, the worked invasion sum and the distinction between supply and pulse. Aim for 4,000–4,100 body words and 23–24 pages including references. Report inclusive counts separately.

## 4. Extend the exercises in order of value

1. **Notebook 3, core.** Replace the single boundary plot with the shared Figure 5 routine. Link the yield control to a horizontal slice and a pulse experiment at both inputs. Let students solve for the minimum yield at fixed supply. Test a yield for which only one of the two lakes can support a grazer.
2. **Notebook 3, optional.** Plot specialist against grazer biomass after a small disturbance with the producer at equilibrium. Compare low, intermediate and high supply, mark equilibria and show time direction. Explain that the unplotted by-product concentration also changes. These are projected trajectories. Avoid a two-dimensional vector field or nullclines without a justified reduction.
3. **Notebook 2, extension.** Plot dilution against incoming sugar concentration using the two break-even curves. Mark washout and each competitive winner. Restrict the tie at $D=0.4$ to inflow concentrations above 1. A neutral family of mixtures does not restore a particular composition. Keep the additive subsidy exercise separate until explicit by-product dynamics support a coexistence calculation.

## 5. Decide what goes to Jie

- Compare a stand-alone Figure 5 with the current four-figure PDF. Ask Jie whether she can infer both response directions without reading the paragraph, and whether the distinction between feasible communities and locally stable equilibria is clear.
- Generate the SVG and PDF from the same code as the notebook, update the Makefile and both READMEs, then run `make check`, `make figures` and `make preview`. Test the live controls, check saved outputs, inspect both panels in print and confirm the boundary, units, cross-references, page count and word counts.
- Reconcile any outstanding external review against the draft actually reviewed. Keep the current third draft available for comparison. If space is tight, prioritise the two-lake reversal over extra theory or additional plots.
