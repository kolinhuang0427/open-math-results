# Adversarial Audit — `datta-stacs2012.254-planar-odd-cycle`

**Verdict:** `PASS` *(upgraded from Pass-1 `MINOR_NITS` after Pass-2 verification of staged split-folder [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py))*

**Audited Artifacts:**
- Target specification: [TARGET.md](TARGET.md) (split from [parent TARGET.md](../datta-stacs2012.254-planar-cycle-logspace/TARGET.md), which remains open for Questions 1, 3, 4, and 5)
- Staged proof: [PROOF.md](PROOF.md) (diffed against parent draft [notes/draft-q2-proof.md](../datta-stacs2012.254-planar-cycle-logspace/notes/draft-q2-proof.md))
- Staged verification script: [verify.py](verify.py) (diffed against `scratch/probe_datta_q2/verify.py`)
- Primary source: Samir Datta, Arjun Gopalan, Raghav Kulkarni, and Raghunath Tewari, *"Improved Bounds for Bipartite Matching on Surfaces"*, *STACS 2012*, *LIPIcs* Vol. 14, pp. 254–265 (`doi:10.4230/LIPIcs.STACS.2012.254`, full 12-page Schloss Dagstuhl VoR PDF inspected directly).
- Related citing literature inspected directly: Diptarka Chakraborty and Raghunath Tewari, *"Simultaneous Time-Space Upper Bounds for Certain Problems in Planar Graphs"*, *WALCOM 2015*, `arXiv:1502.02135` (full 20-page PDF inspected); Archit Chauhan, Samir Datta, Chetan Gupta, and Vimal Raj Sharma, *MFCS 2024* (`doi:10.4230/LIPIcs.MFCS.2024.43`, inspected); Srijan Chakraborty, Samir Datta, and Kushagra Shandilya, `arXiv:2610.41723` (abstract inspected); plus all `11` OpenAlex citing works of `LIPIcs.STACS.2012.254` (`W2132474868`, `filter=cites:`, `include_xpac=true`) and both OpenAlex citing works of `arXiv:1502.02135` (`W1778534330`).

---

## 1. Executive Summary

The staged proof in [PROOF.md](PROOF.md) showing that directed planar `Odd-Cycle` (and mod-$2$ weighted directed planar multigraph `Odd-Cycle`) lies in $\mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{UL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$ is **mathematically sound**, completely self-contained, honestly calibrated as a short elementary corollary of existing theorems, and settles **Question 2** of Section 6 (*Open Ends*, p. 264) of `LIPIcs.STACS.2012.254`.

Pass 1 (archived in [parent AUDIT-q2.md](../datta-stacs2012.254-planar-cycle-logspace/AUDIT-q2.md)) confirmed Charter eligibility for splitting Q2 into `targets/datta-stacs2012.254-planar-odd-cycle/` and issued `MINOR_NITS` for three concrete items. Pass 2 verified all three fixes in full against the staged files and re-ran [verify.py](verify.py) cleanly (`RC=0`, `ALL_CHECKS_PASSED`), upgrading the verdict to **`PASS`**.

---

## 2. Primary-Source Fidelity, Scope, and Novelty

- **Verbatim statement (`LIPIcs.STACS.2012.254`, p. 264, §6 *Open Ends*):** Verified word-for-word against the Schloss Dagstuhl VoR PDF (p. 11 / printed p. 264): *"Is Odd-Cycle in planar graphs in $\oplus$L?"* (one of five independent open questions; Q1, Q3, Q4, Q5 remain open in the parent folder).
- **Directed definition & prior baseline confirmed by STACS 2012 co-author:** Although `STACS 2012.254` omits a separate definition of `Odd-Cycle` in §§1–5, co-author Raghunath Tewari's follow-up paper with Diptarka Chakraborty (*WALCOM 2015*, `arXiv:1502.02135`, §4.2 pp. 11–14, Observation 1 & Proposition 4.1, and §5.3 p. 18) confirms that the intended problem is directed planar odd-length cycle existence and proves an $O(n^{1/2 + \varepsilon})$-space + polynomial-time upper bound via SCC-bipartiteness and planar-separator BFS $2$-coloring (without obtaining $\mathsf{UL} \cap \mathsf{coUL}$ or $\oplus\mathsf{L}$).
- **Charter scope ruling & calibrated framing:** Q2 is an explicitly posed standalone open problem with a definite answer, genuinely unsettled across all `11/11` OpenAlex citing works of `LIPIcs.STACS.2012.254`, both OpenAlex citing works of `arXiv:1502.02135`, `isitsolved.com`, and 2010–2026 web searches (residual disclosed: `eccc.weizmann.ac.il` reset direct HTTP connections during Pass 1; Datta–Kulkarni TAMC 2014 proceedings body checked via web summary only). Splitting into `datta-stacs2012.254-planar-odd-cycle` is Charter-compliant, with [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md) honestly preserving the calibrated framing that the proof is a short, elementary corollary of SCC-bipartiteness (Chakraborty–Tewari 2015, Observation 1), Reingold ($\mathsf{SL} = \mathsf{L}$, 2008), and Bourke–Tewari–Vinodchandran (2009).

---

## 3. Mathematical Audit Summary

1. **Lemma 1 (SCC Signed Double Cover, §3):** Airtight in both directions for arbitrary $\{0, 1\}$-weighted finite directed multigraphs (allowing self-loops, anti-parallel $2$-cycles, parallel opposite-parity arcs, and disconnected components). Absence of simple odd-weight cycles implies absence of closed directed walks of odd weight by strong induction; the SCC potential $c(u) \in \{0, 1\}$ satisfies $c(u) \oplus c(v) = w(e)$ symmetrically mod $2$, making $\Phi(u, b) = b \oplus c(u)$ constant on every connected component of $H'$ and separating $(u, 0)$ from $(u, 1)$.
2. **Explicit Simple $3$-Regularization $H''_2$ & $\mathsf{L}^{\mathsf{Dir\text{-}Reach}(G)}$ Algorithm (§4 Step 1):** Vertex set $\{0, \dots, N-1\} \times \{0, \dots, M_0 - 1\} \times \{0, 1\}$ ($N = 2n$, $M_0 = \max(3, N)$, size $\le 12n^2$) with explicit port rotation map $\mathrm{Rot}$ is a genuine involution, simple, loopless, $3$-regular, and preserves exact connectivity between $(v_1, 0, 0)$ and $(v_2, 0, 0)$. Reingold's logspace connectivity algorithm relativizes cleanly to the rotation-map oracle using only $O(\log n)$-bit queries to $\mathsf{Dir\text{-}Reach}$ on the original read-only input $G$.
3. **$\mathsf{L}^{\mathsf{UL} \cap \mathsf{coUL}} = \mathsf{UL} \cap \mathsf{coUL} \subseteq \mathsf{UL} \subseteq \mathsf{SPL} \subseteq \oplus\mathsf{L}$ (§4 Steps 2–3):** On-the-fly $O(\log n)$-space simple-digraph deduplication $G \mapsto \underline{G}$ (ignoring weights, skipping self-loops, skipping duplicate $(u, v)$ arcs) satisfies Bourke–Tewari–Vinodchandran's simple loopless directed planar graph hypothesis while preserving planarity and $\mathsf{Dir\text{-}Reach}$ identically. Exact acceptance-count induction on remaining queries $r \ge 0$ guarantees halting on all branches and exact counts $1/0$ for both $\mathsf{UL}$ and $\mathsf{coUL}$; the leaf-splitting and mod-$2$ inclusions to $\mathsf{SPL}$ and $\oplus\mathsf{L}$ are exact.

---

## 4. Independent Clean-Room Checks (Pass 1)

An independent clean-room verifier (`scratch/audit_datta_q2/test_q2_audit.py`, pure integer Held–Karp subset-DP vs. `Rot`-oracle traversal of $H''_2$ with explicit simple-digraph deduplication) passed:
- `4,626 / 4,626` exhaustive unweighted digraphs (all $2^{n^2}$ digraphs for $n \in \{1, 2, 3\}$ plus all $4,096$ loopless digraphs for $n = 4$),
- `400 / 400` random $\{0, 1\}$-weighted multidigraphs ($n \in [2, 10]$) allowing self-loops and parallel opposite-parity arcs,
- `7 / 7` adversarial SCC/orientation/parallel-arc boundary cases.

---

## 5. Pass-2 Verification Addendum (2026-12-31)

- **Diff & full read of [PROOF.md](PROOF.md) (150 lines):** Zero unintended drift; all Pass-1 nits cleanly resolved:
  1. **Nit 1 (`§2`, `§4 Step 2`, `§5`):** Explicitly specifies on-the-fly $O(\log n)$-space deduplication $G \mapsto \underline{G}$ (ignoring weights, skipping self-loops $(u, u)$, and skipping duplicate $(u, v)$ entries at tape position $t$ if an identical pair appeared at $t' < t$) before invoking Bourke–Tewari–Vinodchandran's $U_0, U_1$, consistently propagated across the Theorem, Step 2 induction, and §5 multigraph extension.
  2. **Nit 2 (Disclaimer, `§1`, `§3`, `§5`, `§7`):** Accurately cites Diptarka Chakraborty and Raghunath Tewari (*"Simultaneous Time-Space Upper Bounds for Certain Problems in Planar Graphs"*, *WALCOM 2015*, `arXiv:1502.02135`) with zero fabricated DOIs, crediting Observation 1, Proposition 4.1 ($O(n^{1/2+\varepsilon})$-space + polytime baseline), and §5.3 (`EvenPM` / weight-$0$ arc subdivision), while keeping the calibrated elementary-corollary framing intact.
  3. **Hygiene:** [PROOF.md](PROOF.md) has zero local file-URI links, zero internal IDs or sequence tags, balanced math delimiters (`$$=8`, `$=940`), and resolving relative link `[verify.py](verify.py)`. [TARGET.md](TARGET.md) matches the verbatim `LIPIcs.STACS.2012.254` §6 statement with zero local file-URI links and all relative links resolving.
- **Diff, AST check, & execution of staged [verify.py](verify.py):** Verified diff against `scratch/probe_datta_q2/verify.py`: pure integer sampling (`rng.randint` / `rng.randrange`), built-in `ast_audit_self()` confirming zero float literals/calls, zero complex literals/calls, and zero `ast.Div` nodes, unused `stack` removed, and `signal.alarm(30)` intact. Independent AST scan confirmed `floats=[]`, `divs=[]`, `rng_floats=[]`. Executed `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` with `.venv/bin/python -u -B -W error targets/datta-stacs2012.254-planar-odd-cycle/verify.py`; both exited `RC=0` with verbatim output:
  ```text
  AST_SELF_AUDIT_PASS floats=0 complex=0 div=0
  NAMED_CASES_PASS count=10
  UNWEIGHTED_RANDOM_PASS total=3000 yes=1994 no=1006 mismatches=0
  WEIGHTED_MULTI_RANDOM_PASS total=3000 yes=2053 no=947 mismatches=0
  REG3_TRANSFORM_PASS total=80 deg=3_exact simple_loopless=True conn_exact=True
  ALL_CHECKS_PASSED
  ```
- **Final Verdict:** **`PASS`** — ready for publication/indexing.
