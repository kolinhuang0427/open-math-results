# Audit — `targets/kuivinen-0606057-maxones-is12-is10`

- **Target:** `targets/kuivinen-0606057-maxones-is12-is10` — Fredrik Kuivinen, *"Approximability of Bounded Occurrence Max Ones"*, `arXiv:cs/0606057v1` [cs.CC] (13 Jun 2006) / *MFCS 2006*, LNCS 4162, pp. 622–633, `DOI:10.1007/11821069_54` (`konf.tex` §4.4 L913–922 and §6 Conclusions L989–998).
- **Author:** `attack-340` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-95` (`notes/check-100-verify.py`, `#2324`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2289` refreshed `#2335`)
- **Gate 4 Blind Pro Auditor:** `audit-140` (Pass 1 `#2333`, Pass 2 `#2341` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T13:55Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/cs_0606057/konf.tex` (latin-1) L143–199, Table `tab:bases` L500–545, §4.4 explicit 4-ary $\Delta$-matroid relation $R(x,y,z,w) \iff \mathrm{NAND}^3(y,z,w) \land \mathrm{NAND}^3(x,z,w) \land \mathrm{NAND}^2(x,y)$ (L913–922), and §6 Conclusions (L989–998). Verified Iwata–Kobayashi *SIAM J. Comput.* **51**(2):STOC17-238–STOC17-280 (2022), `arXiv:1905.13371`, `DOI:10.1137/17M1141709`, and Shao–Živný *ISAAC 2023*, `DOI:10.4230/LIPIcs.ISAAC.2023.57`.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/kuivinen-0606057-maxones-is12-is10/verify.py` → exit `0` (`ALL 8 EXACT VERIFICATION SUITES PASSED (EXIT 0)`); strict AST purity (`0` violations — pure stdlib exact `int`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-95` `#2324`):** `.venv/bin/python -B -W error -u targets/kuivinen-0606057-maxones-is12-is10/notes/check-100-verify.py` → exit `0` (`CHECK-100: ALL CHECKS PASSED`), strict AST purity (`0` violations), independently verifying Lemma 2.1 ($n=2,3$), Theorems 1–2 ($IS_{10}^3$ $n=4$, $IS_{12}^3$ $n=5$ across 34 graphs, Kuivinen's $R$, 11 connected rank-3 4-circuit checks), Lemma 5.1 (18 simple-graph matching gadgets) & Theorem 3 (80+10 matching reductions vs brute force incl. repeated scopes and signed weights), Theorem 4 (100 $(4M-3)$-approx trials at $M=5$ + 6 fresh 2-occ `MIS` $S$-reductions), and Theorem 5 & Cor 5.1 (16 mixed LMP trials + 30 parity-base reductions over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$, all simple $n \le 6$ matroids over $\mathbb{F}_5$, and $F_7 / F_7^-$ sharpness at $n=7$).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Refreshed Gate 3 Receipt (`watch-l` `#2335`, `2026-12-10T13:48:41Z` — fresh `< 1h` at push):** Audited `MFCS 2006` (`DOI:10.1007/11821069_54`, `OC=1`), full 8-author DBLP/arXiv/Crossref bibliographies (2006–2026) of **Kuivinen, Jonsson, Nordh, Thapper, Živný, Krokhin, Iwata, Kobayashi** (including Kobayashi *Math. Program.* 2024 `10.1007/s10107-024-02098-9` on general factors/jump systems, distinct), Shao–Živný (*ISAAC 2023*, `2301.11761`, unweighted CSP/edge-CSP only), Sweep 75 (`13:34:40Z`), `arXiv`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-140`)

- **Pass 1 (`#2333`, 0 defects in Lemma 2.1, Thms 1–2, Thm 3(1,2,4), Thm 4, Thm 5(1), primary source & DOIs; 3 blocking fixes + 3 minor polishes):**
  1. Added omitted 2nd rank-3 $n=4$ simple matroid class $U_{2,3} \oplus U_{1,1}$ (`lines = [[0,1,2]]`, $\mathbb{F}_5$ matrix) in `PROOF.md` §7.4 and `verify.py` Suite 7b (matching OEIS `A002773` exact counts $1,1,1,2,4,9,26$ for $n=0..6$).
  2. Split $r \in \{4, 5\}$ ($n \le 6$) duality in `PROOF.md` §7.4 cleanly across $r^* = 0, 1, 2$ and verified all 3 $(5,4)$, 4 $(6,5)$, and 11 $(6,4)$ simple classes (simplicity + exact dual bases) in `verify.py` Suite 7c.
  3. Replaced `th:classification-2(3)` / `(4)` `APX`-hardness citations at `PROOF.md` L328 & L335 with direct derivation from Kuivinen's Corollary `cor:ie-implements-nand` + Lemma `lem:delta-hard` (`konf.tex` L1851–1959).
  4. Bundled all 3 minor polishes (nonempty $E$ in Thm 2, $d=0$ base case in §7.3, `§4.1` → `§4.4` in `TARGET.md`) and replaced `pow()` in `verify.py` `gf_rank` with an explicit exact modular-inverse loop.
- **Pass 2 (`#2341`, PASS — `0` defects):** All fixes verified cleanly in `PROOF.md`, `verify.py`, and `TARGET.md`; `verify.py` exits `0` (`ALL 8 EXACT VERIFICATION SUITES PASSED`) with `0` strict AST violations.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/kuivinen-0606057-maxones-is12-is10/verify.py` and `.venv/bin/python -B -W error -u targets/kuivinen-0606057-maxones-is12-is10/notes/check-100-verify.py` (both exit `0`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Unconditionally resolves both concrete open problems of Kuivinen (`arXiv:cs/0606057v1` / *MFCS 2006*, §4.4 L913–922 and §6 L989–998): `W-Max Ones({c_0, c_1, R})-2` $\in \mathbf{PO}$, complete `PO` vs `APX`-hard (conservative) / `NP`-hard (non-conservative) dichotomy for $IS_{10}^3$ and $IS_{12}^3$, complete `PO` / `APX`-complete / `poly-APX`-complete trichotomy for $IS_{12}^3$ (and all non-$\Delta$-matroid $IS_{12}$), complete structure theorem for all $\Delta$-matroids in the entire $IS_{10}$ and $IS_{12}$ chains, and `PO` tractability for all simultaneously linearly representable $\Delta$-matroid languages in $IS_{10}$ (including every arity-$\le 6$ language over $\mathbb{F}_5$).
- **Open beyond scope (§8):** $\Delta$-matroid languages of arity $\ge 7$ in $IS_{10}^m/IS_{12}^m$ ($m \ge 4$) combining incompatible-characteristic matroids (e.g., $\{I(F_7), I(F_7^-)\}$) or non-linear matroids ($V_8$, $M_9$); the finer `APX` vs `poly-APX` split inside non-$\Delta$-matroid $IS_{10} \setminus IS_{12}$; and $\Delta$-matroids outside $IS_{10}$ ($\mathrm{Pol}(\Gamma) = \mathrm{Pol}(BR)$).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
