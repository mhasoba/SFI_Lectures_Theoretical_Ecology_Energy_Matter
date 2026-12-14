-include local/tex.mk

.PHONY: chapter figures clean

chapter:
	python3 scripts/build_chapter.py

figures:
	@set -e; for source in manuscript/figures/*.svg; do \
		inkscape "$(CURDIR)/$$source" --export-type=pdf --export-filename="$(CURDIR)/$${source%.svg}.pdf"; \
	done

clean:
	$(RM) -r build
