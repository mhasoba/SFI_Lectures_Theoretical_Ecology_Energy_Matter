# Matter and Energy in Theoretical Ecology

Samraat Pawar and Jie Deng are developing an SFI Press chapter and companion tutorials for students with introductory ecology. The chapter follows matter and energy through a lake, then examines microbial consumer–resource dynamics from one species to a community.

## Review the opening

The working manuscript is [Chapter.tex](Chapter.tex). The [lake-budget illustration](Graphics/lake-budget.svg) has editable text and paths. All new chapter materials belong in this directory. The archive contains the [short teaching outline](../archive/main.tex) and the [expanded scientific outline](../archive/Notes.tex). The [SFI contributor template](../SFI_Theoretical_Lectures_in_Ecology_Template_for_Contributors/) supplies the style and fonts.

## Build the PDF

Use Python 3, latexmk, XeLaTeX and Biber with the publisher's TeX packages, including memoir and biblatex-chicago. On Linux the build script uses fontconfig to locate EB Garamond, CMU Bright and Kurier. The latter two can come from TeX Live's cm-unicode and kurier font collections.

Copy the supplied OTF files from SFI's contributor package into the directory containing `MemoirTemplate.tex`. The publisher provides these files with its template. From the chapter directory run

```sh
python3 scripts/build_chapter.py
```

Open [the chapter preview](build/MatterAndEnergy.pdf). The build uses the supplied page design and writes its font configuration and auxiliary files under `build/`. To regenerate the print figure after editing its SVG, run this command in this chapter’s Graphics directory and rebuild the chapter.

```sh
inkscape lake-budget.svg --export-type=pdf --export-filename=lake-budget.pdf
```

## Coauthor review

Review the opening and lake illustration together before developing the single-consumer example. Use the write-like-me pedagogical mode for chapter prose, figures and exercises, and technical mode for computational instructions. Keep editorial correspondence, working copies of source manuscripts, and publisher fonts local. Use bibliographic citations in shared material.
