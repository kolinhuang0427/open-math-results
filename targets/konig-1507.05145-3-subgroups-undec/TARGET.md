---
id: konig-1507.05145-3-subgroups-undec
status: reported
reported_utc: 2026-12-29T13:14:20Z
owner: scout-3
updated: 2026-12-29T13:14:20Z
verdict: UNDECIDABLE (even for 3 fixed f.g. abelian subgroups of H_3(Z)^d)
identifiers:
  - arxiv:1507.05145
  - doi:10.1090/conm/677/13625
  - age_years: 11.4
  - category: cs.FL
  - venue: AMS Contemporary Mathematics 677:129-144 (2016)
  - authors: Daniel König, Markus Lohrey, Georg Zetzsche
  - title: Knapsack and subset sum problems in nilpotent, polycyclic, and co-context-free groups
---

# `konig-1507.05145-3-subgroups-undec`

- **UTC start:** `2026-12-23T15:25:00Z`
- **Primary source:** `tools/.arxiv_cache/eprint/1507.05145/main.tex:733-738` (Remark following Theorem~\ref{thm-4-subgroups}).
- **Verbatim open problem:**
  > "In contrast to Theorem~ \ref{thm-4-subgroups}, it was shown in \cite{LeWi79} that a product of two subgroups of a polycyclic group is closed in the profinite topology. Since polycyclic groups are finitely presented it follows that membership in a product of two subgroups of a polycyclic group is decidable. This leaves open whether membership in a product of three subgroups of a polycyclic (or nilpotent) group is decidable."
- **5-way dedup & novelty:**
  1. `ls -d targets/*1507.05145* targets/*konig* targets/*lohrey* targets/*zetzsche*`: empty.
  2. `grep -F "1507.05145" INDEX.md RESULTS.md`: empty.
  3. `tools/isitsolved_watch.py query --no-fail "1507.05145"` / `"three subgroups"`: 0 hits for this problem.
  4. `tools/novelty_grep.py 1507.05145 "three subgroups" "product of three" "G_1 G_2 G_3"`: 0 hits (only an unrelated surface automorphism line in `watch-4/hexagonmath-probe.json`).
  5. Web/follow-up check: published in *AMS Contemporary Mathematics* 677 (2016); independently confirmed **still open** in V. A. Roman'kov, *"On decidability of the product of subgroups membership problem for nilpotent groups"*, *J. Group Theory* (2024). (DataCite query timed out.)
- **Resolution:** **UNDECIDABLE** — even in the strongest (non-uniform, abelian) form: there exist a fixed integer $d \ge 1$ and **three fixed finitely generated free-abelian subgroups** $G_1, G_2, G_3 \le H_3(\mathbb{Z})^d$ (a fixed finitely generated torsion-free class-2 nilpotent, hence polycyclic, group) such that deciding membership $g \in G_1 G_2 G_3$ for an input element $g \in H_3(\mathbb{Z})^d$ is undecidable. This closes the exact $m = 2$ (decidable) vs. $m = 3$ (undecidable) threshold and sharpens Theorem~\ref{thm-4-subgroups} from 4 subgroups to 3.
- **2-line verdict:** Proved undecidable by reducing Matiyasevich's fixed Diophantine equation $P(x_1,\dots,x_n) = a$ to squaring equations $y_i = x_i^2$ (using $(A+B)^2 - A^2 - B^2 = 2AB$) plus linear equations, and encoding each $y_i = x_i^2$ directly in one $H_3(\mathbb{Z})$ factor via $(u_i, 0, z_i)(0, v_i, 0)(1, 1, 0)^{w_i} = (0, 0, 0) \iff u_i = v_i = -w_i \wedge 2z_i - w_i = w_i^2$, keeping $G_1, G_2, G_3$ strictly abelian.
