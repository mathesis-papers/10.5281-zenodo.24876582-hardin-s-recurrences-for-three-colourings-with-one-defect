# Hardin's recurrences for three-colourings with one defect

Haobo Ma and Wenlin Zhang · CC BY 4.0

Build the self-contained LaTeX source with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is in the main file.

Run `python3 verify.py` with Python 3. It constructs the column and row transfers from the bond definition and checks the integer identities and polynomial gcds in the note. To compare the counts with the published values, download the [A229589](https://oeis.org/A229589/b229589.txt) and [A229592](https://oeis.org/A229592/b229592.txt) b-files and run `python3 verify.py b229589.txt b229592.txt`.

The pinned declarations [`HardinA229588Strip.result`](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229588Strip.lean), [`HardinA229589Strip.result`](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229589Strip.lean), and [`HardinA229590Strip.result`](https://github.com/the-omega-institute/trureturing/blob/15bec4ed92670518f3abf5f7e6d0b56bedb76cf8/D5/S3/StatisticalMechanics/Potts/StripDefectsWide/A229590/HardinA229590Strip.lean) prove the height-three, height-four, and height-five recurrences at widths at least 7, 13, and 19, respectively. The sharp onsets, minimal orders, and other deductions use the written arguments and indicated integer identities. Labelled enumeration covers widths 1–3 at height four; the b-file comparisons cover widths 1–210 at heights four and seven.
