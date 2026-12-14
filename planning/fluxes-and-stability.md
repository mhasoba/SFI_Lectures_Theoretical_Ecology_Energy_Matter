# Revision plan for Matter and Energy in Theoretical Ecology

Working baseline `b544b56` · 14 December 2026 · Proposed revision for discussion with Jie

## The question to carry through the chapter

**If we double the supply of sugar to the lake, will it support more species? Will it recover more quickly after a disturbance?**

Start with the carbon atom and the need for fresh energy. End with the same lake receiving more sugar. Let students predict the answer twice, first from the budget and then from the responses of the organisms. The point of the second prediction is to discover what a budget leaves out.

Use one example throughout the new material, the producer, specialist and grazer in Figure 3. Hold the dilution rate, substrate identity, yields and other biological parameters fixed. Vary incoming sugar concentration. This increases carbon and chemical energy supply together. It cannot identify their separate effects. Distinguish supply per litre per day, internal transfers, and turnover per unit stock.

## 1. Establish the result before rewriting the chapter

Start in [models.py](../compendium/models.py) and [test_models.py](../compendium/test_models.py). Retain the published example values as defaults. Pass supply explicitly through the balances, equilibrium, flux and Jacobian calculations. Avoid changing module globals in a notebook.

- Implement the washout, producer-only, producer–specialist and three-consumer equilibria. Check feasibility before plotting. The current ungrazed solver assumes both bacteria persist and can return negative biomass at low supply. Keep absent populations at zero and distinguish a boundary equilibrium from a positive equilibrium. Check each missing species’ invasion rate.
- Let $P_0$ be the specialist’s break-even concentration without grazing and $F$ the producer’s by-product release. With $D=0.3$ per day, $F=0.2D(R_{in}-R_1^*)$ on the positive producer branch. The specialist requires $F>DP_0$. A rare grazer requires $Y_3aB_2>D$, where $B_2=(F-DP_0)/q_2(P_0)$ in the ungrazed lake. Derive the combined threshold and show why it also marks the appearance of the positive grazed equilibrium in this model.
- Test just below, at and just above each boundary. For the current parameters, the producer, specialist and grazer enter successively at incoming concentrations of $20/3$, $40/3$ and $220/9$ mg C per litre. The corresponding external supply rates are 2, 4 and $22/3$ mg C per litre per day. The last two **internal** by-product flux thresholds are 0.4 and $16/15$. Equality gives zero biomass for the entering species.
- Check the carbon balance, stationarity, positivity and invasion signs independently. For the five-variable system use the full Jacobian when testing invasion of a boundary state. Label any calculation restricted to residents. At a zero eigenvalue linearisation alone is inconclusive.

Use the following calculations from the current model as regression checks. The recovery rate is minus the largest real part of the Jacobian eigenvalues. Its reciprocal is the asymptotic e-folding time for a generic small perturbation, distinct from the time to complete recovery.

| Incoming sugar (mg C/L) | External input (mg C/L/day) | Respiration (mg C/L/day) | Recovery rate (per day) | Timescale (days) |
|---:|---:|---:|---:|---:|
| 25 | 7.5 | 2.551 | 0.01528 | 65.4 |
| 35 | 10.5 | 4.055 | 0.22475 | 4.4 |
| 40 | 12 | 4.800 | 0.20036 | 5.0 |
| 80 | 24 | 10.603 | 0.10884 | 9.2 |

Check the full curve before describing a maximum. Compare 25 with 35 to show faster recovery, then 40 with 80 to show slower recovery. Hold community membership fixed for both comparisons.

### Mechanism to check in Notebook 3

Separate the upstream sugar–producer block from the downstream by-product–specialist–grazer block. One-way feeding makes the Jacobian block triangular. At the positive equilibrium the latter block has rows $(-A,-u,0)$, $(b,0,-c)$ and $(0,d,0)$, with all five coefficients positive. Derive them from the equations. Its characteristic polynomial is

$$
z^3+A z^2+(cd+ub)z+Acd.
$$

Check the cubic stability condition $A(cd+ub)>Acd$ and the upstream block independently. Near grazer entry, $d$ tends to zero. At high supply the specialist’s uptake slope falls, so $b$ tends to zero and the oscillatory pair loses damping. Check which mode controls recovery. This explains why weak damping here need not lead to sustained cycles at any finite enrichment. Keep the proof in an optional notebook section.

## 2. Revise the teaching sequence in [chapter.tex](../manuscript/chapter.tex)

| Location | Change | Space to recover |
|---|---|---|
| Opening box and first three sections | Keep the carbon puzzle. Add the prediction about enrichment to the learning objectives. Introduce stocks, fluxes and turnover once. | Combine the microbial motivation and the transition to maintenance. Keep the historical examples that do work later. |
| What about the energy? | Relate maintenance power per biomass to its carbon equivalent with $m=p_m/e$, where $e$ is usable energy per unit carbon for maintenance. State the fixed-conversion assumption. Ask whether equal carbon supplies meet equal energetic demands. | Replace one repeated explanation of efficiency. Keep the distinction between heat of combustion and available work. |
| Size, temperature and competition | Recall proportional acceleration of uptake and maintenance. Ask what happens if dilution also doubles. Use the neutral tie in Figure 2 to distinguish a positive mixture from recovery when rare. | Consolidate repeated explanations of break-even and leave one numerical substitution to Notebook 1. |
| Cross-feeding and Figure 3 | Derive the specialist condition. Introduce the grazer’s requirement in words and one inequality. Explain feasibility, invasion and coexistence at the point where each matters. | Move the full reconstruction of the specialist’s uptake and yield to Notebook 3. Keep one worked transfer and the return to Lindeman. |
| After the outlet budget, before Common pitfalls | Add **Does more food make the lake recover faster?** Ask students to perturb grazer biomass slightly around each lake’s own equilibrium. Explain slow recovery near entry and weak damping as uptake saturates. Show the 40 to 80 comparison. | Move the grazer-yield thought experiment to Notebook 3. Keep the empirical warning about inferring biomass from cell counts. |
| Pitfalls and Back to the lake | Replace one takeaway with the distinction between balanced flows and responses to changes in stocks. Return to the alga and the grazer. | Revise the existing six items. Avoid a second summary of the new section. |

Use *coexistence* for persistence together, *equilibrium feasibility* for positive equilibrium populations and *local asymptotic stability* for return after sufficiently small disturbances. State which measure of recovery is used. A change in supply moves the equilibrium. A pulse to biomass tests recovery at fixed supply. Do not conflate the two experiments.

## 3. Develop Figure 4 and the three notebooks together

- **Notebook 1.** Compare equal carbon supply at two assumed usable energy yields, holding maintenance power fixed. Explain the limitations of varying carbon-equivalent maintenance while fixing growth yield. Contrast doubling uptake and maintenance with doubling all rates, including dilution. For uniform scaling, show that time is rescaled and equilibrium stocks are unchanged.
- **Notebook 2.** Have students predict entry of the specialist from $F/D$, then calculate its biomass from the residual supply. Keep the additive subsidy to a sugar competitor distinct from the specialist case. Use the equal-threshold example to ask whether an arbitrary mixture will restore its original proportions.
- **Notebook 3.** Plot the supply sweep, then reduce grazer biomass by 1% at fixed supply and compare trajectories at 25, 35, 40 and 80. Repeat with a smaller pulse and a longer integration window near the boundary. Compare the envelope of deviations with linear predictions. Explain why transient peaks and asymptotic rates answer different questions. Add a supply–grazer yield feasibility map as an optional exercise.
- **Figure 4.** Generate three aligned panels from the same functions used in Notebook 3. Show equilibrium biomass, respiration and organic carbon export, and asymptotic recovery rate against external carbon input. Mark the three entry thresholds and the Figure 3 baseline. Plot recovery only on the positive three-consumer branch to avoid silently changing the perturbation being compared. Identify species by line style and check greyscale legibility. If space is tight, retain all three panels in the notebook and print only the essential comparison.
- **Optional theory.** Derive how the Jacobian depends on flux per stock and flux elasticity. Use two uptake curves with the same flux at the same stock but different slopes. Compare the result with [generalised modelling](https://link.springer.com/article/10.1007/s12080-011-0112-6). Contrast with [Rosenzweig’s paradox of enrichment](https://pubmed.ncbi.nlm.nih.gov/5538935/) and [the role of functional responses](https://pubmed.ncbi.nlm.nih.gov/15019502/). Use [food-web energetics](https://pubmed.ncbi.nlm.nih.gov/17732112/) and [metabolic scaling and coexistence](https://doi.org/10.1002/ecy.70173) to frame extensions. Verify the precise claims before inserting references. Defer a new syntrophy model and a general survey of stability measures.

## 4. Budget, review and completion

The baseline has 4,244 body words, 4,783 including boxes, notebook pointers and captions, and 22 pages with references starting on page 20. Use the same counting method throughout. The editors’ guide is roughly 4,000 words. Aim for 4,000–4,200 body words and 23–24 pages including references, leaving room within 25. These are working targets.

Allow about 450 new body words across energy (60), feasibility (130) and recovery (260). Recover about 550 from introduction and transitions (120), repeated growth arguments (100), detailed arithmetic and the yield exercise (230), and duplicated summaries (100). That gives about 4,144 body words. Count the new caption separately. Rebuild before deciding whether the full figure fits. Protect the worked reasoning if further cuts are needed.

1. Reconcile the independent second review with this proposal when available. Record which findings refer to the earlier draft. Compare any overlap with neighbouring lectures. Ask Jie particularly whether the distinction between feasibility, invasibility and persistence is convincing and where the metabolic assumptions need strengthening.
2. Verify the model and numerical checks first. Build the notebook experiments and figure next. Write the short chapter passages once those results are established.
3. Run `make check`, test controls in JupyterLab and compare saved outputs with fresh execution. Regenerate the figures, run `make preview`, inspect references, captions and page breaks, and update both READMEs. Confirm Figure 3 still reproduces its original two budgets.
4. Give the draft to a reader with one final task. Ask them to explain why doubling the input from 12 to 24 can raise respiration and slow recovery, and identify which observations would let them distinguish the two effects.
