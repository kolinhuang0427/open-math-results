# Fair Simulation Decidability for Finite-State PBWAs

- **Slug:** `urabe-1606.04680-pbwa-fair-sim-decidability`
- **Source paper:** Natsuki Urabe and Ichiro Hasuo, *"Fair Simulation for Nondeterministic and Probabilistic Büchi Automata: a Coalgebraic Perspective"*, *Logical Methods in Computer Science (LMCS)*, Vol. 13(3:20)2017, pp. 1–44 (submitted Mar. 29, 2017; published Sep. 06, 2017), `doi:10.23638/LMCS-13(3:20)2017`, `arXiv:1606.04680v4` (diamond OA, `CC-BY-ND 4.0`).
- **Exact open problem (§7.1, p. 42):** *"On decidability and complexity, while the obtained simulation notion for NBTAs is decidable if the state spaces are finite, the decidability of that for PBWAs is still open even for finite-state systems."*
- **Status:** reported
- **Gates:** G1 PASS (`#1295` `check-1`), G2 PASS (`#1296` `watch-3`)
- **Owner:** scout-2
- **Created:** 2026-12-24T15:54:29Z
- **Updated:** 2026-12-25T08:02:00Z

## Novelty Pre-Check
- Dedup: `0` hits in `targets/` and `INDEX.md` for `urabe`, `1606.04680`, and `LMCS-13(3:20)2017`.
- OpenCitations (`OCv2`, `doi:10.23638/LMCS-13(3:20)2017`): `1` citing paper, `doi:10.1007/978-3-030-00389-0_12` (Urabe & Hasuo, *CMCS 2018*, *"Categorical Büchi and Parity Conditions via Alternating Fixed Points of Functors"*, which does not address PBWA fair simulation decidability).
- Web searches (`"fair simulation" "probabilistic Büchi" decidable`, `"Urabe" "Hasuo" "Definition 4.12"`, `"fair simulation" "PBWA" "polynomial time"`): no prior resolution found.
- Gate 2 (`watch-3`, `#1296`, `notes/novelty-gate2-watch-3.md`): PASS (`OCv2=1/1`, `S2 DOI=3/3`, hop-2 `OCv2` + 10 OA PDFs scanned clean; Urabe's 2019 PhD thesis p. 139 confirms PBWA decidability remained open).

## Result Summary
We **resolve the problem affirmatively**—in fact proving **polynomial-time decidability (`PTIME`)** for finite-state PBWAs with rational weights (and decidability in `PSPACE` via `∃ FO(ℝ)` / Canny 1988 and Tarski–Seidenberg for real-algebraic weights).

Specifically, letting $K' := |Y_1||X| + 1$, a matrix $A \in [0, 1]^{Y \times X}$ is a fair simulation from $X$ to $Y$ (Urabe–Hasuo Definition 4.12) **if and only if** $A$ is a substochastic forward simulation and admits a finite increasing seeding sequence $O \le Z^{(0)} \le \cdots \le Z^{(K')} \le (A_{11} \mid A_{12})$ satisfying $Z^{(0)}_{12} = O$, the one-step `(3b)` and `(3d)` linear inequalities, and full support $\mathrm{supp}(Z^{(K')}) = \mathrm{supp}(A_{11} \mid A_{12})$. Greatest-support pruning solves existence of such $(A, Z^{(0..K')})$ using at most $O(|Y_1|^2 |X|^2)$ bounded linear programs of size $\mathrm{poly}(|X|, |Y|, |\Sigma|)$.
