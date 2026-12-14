# Matter and Energy computational compendium

These three notebooks follow the examples in the [chapter](../manuscript/chapter.tex). Each starts with a prediction that students can check against a carbon budget.

1. [01_single_consumer](notebooks/01_single_consumer.ipynb) — Does faster growth imply a lower break-even concentration? Vary uptake and maintenance separately and track carbon in sugar, biomass and carbon dioxide. Compare the carbon and energy budgets, change the temperature and test how dilution alters the effect of size.
2. [02_two_consumers](notebooks/02_two_consumers.ipynb) — Which consumer can invade when rare? Compare the growth curves at two water replacement rates, then follow a by-product through both consumers. Map the two competitors’ outcomes across supply and dilution, then calculate how much specialist biomass the by-product supports.
3. [03_community](notebooks/03_community.ipynb) — How does a third consumer affect carbon retention? Compare communities receiving the same inputs and account for carbon respired, retained and exported. Increase the sugar supply and then disturb each community at its own equilibrium.

## Run the notebooks

The pinned environment was tested on Linux x86-64. On another platform, use an isolated Python environment with NumPy, SciPy, Matplotlib, JupyterLab, ipykernel, ipywidgets, nbformat and nbclient and run the checks before relying on the results.

From the repository root on Linux with Python 3.14, create an environment for this chapter. The [requirements](requirements.txt) record the versions tested on Linux x86-64.

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r compendium/requirements.txt
make check
python -m jupyterlab compendium/notebooks
```

Open a notebook, select the Python 3 kernel from this environment and run the cells in order. Each notebook stands on its own. The saved plots show the worked examples. Run the notebook locally to use the sliders. Click **Run Interact** after changing a value. Restart the kernel and rerun the cells after editing [models.py](models.py). All examples use hypothetical parameters and require no external data.

## Check the calculations

Run `make check` to compare the model with the chapter and execute the notebooks without saving over your edits. The [tests](test_models.py) check the two competition outcomes, the limiting case of equal growth, the invasion threshold with cross-feeding, both lake budgets, local stability and carbon conservation during changes in grazer yield. They also check all three entry thresholds, the stability polynomial and the recovery times in Figure 4.

To refresh the saved plots and numbers for review, run `python scripts/check_notebooks.py --save-examples`. This overwrites the notebook outputs.

Run `make figures` with Inkscape installed to regenerate the chapter figures. Figure 2 uses the two growth curves. Choosing a yield of 0.5 for each species gives one way of separating the products of yield and uptake capacity or maintenance in those curves. The invasion calculation treats the contribution from the by-product as additive. Figure 3 uses a specialist that consumes only the by-product. Its [drawing template](../scripts/community-fluxes.svg.in) rounds the calculated fluxes for display.

## Reproducing the two lake budgets in Notebook 3

We use a separate hypothetical parameter set for Figure 3. Concentrations are in mg C per litre, time in days and fluxes in mg C per litre per day. Water replacement is $D=0.3$ and incoming sugar concentration is 40. The following rates are per unit of the corresponding consumer biomass.

- The first bacterium takes up $q_1=1.0875R/(3+R)$, releases a fifth as by-product and grows at $g_1=0.6(0.8q_1-0.1)$. Thus $F=0.2q_1 B_1$.
- The specialist takes up $q_2=5.4P/(32/3+P)$ and grows at $g_2=0.625(q_2-0.12)$. These parameter values stay fixed across the two lakes.
- The grazer consumes $G=1.35 B_2 B_3$ per unit volume per day. Its biomass changes at $0.2G-DB_3$. Set grazer biomass to zero for the first lake.

Use the chapter’s resource and biomass balances, with only the first bacterium consuming sugar. Check the following equilibria before exploring transients.

| Lake | Sugar | By-product | First bacterium | Specialist | Grazer |
|---|---:|---:|---:|---:|---:|
| Without grazing | 20/3 | 4/3 | 40/3 | 8/3 | 0 |
| With grazing | 20/3 | 8/3 | 40/3 | 10/9 | 2/9 |

Both lakes respire 4.8. The ungrazed equilibrium is stable within the grazer-free system. A rare grazer has a net growth rate of 0.42 per day there. The three-consumer equilibrium is locally stable. Equal respiration depends on the example’s parameters. Change the grazer yield and distinguish the immediate change in respiration from the eventual change after all stocks adjust.


## Reproducing Figures 4 and 5 in Notebook 3

We increase incoming sugar concentration at fixed water replacement. The [plot](enrichment_figure.py) uses external flux $I=D R_{in}$ on the horizontal axis. The producer, specialist and grazer enter at 2, 4 and $22/3$ mg C per litre per day respectively. At each threshold the entering species has zero biomass. To follow the resulting sequence use `equilibrium(inflow=I/D)`. Use `equilibrium(False, inflow=I/D)` to exclude the grazer even where it can invade.

Panel B shows the slowest asymptotic recovery rate of the full three-consumer equilibrium. At 12 and 24 units of input the corresponding times are 5.0 and 9.2 days. Panel C removes 1% of grazer biomass at fixed supply. The optional final sections derive the local stability condition and compare uptake curves with identical fluxes and different slopes.


Figure 5 compares two grazers across incoming carbon fluxes from 0 to 26. At yield 0.10, doubling input from 12 to 24 reduces the asymptotic timescale from 16.5 to 3.7 days. At yield 0.20 the same change increases it from 5.0 to 9.2 days. The contour map shows rates, so darker shading corresponds to shorter times. Use the horizontal slices to check the direction of each change.

The dashed line joins maxima along rows of fixed yield. The downstream block can have more than one candidate crossing. The [tests](test_models.py) check the high-input solution against all five eigenvalues and sampled rates on either side at 101 yields. The line ends at the edge of the plot when the peak falls outside it. These checks apply to the illustrated parameters.

To compare a carbon budget with a combustion energy budget, Notebook 1 uses the positive magnitudes of the model enthalpies in [Chakrawal et al. (2021)](https://doi.org/10.1016/j.soilbio.2021.108169). The fraction retained depends on the composition of the biomass and on consistent chemical reference states. Usable work for maintenance is a separate quantity.
