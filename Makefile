-include local/tex.mk

.PHONY: chapter preview figures check clean

chapter:
	python3 scripts/build_chapter.py

preview: chapter
	mkdir -p preview
	cp build/MatterAndEnergy.pdf preview/MatterAndEnergy.pdf

check:
	python3 compendium/test_models.py
	python3 scripts/check_notebooks.py

figures:
	python3 scripts/plot_growth.py
	python3 scripts/plot_community.py
	python3 scripts/plot_enrichment.py
	@set -e; for source in manuscript/figures/*.svg; do \
		tmp=$$(mktemp -d "$(CURDIR)/manuscript/figures/export-XXXXXX"); \
		inkscape "$(CURDIR)/$$source" --export-type=pdf --export-filename="$$tmp/export.pdf"; \
		test -s "$$tmp/export.pdf"; \
		mv "$$tmp/export.pdf" "$(CURDIR)/$${source%.svg}.pdf"; rmdir "$$tmp"; \
	done

clean:
	$(RM) -r build
