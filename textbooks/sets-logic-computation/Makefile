.PHONY: all screen print cover FORCE
.NOTPARALLEL:
all: screen print cover

screen: slc-screen-gu.pdf
slc-screen-gu.pdf: slc-screen.tex FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<

print: slc-print-gu.pdf
slc-print-gu.pdf: slc-print.tex FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<

cover: slc-print-cover-gu.pdf
slc-print-cover-gu.pdf: slc-print-cover.tex slc-print-gu.pdf FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<
FORCE:

PANDOC ?= pandoc
INDEX_TEMPLATE ?= ../../../../misc/index-template.html
index.html: README.md $(wildcard $(INDEX_TEMPLATE)) FORCE
	$(PANDOC) $< -f markdown -t html --standalone $(if $(wildcard $(INDEX_TEMPLATE)),--template $(INDEX_TEMPLATE),) -o $@
