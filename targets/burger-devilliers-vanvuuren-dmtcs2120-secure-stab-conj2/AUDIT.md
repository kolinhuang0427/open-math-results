# Independent Adversarial Audit — Pass 2 (Final)

- **Target:** `targets/burger-devilliers-vanvuuren-dmtcs2120-secure-stab-conj2/`
- **Verdict:** **`PASS`** (`0` blockers, `0` nits)
- **Audited Revisions (Pass 2, SHA-256 prefix-8):**
  - `TARGET.md`: `ef4f1517` (`47` lines, `4,266` bytes; Pass 1 was `e4ae6cad`)
  - `PROOF.md`: `ee4e0e29` (`363` lines, `65,784` bytes; Pass 1 was `f0ecd153`)
  - `verify.py`: `ba279649` (`1,092` lines, `46,632` bytes, `10,049` AST nodes; Pass 1 was `1c018a4e`)
  - Primary compiled VoR PDF (`doi:10.46298/dmtcs.2120`, *Discrete Mathematics & Theoretical Computer Science* 17(1), 2015, pp. 103–122, `20` pages): `5d458d8c` (`5d458d8c8c013d9a1a131966bb32aa716a39787be0837c9d706e942480ab2bdd`, matches `TARGET.md` byte-for-byte)

---

## Executive Summary

The disproof of Burger–de Villiers–van Vuuren (2015) Conjecture 2 via the $13$-vertex counterexample $G = K_{1,3,3,3,3} \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$ **passes independent adversarial audit with `0` blockers and `0` nits**.

All Pass-1 findings (`1` hygiene blocker in `TARGET.md` and `2` nits in `verify.py`) have been cleanly resolved in Pass 2 with zero regressions:
- **Blocker 1 resolved (`TARGET.md` `ef4f1517`):** Body pipeline-status echoes on lines 33, 35, and 47 were replaced with publication-ready prose (`## Resolution`, `Disproof at $n = 13$`, `Not externally peer-reviewed or formalized in a proof assistant.`). The mandatory YAML front-matter keys `status: candidate` and `owner: scout-1` (lines 2–3) are preserved intact and explicitly exempt.
- **Nit 1 resolved (`verify.py` `ba279649`):** `ast_self_audit()` (lines 69–134) now explicitly walks `ast.Call` nodes to verify the exact `signal.alarm(30)` invocation (`type(arg.value) is int`, `value == 30`, no keyword arguments) and asserts `alarm_30` before returning.
- **Nit 2 resolved (`verify.py` `ba279649`):** The unused helper `u14_lb` and its standalone assertion were removed from `suite4_d0_2()` (`0` occurrences remain).
- **Synchronization verified (`PROOF.md` `ee4e0e29`):** Line 338 table row 0 was updated to `10,049 AST nodes` (`+1` byte total delta from Pass 1), matching both `verify.py` stdout and our independent AST count.

---

## Pass-1 Resolution Tracker

| Item | Pass-1 Finding | Pass-2 Verification | Status |
|---|---|---|---|
| Blocker 1 | `TARGET.md` body `candidate` echoes on lines 33, 35, 47 | Cleaned on lines 33, 35, 47; only exempt YAML `status: candidate` (line 2) remains; balanced delimiters (`2` display, `128` inline) | **RESOLVED** |
| Nit 1 | `ast_self_audit()` lacked explicit AST check for `signal.alarm(30)` | Explicit `ast.Call` check and `assert alarm_30` added in `ast_self_audit()` (lines 110–129) | **RESOLVED** |
| Nit 2 | Unused helper `u14_lb` in `suite4_d0_2()` | Removed cleanly (`0` occurrences in `verify.py`); Suite 4 counts unchanged | **RESOLVED** |
| Sync | `PROOF.md` line 338 AST node count | Updated to `10,049 AST nodes`, matching `verify.py` (`ba279649`); zero regressions | **VERIFIED** |

---

## Independent Mathematical Verification (Confirmed Pass 1 & Pass 2)

### 1. Primary-Source Alignment (VoR PDF `5d458d8c`)

Visual inspection of pages 1–4 and 12–15 of the compiled VoR PDF confirms:
- Page 1 footer matches `TARGET.md` line 13 verbatim (`1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`).
- §2–3 (p. 105 / PDF p. 3): Secure dominating set (SDS), secure domination number $\gamma_s(G)$, edge-removal $p$-stability ($C_p(G) = \max \{\gamma_s(G - pe) - \gamma_s(G)\}$, $p$-stable iff $C_p(G) = 0$ and $C_{p+1}(G) > 0$), and $\mathcal{S}_n^p$ (non-isomorphic $p$-stable graphs of order $n \ge 2$) match verbatim.
- §4.2 eq. (2) (p. 114 / PDF p. 12) and §6 item 2 (p. 116 / PDF p. 14): $\Lambda_n$ and Conjecture 2 ($\mathcal{S}_n^{n-2} = \Lambda_n$ for $n \ge 3$ in §4.2, $n \ge 2$ in §6) match verbatim. For $n = 13 \equiv 1 \pmod 3$, $\Lambda_{13} = \{K_{1,12}\}$.

### 2. Baseline Properties of $G = K_{1,3,3,3,3}$

- Vertex partition $\{0\} \cup P_1 \cup P_2 \cup P_3 \cup P_4$ with $|P_i| = 3$ gives $n = 13$, $|E(G)| = 66$, $\delta(G) = 10$, $\Delta(G) = 12$, and $G \not\cong K_{1,12}$, so $G \notin \Lambda_{13}$.
- $\gamma_s(G) = 3$: $\{1, 4, 7\}$ is an SDS; all $\binom{13}{2} = 78$ pairs fail (verified analytically and computationally in Suite 1).
- $C_{12}(G) \ge 1$: Deleting all $12$ edges incident to vertex $0$ leaves $K_1 \sqcup K_{3,3,3,3}$, where all $\binom{13}{3} = 286$ triples fail and $\{0, 1, 4, 7\}$ is a $4$-SDS ($\gamma_s = 4 > 3$).

### 3. Structural Lemmas & Pure-Human Cases (`PROOF.md` §§2–3)

Every proof step in Lemmas 1–5, Corollary 1a, and all pure-human $d_0 = |M_0|$ cases was audited line by line and holds without gaps:
- Lemmas 1–5 & Corollary 1a: Type I triples $\{0, u, v\}$, Corollary 1a(1)–(3) on degree-$1$ vertices in $Q$, Type II triples and clean-pair corollary, Lemmas 3–4 eliminating $\mathrm{dirty} \in \{0, 1, 2\}$ with a clean vertex outside $M_0$ for $d_0 \in \{2, 3, 4\}$, and Lemma 5(a)–(d) forbidden configurations (including the fourth-part dead-vertex obstruction).
- Pure-human cases: $d_0 = 0$; $d_0 = 1$ ($r \in \{0..9\}$, with $r = 8$ and $r = 7$ also exhaustively cross-checked in Suite 1: `72` and `10,836` cases); $d_0 = 2$ profile $(2, 0, 0, 0)$ (double-counting proof forcing $K_{1,3}(x_1) \sqcup K_{1,3}(x_2)$, violating Corollary 1a(2)); $d_0 = 5$ (Subcases 5a and 5b, cross-checked in Suite 5: `3,584` and `7,168` cases); $d_0 = 6$; $d_0 \in \{7..11\}$; and $d_0 = 4, \mathrm{dirty} = 4$ (also cross-checked in Suite 2).

### 4. Exhaustive Computational Core (`PROOF.md` §4 & `verify.py` `ba279649`)

- **Profile completeness:** $25$ profiles for $d_0 = 4$ (Suite 2) $+$ $16$ profiles for $d_0 = 3$ (Suite 3) $+$ $4$ profiles for $d_0 = 2, (1,1,0,0)$ (Suite 4) $= 45$ canonical $S_4 \times S_3^4$ orbits — 100% exhaustive.
- **Symmetry breaking & pruning:** `use_sym_core` (non-decreasing core-neighbor order within each `(part, in_M0)` class of $D_1$, cross-checked disabled on `(1,2,4,5)` dirty=2: `920` degree vectors, `10` graphs, `0` failures), `use_q34_t1_prune` (Corollary 1a(2)–(3) on $Q_3, Q_4 \subseteq Q$ for $M_0 = \{1, 4\}$), and `use_d1_prune` (Lemma 5(d) including the fourth-part dead-vertex check `ml & fx & fy & fz`) are all sound. `assign_core` maintains `sum(rem) == 2 * need`, guaranteeing exact realization of every degree vector `d`, and every leaf graph is certified directly by `is_3sds_exact_13` against the exact SDS definition.
- **Negative controls (Suite 1):** All five controls (isolated `0`; isolated `1` + `{02,03}` vs restoring `03`; $K_{13} - e$ losing $11$ edges to recover $G$; fourth-part dead vertex `10`; undominated `0`) are genuine and non-tautological.

---

## Independent Verification Checklist (Pass 2)

| Check | Method | Result |
|---|---|---|
| Primary VoR PDF verification | Visual (`page_image`) + `page_text` inspection of VoR PDF (`5d458d8c`, pp. 1–4, 12–15) | **PASS** — verbatim definitions, $\Lambda_n$, Conjecture 2, copyright footer |
| Dual-seed execution | `.venv/bin/python -u -B -W error targets/.../verify.py` with `PYTHONHASHSEED=1` and `2` | **PASS** — exit `0` both runs, byte-identical output, `0`-byte stderr, `2.76s` / `2.87s` |
| Suite 1 (base & negative controls) | Independent run (`ba279649`) | **PASS** — `m=66`, `pairs=78/0`, `neg_iso0=286/0`, `neg_iso1_12=286/0`, `neg_k13e_11=OK`, `neg_dead4=OK`, `r8=72`, `r7=10836` |
| Suite 2 ($d_0 = 4$ exhaustive) | Independent run (`ba279649`) | **PASS** — `profiles=25`, `deg_vecs=9631`, `certified_graphs=29`, `nosym_chk=10` |
| Suite 3 ($d_0 = 3$ exhaustive) | Independent run (`ba279649`) | **PASS** — `profiles=16`, `deg_vecs=22338`, `certified_graphs=2220`, `pruned_d1=55531` |
| Suite 4 ($d_0 = 2$ exhaustive) | Independent run (`ba279649`) | **PASS** — `profiles=4`, `deg_vecs=10078`, `certified_graphs=57951`, `pruned_d1=422998` |
| Suite 5 ($d_0 = 5$ cross-check) | Independent run (`ba279649`) | **PASS** — `f4hit=3584`, `f3hit=7168` |
| AST & purity audit | Independent AST scan of `verify.py` (`ba279649`) | **PASS** — `10,049` nodes, imports `['ast', 'signal', 'sys']`, `0` `ImportFrom`, `0` floats, `0` divisions/floor-divisions/powers, `signal.alarm(30)` active and self-audited, `open(__file__)` once, `0` `u14_lb`, `0` `__pycache__` |
| Math delimiters & leak scan | Regex scan on `TARGET.md` (`ef4f1517`), `PROOF.md` (`ee4e0e29`), `verify.py` (`ba279649`) | **PASS** — zero forbidden leaks, balanced inline and display math delimiters across all files, zero body `candidate` echoes in `TARGET.md` (YAML `status: candidate` and `owner: scout-1` exempt) |

---

## Gate 3 Prior-Art Check

Independent citation and literature search for `doi:10.46298/dmtcs.2120` (Burger, de Villiers, van Vuuren 2015) found **zero prior disproofs or counterexamples** to Conjecture 2:
- **Crossref:** `0` indexed citations for `10.46298/dmtcs.2120`.
- **OpenCitations (v2):** `1` citing paper (`10.1016/j.akcej.2018.09.004`, Dettlaff–Lemańska–Topp–Ziemann–Żyliński 2020, *"Certified domination"*, *AKCE International Journal of Graphs and Combinatorics*), unrelated to secure domination edge-removal stability.
- **Web search:** Queries on Burger–de Villiers–van Vuuren Conjecture 2, secure domination $(n-2)$-stability, $\mathcal{S}_n^{n-2} = \Lambda_n$, and $K_{1,3,3,3,3}$ returned no published refutation or mention of this counterexample. (Unindexed theses or unpublished institutional manuscripts remain an unsearchable residual.)

---

## Recommendation for `RESULTS.md` Classification Label

Recommend **`counterexample, verified by exact computation`** (optionally noting its hybrid structure: *"hybrid counterexample: human reduction + exact computation"*).

The disproof exhibits a single explicit $13$-vertex counterexample $K_{1,3,3,3,3} \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$, and although `PROOF.md` settles the baseline properties, Lemmas 1–5, and $d_0 \in \{0, 1, 5..11\} \cup \{2 \text{ profile } (2,0,0,0),\; 4 \text{ with } \mathrm{dirty}=4\}$ purely by hand, establishing $C_{11}(G) = 0$ across the $45$ residual canonical profiles (`60,200` certified graphs and `478,529` pruned partial graphs across Suites 2–4) depends essentially on `verify.py`.
