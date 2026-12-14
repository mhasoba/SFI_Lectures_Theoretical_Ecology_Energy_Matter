# Matter and Energy in Theoretical Ecology

Samraat Pawar and Jie Deng · SFI Lectures on Theoretical Ecology

If a carbon atom can cycle from lake water into an alga, through a bacterium and back to the water, why does the lake need a continuing energy supply?

## Writing the chapter

Edit [the manuscript](manuscript/chapter.tex) and [bibliography](manuscript/references.bib). The [LaTeX master](manuscript/main.tex) loads the publisher’s style, the figures and the chapter. The root directive in the manuscript points LaTeX editors to this master.

The draft follows carbon through a lake, develops a single consumer’s maintenance budget and then asks when two consumers can coexist. A third consumer, a grazer, changes the balance between dissolved carbon and living biomass in the outflow. See the [teaching outline](planning/teaching-outline.tex), [scientific outline](planning/scientific-outline.tex) and [compendium plan](compendium/README.md).

## Building the PDF

Use Make, Python 3, latexmk, XeLaTeX, Biber and TeX Live with memoir and biblatex-chicago. Install EB Garamond, CMU Bright and Kurier. On Linux, the [build script](scripts/build_chapter.py) uses fontconfig and TeX Live to locate fonts. Copy the publisher’s OTF files into [template/](template/) alongside MemoirTemplate.tex. Keep the supplied template intact.

A machine-specific `local/tex.mk` can supply paths for a local TeX installation. Git ignores this file.

Run these commands from the repository root.

- `make` builds `build/MatterAndEnergy.pdf`. Use this command from the VS Code terminal for the publisher font configuration.
- `make figures` exports the editable SVG files in [manuscript/figures/](manuscript/figures/) with Inkscape. Run it after editing an illustration, check the PDF in greyscale and commit both versions.
- `make clean` removes the generated build directory. Run `make` again for a fresh preview.

Keep correspondence and editorial examples in `local/editorial/` and downloaded papers in `local/literature/`. Git ignores these directories, publisher fonts and build products. Cite papers through the bibliography.

Use the write-like-me pedagogical mode for chapter prose, figures and exercises, and technical mode for computational instructions.
