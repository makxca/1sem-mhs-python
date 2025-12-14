uv run python src/hw2.py > artifacts/2/output.tex
cp src/_original_latexthings/png.png artifacts/2/
cd artifacts/2
pdflatex output.tex
