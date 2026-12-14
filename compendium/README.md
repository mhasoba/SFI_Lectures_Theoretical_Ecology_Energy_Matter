# Matter and Energy computational compendium

These three planned notebooks follow the examples in the [chapter](../manuscript/chapter.tex). Each starts with a prediction that students can check against a carbon budget.

1. **01_single_consumer.ipynb** — Does faster growth imply a lower break-even concentration? Vary uptake and maintenance separately and track carbon in sugar, biomass and carbon dioxide.
2. **02_two_consumers.ipynb** — Which consumer can invade when rare? Compare the growth curves at two water replacement rates, then follow a by-product through both consumers.
3. **03_community.ipynb** — How does a third consumer affect carbon retention? Compare communities receiving the same inputs and account for carbon respired, retained and exported.

Add notebooks under `notebooks/`, shared model code under `scripts/` and input data with source information under `data/` as the examples are developed. Keep downloaded caches in `data/cache/`.

## Reproducing the two lake budgets in Notebook 3

Use a separate hypothetical parameter set for Figure 3. Concentrations are in mg C per litre, time in days and fluxes in mg C per litre per day. Water replacement is $D=0.3$ and incoming sugar concentration is 40. The following rates are per unit of the corresponding consumer biomass.

- The first bacterium takes up $q_1=1.0875R/(3+R)$, releases a fifth as by-product and grows at $g_1=0.6(0.8q_1-0.1)$. Thus $F=0.2q_1 B_1$.
- The specialist takes up $q_2=5.4P/(32/3+P)$ and grows at $g_2=0.625(q_2-0.12)$. These parameter values stay fixed across the two lakes.
- The grazer consumes $G=1.35 B_2 B_3$ per unit volume per day. Its biomass changes at $0.2G-DB_3$. Set grazer biomass to zero for the first lake.

Use the chapter’s resource and biomass balances, with only the first bacterium consuming sugar. Check the following equilibria before exploring transients.

| Lake | Sugar | By-product | First bacterium | Specialist | Grazer |
|---|---:|---:|---:|---:|---:|
| Without grazing | 20/3 | 4/3 | 40/3 | 8/3 | 0 |
| With grazing | 20/3 | 8/3 | 40/3 | 10/9 | 2/9 |

Both lakes respire 4.8. The ungrazed equilibrium is stable within the grazer-free system. A rare grazer has a net growth rate of 0.42 per day there. The three-consumer equilibrium is locally stable. Equal respiration depends on the example’s parameters. Change the grazer yield and distinguish the immediate change in respiration from the eventual change after all stocks adjust.
