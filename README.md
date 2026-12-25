# Erdős Problem #584 — explicit D(5,q) obstruction table (finite audit)

## Statement (literal webpage form)
A graph on n vertices with delta n^2 edges should contain H1 with
>> delta^3 n^2 edges in which every two edges lie on a cycle of length
at most 6 (incident edges on a 4-cycle), and H2 with >> delta^2 n^2
edges in which every two edges lie on a cycle of length at most 8.

## Result (finite partial advance / audit only)
Explicit Lazebnik–Ustimenko–Woldar graphs D(5,q) for q=2,3,5,7 are
constructed from the defining equations and checked exactly
(`results.txt`): n=2q^5 vertices, e=q^6 edges, q-regular, and **no cycle
of length <= 8** (exact girth 16, 12, 10 for q=2,3,5 by BFS from every
vertex in Python; q=7 by depth-4 BFS from every vertex in C).
For such a graph any H2 with the stated cycle property has at most
1 edge, while delta = e/n^2 = 1/(4q^4) and delta^2 n^2 = q^2/4
(=12.25 already at q=7, growing without bound in q). This makes the
literal H2 assertion fail on explicit finite instances, with the
general family (girth >= 10 for all prime powers q) cited from
Lazebnik–Ustimenko–Woldar, not re-proved here.

This is **not** claimed as a new disproof: the July 2026 Erdős Problem
a Day working report and an April 2026 note already gave this
obstruction. The contribution is a self-contained, machine-checked
explicit table. Not a complete solution of the intended problem and
not prize-eligible.

## Prior work declared
- July 2026 working report; April 2026 formulation note (ulam.ai);
  June 2026 partial preprint; Lean formalisation claim located.
- Searches on 2026-12-25 located no Erdős Problem a Day submission and
  no December-2026 Zenodo claim for #584 (dated-search statement).
  Strict "untouched" does not hold.
- OEIS checked 2026-12-25: no OEIS sequence for D(5,q) parameters
  located; no novelty claim rests on OEIS.

## Construction
Points (p0,p1,p3,p4,p5), lines (l0,l1,l3,l4,l5) over F_q (q prime),
adjacent iff l1=p1+p0*l0, l3=p3+p0*l1, l4=p4+l0*p1, l5=p5+l0*p3
(equivalently the D(k,q) equations for k=5 with p1=p2, l1=l2).

## Verification
`python3 verify.py` — rebuilds D(5,q) q=2,3,5 in Python, checks
regularity, components, exact girth, and a negative control (adding a
chord edge creates a cycle <=8 and is detected).
`./d584 7` (C, compile in run.sh) — adjacency symmetry, components,
no cycle <=8 for q=7.
