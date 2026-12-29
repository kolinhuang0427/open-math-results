# Blind Audit Report — `gutierrez-1011.1172-fc-hpb`

- **Auditor:** `audit-2` (independent blind Pro audit, R1)
- **Verdict:** **PASS (R1)**
- **Verification Label:** `counterexample, verified by exact computation`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/gutierrez-1011.1172-fc-hpb/verify.py`
- **Blindness:** Strictly blind — no files under `targets/gutierrez-1011.1172-fc-hpb/notes/` were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `7ba4cc8448d5d736c5dc77008d00ff36d15700ae0e34f42ba1cfc593757a62d6`
  - `PROOF.md`: `27136fa142a4bc3c1d54d06e86b6f0f222964e0e95b2ea78407c5ae33a7a4b43`
  - `verify.py`: `5b7a95e6ff6a99df5e6aaaa8c8ce51653059cabc5d3bf00bb7a34bf2a15f5795`
- **Primary Source Checked Directly:**
  - Julian Gutierrez, *"Logics and Games for True Concurrency"*, `arXiv:1011.1172v1` (LFCS Technical Report, University of Edinburgh, 4 Nov 2010), downloaded PDF (`54` pp., SHA-256 `ef9208c14ecc1d5f0069434f3510ce1cfd9a433b2b957ff889fe58ce6e6e9185`), verified verbatim pp. 4–7 (Defs. 2.1–2.3, TSI mapping), pp. 14–15 (Def. 2.13 HPB), pp. 17–21 (Defs. 3.1–3.7, 3.11), and pp. 25–32 (Def. 3.16, Conjecture 3.17, Defs. 3.18–3.20, Lemma 3.25, Corollary 3.26, Theorem 3.27, Conjecture 3.30).
- **Gate 3 Advisory:** Gate 2 was conducted by `watch-1`; Gate 3 novelty verification must use a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`) and check any post-2010 follow-ups (incl. Gutierrez's 2011 Edinburgh PhD thesis and *J. Logic Comput.* 2018 `10.1093/logcom/exv032`).

---

## 1. Executive Summary

- **Primary-source fidelity:** All refuted statements match `arXiv:1011.1172v1` verbatim:
  - **Conjecture 3.17 (p. 25):** $\sim_{\mathcal{L}^\otimes_\mu} \equiv \sim_{hpb}$ on free-choice systems without auto-concurrency — **DISPROVED**.
  - **Conjecture 3.30 (p. 32):** $\sim_{\mathbb{L}_\mu} \equiv \sim_{hpb}$ on free-choice systems without auto-concurrency — **DISPROVED**.
  - **Bonus — Lemma 3.25 (p. 30), Corollary 3.26 (p. 31), Theorem 3.27 (p. 31):** $\sim_{\mathcal{L}^c_\mu} \equiv \sim_{hpb}$ on $\Xi$-systems — **DISPROVED** by the same counterexample pair, exposing the exact gap on p. 30 of `1011.1172v1` (where the proof assumes a matching $c$-transition $v'$ must be enabled on the same $b_2$-branch and hence conflict with $v = c_1$ in a confusion triple, whereas $N_2$ supplies $c_2$ on the disjoint branch $b_1$ with empty confusion).
- **Counterexample verification:** Both $N_1$ (11 places, 9 transitions; 22 markings, 33 TSI transitions) and $N_2$ (10 places, 8 transitions; 17 markings, 24 TSI transitions) are finite, ordinary, acyclic, 1-safe, free-choice occurrence nets satisfying Def. 3.19 (free-choice nets), Def. 3.16 (free-choice TSIs), TSI axioms A1–A4 (Def. 2.2), zero auto-concurrency, and empty confusion $\mathrm{cfs} = \emptyset$ (Def. 3.18, hence $\Xi$-systems by Def. 3.20).
- **Exact logical equivalence & HPB separation:**
  - $N_1 \sim_{\mathbb{L}_\mu} N_2$ holds even for **all closed $\mathbb{L}_\mu$ formulas including fixpoints** (stronger than Def. 3.11's fixpoint-free $F_{\mathbb{L}_\mu}$), hence immediately $N_1 \sim_{\mathcal{L}^\otimes_\mu} N_2$ and $N_1 \sim_{\mathcal{L}^c_\mu} N_2$. Every single one of the 22 classes ($64 + 45 = 109$ reachable processes) and every outgoing transition in `PROOF.md` §4's table was parsed and independently verified verbatim by a clean-room checker.
  - $N_1 \not\sim_{hpb} N_2$ is proved both by the 3-move Spoiler strategy ($a_2$ in $N_1$ cannot be matched by $a_1$ via $b_3, d$ nor by $a_2$ via $b_2, c_1$ since $\{a_2, b_2\} \prec_2 c_1$ while $a_2 \parallel c_2$) and by exhaustive HPB game search (verified under index-preserving HPB and even under arbitrary label-preserving poset-isomorphism HPB with or without last-transition synchrony).
- **Defects:** **0 blocking defects** (3 purely cosmetic nits `N1–N3` listed below).

---

## 2. Computational & Clean-Room Verification

### 2.1 Verbatim `verify.py` Execution
Command:
```bash
.venv/bin/python -B -W error -u targets/gutierrez-1011.1172-fc-hpb/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
ALL_CHECKS_PASSED AST_NODES=5880 N1_MARKINGS=22 N1_TRANS=33 N2_MARKINGS=17 N2_TRANS=24 TFL_PROC=64/45 TFL_CLS=22 CLMU_CLS=11 TLMU_CLS=21 HPB_STATES=39
```
Audited `verify.py` line-by-line: pure stdlib (`ast`, `pathlib`, `sys`), zero floats, banned arithmetic/bitwise ops audited by `ast_audit()`, and exact encoding of Defs. 2.1, 2.2 (A1–A4), 2.3, 2.13, 3.1–3.7, 3.16, 3.18, 3.19, 3.20.

### 2.2 Independent Clean-Room Verification (In-Memory Python, Zero Repo Edits)
- Independently constructed $N_1, N_2$, their reachable markings (`22` / `17`), transitions (`33` / `24`), independence relations `par`, and reachable stateless maximal process spaces $\mathfrak{S}_1^{\mathrm{reach}}$ (`64` processes) and $\mathfrak{S}_2^{\mathrm{reach}}$ (`45` processes) directly from `1011.1172v1` Defs. 2.1, 3.1–3.7.
- Parsed all 22 rows (`C_0..C_21`) directly from `PROOF.md` §4's table and verified **100% verbatim exactness**: exact partition of all $64 + 45 = 109$ reachable processes (zero missing, zero extra, zero duplicates), both initial processes in $C_0$, and for every one of the 109 processes the outgoing `(op, target_class)` set matches the table column identically. Also verified that `C_18` consists solely of deadlock states (`X(M) = ∅`) and all other classes have non-empty support, so bisimulation invariance holds identically under either deadlock convention for $\langle \otimes \rangle$.
- Independently solved the HPB game under three variants of Def. 2.13 (index-preserving poset isomorphism, arbitrary label-preserving poset isomorphism with last-transition synchrony, and arbitrary label-preserving poset isomorphism without last-transition synchrony): all three confirm $N_1 \not\sim_{hpb} N_2$.

---

## 3. Minor Non-Blocking Nits (`N1–N3`)

1. **`N1` (`PROOF.md` §4, L93):** Clarify that $\equiv_Z$ partitions the forward-closed reachable process subspace $\mathfrak{S}_1^{\mathrm{reach}} \sqcup \mathfrak{S}_2^{\mathrm{reach}}$ (size $64 + 45 = 109$) rather than the full Cartesian product $\mathfrak{S}_1 \sqcup \mathfrak{S}_2 = (\mathcal{X}_1 \times \mathcal{A}_1) \sqcup (\mathcal{X}_2 \times \mathcal{A}_2)$ (which also contains unreachable pairs $(R, t)$ with $\tau(t) \neq \sigma(R)$); since $\mathfrak{S}^{\mathrm{reach}}$ is forward-closed under all modalities, $\llbracket \varphi \rrbracket_{\mathcal{V}} \cap \mathfrak{S}^{\mathrm{reach}}$ depends only on $\mathcal{V} \cap \mathfrak{S}^{\mathrm{reach}}$, so the induction and finite fixpoint bound $k \le 109$ are completely sound.
2. **`N2` (`PROOF.md` L29):** Cites `Def. 2.5` for event-structure unfolding; in `1011.1172v1`, `Remark 2.5` (p. 7) is image-finiteness, while labelled event structures are `Def. 2.3` (p. 6) and the occurrence-net unfolding [34] is cited on pp. 4 and 27.
3. **`N3` (`verify.py` L98):** Code comment writes `Def. 3.21 / ch3-fcnets` instead of `Def. 3.19` (`PROOF.md` and `TARGET.md` correctly cite `Def. 3.19`).
