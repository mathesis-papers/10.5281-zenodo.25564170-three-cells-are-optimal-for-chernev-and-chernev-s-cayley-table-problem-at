Three cells are optimal for Chernev and Chernev's Cayley table problem at order 25
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex, or run pdflatex note.tex
twice. The bibliography is in the source.

Run python3 check.py with Python 3 and its standard library.
Each group has 625 table positions. For every ordered pair of positions,
including repetitions, the program encodes the six inputs and outputs
by the first index of each value. Comparing the two frequency tables
checks the counts of injective assignments of the labels in each pattern.
The cyclic model uses addition modulo 25. The elementary abelian model adds
base-five digits separately. The starting values are the possible images
of label 1 in the displayed three entries. The last two checks count
agreements for the two explicit bijections in Corollaries 5 and 6.

Expected output, cyclic group first where applicable

Ordered pairs per group 390625
Distinct patterns 109 109
Patterns with unequal multiplicities 0
Three-cell starting values 20 0
Balanced-digit agreements 475
Diagonal agreements in the cycle matching 20

Section 5 links both Lean sources. ChernevCayley.a_order25 establishes
the minimum. ChernevCayley.succ_le_a_prime_sq gives the conditional
prime-square lower bound. The general counting formula, query results
and fixed-position bounds have written proofs.
