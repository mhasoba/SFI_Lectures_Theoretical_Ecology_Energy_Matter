# Matter and Energy in Theoretical Ecology

Samraat Pawar and Jie Deng · SFI Lectures on Theoretical Ecology

If a carbon atom can cycle from lake water into an alga, through a bacterium and back to the water, why does the lake need a continuing energy supply?

## Fourth draft for review · 14 December 2026

[Read the chapter (PDF)](preview/MatterAndEnergy.pdf) or [open the LaTeX source](manuscript/chapter.tex). The PDF includes all five figures and the references. You can read it without installing TeX or the publisher’s fonts.

Our immediate aim is to send the draft to the editors for review in December. The revised chapter and working computational compendium are due in March 2027. The [computational compendium](compendium/README.md) includes three worked notebooks. Start with [one consumer](compendium/notebooks/01_single_consumer.ipynb), [competition and cross-feeding](compendium/notebooks/02_two_consumers.ipynb) or [grazing, carbon export and recovery](compendium/notebooks/03_community.ipynb). The last two reproduce the calculations in Figures 2–5.

The two enrichment experiments are on pp. 17–20. Figure 4 compares grazer trajectories after a small removal. Figure 5 compares the same change in food supply at two grazer yields. The final sections of Notebook 3 give the mathematical argument.

### Questions for Jie

1. Can a student tell which assumptions about cell size and maintenance we could test with the respiration data? Where would you bring in the link to competition among species?
2. In Figure 2, can the reader explain why changing the rate of water replacement reverses the competitive ranking? When we introduce cross-feeding, is it clear which resource each consumer can use?
3. Would a reader see why the two communities in Figure 3 respire the same amount of carbon even though the grazer changes what leaves the lake? Is it clear how much depends on our choice of yields?
4. Does the progression from a feasible equilibrium to invasion and recovery work? Can students see why first return and damping give different answers in Figure 4? Can they use Figure 5 to explain why the same increase in sugar supply has opposite effects at two grazer yields?

Please flag any passage where a student would need an extra step or where we could cut a paragraph. [Open an issue](https://github.com/mhasoba/SFI_Lectures_Theoretical_Ecology_Energy_Matter/issues/new) with the PDF page and a few words from the passage, or annotate the PDF. For direct edits, work on a branch from `main` and open a pull request.

## Writing the chapter

Edit [the manuscript](manuscript/chapter.tex) and [bibliography](manuscript/references.bib). The [LaTeX master](manuscript/main.tex) loads the publisher’s style, the figures and the chapter. The root directive in the manuscript points LaTeX editors to this master.

The [empirical examples](planning/empirical-evidence.md) summarise the evidence behind the chapter. The [teaching outline](planning/teaching-outline.tex) and [scientific outline](planning/scientific-outline.tex) record the original plan. Follow the manuscript for the current structure.

## Building the PDF

Use Make, Python 3, latexmk, XeLaTeX, Biber and TeX Live with memoir and biblatex-chicago. Install EB Garamond, CMU Bright and Kurier. On Linux, the [build script](scripts/build_chapter.py) uses fontconfig and TeX Live to locate fonts. Copy the publisher’s OTF files into [template/](template/) alongside MemoirTemplate.tex. Keep the supplied template intact.

A machine-specific `local/tex.mk` can supply paths for a local TeX installation. Git ignores this file.

Run these commands from the repository root.

- `make` builds `build/MatterAndEnergy.pdf`. Use this command from the VS Code terminal for the publisher font configuration.
- `make preview` builds the chapter and refreshes the tracked PDF in `preview/`. Commit that PDF with the source when sharing a new draft.
- `make check` runs the numerical tests and executes each notebook in a fresh kernel. Follow the [environment instructions](compendium/README.md) first.
- `make figures` regenerates Figures 2–5 from the [models](compendium/models.py), then exports all five SVGs to PDF with Inkscape. Edit Figure 1 directly in [lake-budget.svg](manuscript/figures/lake-budget.svg). For the other figures use the [growth plot script](scripts/plot_growth.py), [carbon budget template](scripts/community-fluxes.svg.in) and [enrichment plot](compendium/enrichment_figure.py). Check the PDFs in greyscale and commit both formats when the figures change.
- `make clean` removes the generated build directory. Run `make` again for a fresh preview.

Keep correspondence and editorial examples in `local/editorial/` and downloaded papers in `local/literature/`. Git ignores these directories, publisher fonts and build products. Cite papers through the bibliography.
