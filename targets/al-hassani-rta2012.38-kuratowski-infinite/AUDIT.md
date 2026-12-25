# Adversarial Audit Report: `al-hassani-rta2012.38-kuratowski-infinite`

**Verdict: `PASS` (Pass-2 Re-Audit)**

**Summary:** Both Pass-1 exposition defects in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/al-hassani-rta2012.38-kuratowski-infinite/PROOF.md) (and the optional `vor_url` / `journal_extension` polish in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/al-hassani-rta2012.38-kuratowski-infinite/TARGET.md)) have been cleanly and rigorously resolved. The three shift-invariant $\mathbb{Z}$-indexed poset models $P_2$ (`{2}`: $c- = -i$), $P_3$ (`{3}`: $i- = -c$), and $P_4$ (`{4}`: $c-- = --c$) — proving $|S/{\equiv}| = \infty$ for all three open variants in *RTA 2012* (*LIPIcs* **15**:38–52, §6 p. 50 Table 1; no journal extension found; confirmed still open in Mahesar's 2014 PhD thesis) via pairwise distinct powers $(--ci)^r, (--ic)^r, (--ici)^r$ — are mathematically airtight and independently verified by both [verify.py](file:///Users/kolin/Documents/open-math/targets/al-hassani-rta2012.38-kuratowski-infinite/verify.py) (364 lines, 0 AST violations, exit `0`) and a clean-room zero-shared-code checker (`/tmp/independent_al_hassani_audit.py`, exit `0`). Ready for independent Gate 3 novelty audit (`watch-2`).

---

## 1. Primary-Source VoR Verification

Checked directly across all 15 pages of the compiled *RTA 2012* *LIPIcs* VoR PDF (`/tmp/al_hassani_rta2012.pdf`, *LIPIcs* **15**:38–52, 2012):

- **Bibliographic & License Check:**
  - Title: *A Term Rewriting System for Kuratowski's Closure-Complement Problem*
  - Authors: Osama Al-Hassani, Quratul-ain Mahesar, Claudio Sacerdoti Coen, and Volker Sorge
  - Venue: *23rd International Conference on Rewriting Techniques and Applications (RTA 2012)*, *LIPIcs* **15**:38–52, 2012 (`doi:10.4230/LIPIcs.RTA.2012.38`, `vor_url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2012.38`).
  - License (p. 38 / PDF p. 1): `© Osama Al-Hassani, Quratul-ain Mahesar, Claudio Sacerdoti Coen, and Volker Sorge; licensed under Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`, pure OA).
  - **Follow-up / Journal Extension Check:** Although §7 (p. 51) mentions a planned future journal publication, web searches found no subsequent journal extension by Al-Hassani et al., and Quratul-ain Mahesar's 2014 University of Birmingham PhD thesis (`etheses.bham.ac.uk/id/eprint/5023/`) explicitly confirms the open status verbatim (*"Also, formal proofs for the generalized case with additional axiom 2 or 3 or 4 only given in Chapter 11 are still outstanding and further investigation is need for these cases."*).
- **Exact Axioms & Definitions Verified Verbatim:**
  - **Figure 1 (p. 39 / PDF p. 2):** All 14 inference rules match `TARGET.md` and `PROOF.md` verbatim.
  - **Definition 1 (p. 40), Definition 2 (pp. 40–41), & §2 p. 42:** Confirms the problem is the pure axiomatic poset-with-operators problem (right-to-left word composition confirmed by Figure 3 p. 44, p. 42 $i \circ w$, and §6 p. 49).
  - **Figure 5 (p. 47):** Optional axioms 1–5 (`-- = \epsilon`, `c- = -i`, `i- = -c`, `c-- = --c`, `c = -i-`) and variant lattice match verbatim.
  - **Exact Open Statement (§6, p. 50, Table 1):** Matches `TARGET.md` verbatim (including Table 1's observed infinite subgraphs $(--ci)^*$, $(--ic)^*$, $(--ici)^*$ and Table 2's prose discrepancy).
- **Hygiene:** `0` hygiene hits across `TARGET.md`, `PROOF.md`, and `verify.py`; bare `status: candidate` preserved in `TARGET.md` YAML frontmatter.

---

## 2. Pass-2 Resolution of Pass-1 Defects & Mathematical Verification

1. **Lemma 2(2)–(3) (`PROOF.md` L28–45) — RESOLVED:** Explicitly fixes $i, c$ on $\{\bot, \top\}$ and swaps $-$ on $\{\bot, \top\}$, adds the exact target-set clauses ($f(T_+ \times \{0\}) \subseteq (T_+ \times \mathbb{Z}) \cup \{\bot, \top\}$, $f(N_0) \in (\{N\} \times \mathbb{Z}) \cup \{\bot, \top\}$ for $f \in \{i, c\}$; $-(T_+ \times \{0\}) \subseteq (\{N\} \times \mathbb{Z}) \cup \{\bot, \top\}$, $-(N_0) \in (T_+ \times \mathbb{Z}) \cup \{\bot, \top\}$ for $-$), and proves necessity via $t_{1,0} \le t_{1,1}$ and $N_1 \le N_0$ — making both parts exact equivalences (`iff`).
2. **Models 1–3 Antimonotonicity Checks (`PROOF.md` L84–97, L136–142, L178–179) — RESOLVED:** All four false `$N_{-1} \le N_0$` expressions replaced with exact shifted inequalities $-(t_{2, k_2}) \le -(t_{1, k_1})$ and tight-pair checks ($N_0 \le N_0$ at $k_1 = 0, k_2 = 1$), with consistent `<=` notation across all pairs.
3. **`TARGET.md` Polish — RESOLVED:** Added explicit Dagstuhl `vor_url` and `journal_extension` note while preserving bare `status: candidate`.
4. **Core Models $P_2, P_3, P_4$ (100% Verified):** Independently checked from scratch in `/tmp/independent_al_hassani_audit.py` across all triples of the $k \in [-4, 4]$ window (`103,823` triples for $P_2, P_4$; `54,872` for $P_3$), all Figure 1 axioms + Galois pseudocomplement law + optional axioms 1–5 separation + cited failure witnesses + shift-automorphism commutation + universal $\mathbb{Z}$ binary monotonicity/antimonotonicity + strict ascending chains $B_0 < B_1 < \cdots < B_{50}$.

---

## 3. Pass-2 Verification Runs

### 3.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/al-hassani-rta2012.38-kuratowski-infinite/verify.py
MODEL P2 (variant {2}, word=nnci) OK: finite_D_pairs=11 window=67 chain=11 sep_witnesses=[(1, ('A', 0)), (3, ('A', 0)), (4, ('A', 0)), (5, ('A', 0))]
MODEL P3 (variant {3}, word=nnic) OK: finite_D_pairs=7 window=54 chain=11 sep_witnesses=[(1, ('U', 0)), (2, ('U', 0)), (4, ('B', 0)), (5, ('B', 0))]
MODEL P4 (variant {4}, word=nnici) OK: finite_D_pairs=10 window=67 chain=11 sep_witnesses=[(1, ('A', 0)), (2, ('U', 0)), (3, ('N', 0)), (5, ('A', 0))]
REMARK_MONO_OK p2_window=37 p4_window=37
AST_CLEAN lines=364
ALL_CHECKS_PASSED
```
(Exit code `0`, `viols = []`, 364 lines.)

### 3.2. Independent Zero-Shared-Code Audit (`/tmp/independent_al_hassani_audit.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/independent_al_hassani_audit.py
CHECK 1 [AST]: viols = [] lines = 364
CHECK 2 [Hygiene]:
CHECK 3 [P2]: ALL PASS (n_window=47, triples=103823, chain_len=51, shift-auto=OK)
CHECK 3 [P3]: ALL PASS (n_window=38, triples=54872, chain_len=51, shift-auto=OK)
CHECK 3 [P4]: ALL PASS (n_window=47, triples=103823, chain_len=51, shift-auto=OK)
CHECK 4 [PROOF.md cited failure witnesses]: ALL EXACT
CHECK 5 [P2 universal Z binary]: ALL PASS
CHECK 5 [P3 universal Z binary]: ALL PASS
CHECK 5 [P4 universal Z binary]: ALL PASS
```
(Exit code `0`.)
