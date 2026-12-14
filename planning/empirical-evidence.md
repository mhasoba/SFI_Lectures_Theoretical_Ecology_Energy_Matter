# Empirical examples for Matter and Energy

The [fourth draft](../preview/MatterAndEnergy.pdf) runs to 24 pages, with references starting on page 22. The editors suggested roughly 4,000 words and asked for 20–25 pages including figures and references. These notes explain how the examples in the [manuscript](../manuscript/chapter.tex) bear on the model predictions.

## 1. Does faster growth mean that more carbon stays in biomass?

Smith and colleagues, including Pawar, paired estimates of growth and respiration across temperatures for 29 bacterial strains. Over the temperature range considered, carbon use efficiency generally increased or showed no detectable trend. Only one strain showed a significant decline. Ask which changes in the relative rates could produce all three outcomes. [Smith et al. (2021), Ecology Letters](https://doi.org/10.1111/ele.13840)

For comparable biomass production and respiration fluxes, the fraction going to biomass is production divided by their sum under the chapter’s two-fate assumption. If organic products leave the cell, that sum can underestimate uptake. Total respiration includes the costs of growth as well as maintenance. These data therefore leave the temperature response of the break-even concentration open.

**Size comparison.** Figure 3a of Munson-McGee et al. shows a weak association between cell volume and inferred respiration in marine prokaryoplankton. Ask whether a plot of whole-cell respiration against volume can distinguish surface-related maintenance from volume-related maintenance. Growth, activity and taxonomic composition vary among cells. [Munson-McGee et al. (2022), Nature](https://doi.org/10.1038/s41586-022-05505-3)

## 2. Can competitors also feed one another?

All four isolates examined in detail could use the supplied glucose. Growth on metabolites left by other isolates showed that the same organisms could also benefit from one another. Ask the reader which of the chapter’s two cases best describes this community. The observation makes the shared-resource case especially interesting. The specialist case gives a simpler starting point. [Goldford et al. (2018), Science](https://doi.org/10.1126/science.aat1168)

Distinguish evidence of resource use from the explanation for persistence. The experiment involved serial transfers. The chapter assumes continuous replacement. Keep the numerical reversal with changing water flow explicitly hypothetical.

**Competition comparison.** Tilman compared 76 competition experiments along a two-resource gradient with model predictions. The coexistence region gives students a reason to revisit the assumption of one limiting resource. More than one model fitted the outcomes. [Tilman (1977), Ecology](https://doi.org/10.2307/1935608)

## 3. What would we miss by measuring the whole community?

In a freshwater reservoir experiment, enhanced flagellate grazing coincided with declining bacterial cell counts and a shift towards grazing-resistant flocs and filaments. Viral losses also changed. A community can respond to grazing through shifts in which organisms dominate, as well as through changes in their abundance. Ask whether bacterial counts alone tell us how much biomass carbon remains. Then ask what community respiration alone can tell us about the grazed fraction. [Šimek et al. (2001), Applied and Environmental Microbiology](https://doi.org/10.1128/AEM.67.6.2723-2733.2001)

The equality of respiration in the two model lakes follows from the chosen yields and fluxes. The reservoir study illustrates why the identity and form of the organisms matter. It leaves the predicted change in dissolved by-product export untested.

## Figures and further reading

- Figure 2 shows how the two predicted growth curves determine break-even concentrations at different rates of water replacement. The [plotting script](../scripts/plot_growth.py) gives the functions and parameter values.
- Figure 3 compares the carbon budgets of the two model lakes. The [compendium](../compendium/README.md) gives the fluxes and explains how to reproduce them.
- Figure 4 tests the effect of increasing sugar supply in the same model. The [community notebook](../compendium/notebooks/03_community.ipynb) distinguishes slow recovery from loss of stability. The curve is a theoretical prediction.
- Figure 5 compares recovery at two grazer yields. Both arrows are model experiments with dilution held fixed.
- The chapter points readers from the size comparison to [Saavedra et al. (2025), Ecology](https://doi.org/10.1002/ecy.70173) for the link between body size and multispecies competition.

## Scope of the local readings

The cell-size draft compares community size distributions with model expectations. Those distributions cannot identify a maintenance exponent. The temperature-interactions manuscript uses simulations and makes an assumption about uptake sensitivity based on growth data. Use these two readings to frame questions about inference. Keep unpublished results out of the chapter pending agreement with the authors. The [Cui, Marsland and Mehta lectures](https://arxiv.org/abs/2403.05497) provide background on consumer–resource models and their reduction to pairwise interactions for the compendium.
