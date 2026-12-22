# ગણસિદ્ધાંત
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: settheory-screen-gu.pdf settheory-print-gu.pdf settheory-print-cover-gu.pdf index.html

print: settheory-print-gu.pdf settheory-print-cover-gu.pdf

# the cover reads the number of pages of the print version
settheory-print-cover-gu.pdf: settheory-print-gu.pdf

%-gu.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html settheory-screen-gu.pdf
	convert settheory-screen-gu.pdf[0] settheory.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c settheory-screen.tex settheory-print.tex settheory-print-cover.tex
