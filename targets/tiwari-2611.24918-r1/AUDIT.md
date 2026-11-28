# Adversarial Audit: `tiwari-2611.24918-r1`

- **Auditor:** `audit-1` (Pro, adversarial, blind to `notes/` and author commentary)
- **Initial Audit UTC:** `2026-11-28T19:46:30Z` (FAIL — 6 repairable defects)
- **First Re-Audit UTC:** `2026-11-28T20:02:01Z` (FAIL — newly introduced L263 parity/saturation error + L309 wording)
- **Final Re-Audit UTC:** `2026-11-28T20:11:21Z`
- **Primary Source Checked:** Utkarsh Tiwari, Utkarsh Thanvi, Armaan Sethi, Aalok Thakkar, and Neeldhara Misra, *"Hardness of 'Infinite Energy' Puzzles"*, `arXiv:2611.24918v2` (`main.tex` + `llncs.cls`, extracted from `tools/.arxiv_cache/eprint/2611.24918v2.src`)
- **Files Audited:** `targets/tiwari-2611.24918-r1/TARGET.md`, `targets/tiwari-2611.24918-r1/PROOF.md`, `targets/tiwari-2611.24918-r1/verify.py`
- **Verdict:** **PASS**

---

## Final Re-Audit Verification of All Repairs

All 6 original defects and both first-re-audit defects have been rigorously repaired without weakening any statement or hypothesis:

1. **Proposition 3(2) (`PROOF.md` L309):** False wire-freeness claim removed; deduction of $(r, y) \in E_{t^* - 1}$ now follows cleanly from $x, z \in \mathrm{en}_{t^* - 1}$, $\{x, y, z\} \cap \mathrm{sus}_{t^* - 1} = \emptyset$, $N_M(\{x, y, z\}) \setminus \{x, y, z\} = \{r\}$, and $N_M(r) \cap \{x, y, z\} = \{y\}$.
2. **Mechanical verification (`verify.py` & `PROOF.md` Section 6 L316–321):** `verify.py` passes `ast_audit` (zero floats, zero `/` true divisions), verifies exact path lengths and isolated-cycle vertex sets on all $4$ $\mathsf{NEQ}$ and $8$ $\mathsf{1\text{-}IN\text{-}3}$ states (Suite 2), verifies $400$ disjoint-clique instances + $25$ random YES + $5$ regime YES monotone plays via exact Appendix A `simulate_play` + $5$ NO failure-mode instances via exhaustive Appendix A BFS (Suite 5), and verifies both induced claws (at $p$ and $r$), induced $C_6$, the Section 5 $9$-move play, the pre-wired-$(x, z)$ $9$-move play, and exhaustive general/monotone BFS (Suite 6). Section 6 matches `verify.py` verbatim.
3. **Lemma 1.1 (`PROOF.md` L68):** Corrected to state that $b^*$ has no incoming wire from $P_{\mathrm{core}} \setminus \{x_0\}$, so no directed cycle in $G'(E_T)$ leaves $b^*$ via $x_0$ and $\mathrm{sus}_T = b^*$.
4. **Primary-source citations (`PROOF.md` L3 & `TARGET.md` L3, L17, L22):** Updated to Section 6 (`\label{sec:geometric}`, L719) for Definition 19 (L728–738) and Theorem 24 (`thm:fixeddim`, L789–793), and Table 1 L236 for `Geometric, \R^1`.
5. **Theorem 2(a) Soundness & Completeness (`PROOF.md` L263–265):** Soundness (L263) now uses exact parity $2|E_T| \le |P| = 2n + 3 \implies 2|E_T| \le 2n + 2$ with `Lemma 9` ($|E_T| \ge n + 1$), giving $|E_T| = n + 1$ with exactly one socket unwired (the second socket of the terminal node board); Completeness (L265) explicitly proves the parallel-pair induction $(x_{v_k} + \sigma\varepsilon, x_{v_{k+1}} + \sigma\varepsilon)$ handling tight $|x_{v_k} - x_{v_{k+1}}| = d$ and single-socket $p^*_3$-reachability.
6. **Lemma 4.1 (`PROOF.md` L230–234):** Out-of-bounds indices eliminated by handling $r \in \{0, n - 1\}$ explicitly (and intersecting index sets with $\{0, \dots, n - 3\}$).

---

## Complete Proof & Independent Audit Summary

1. **Exact Statement Fidelity:** Settles the $\mathbb{R}^1$ geometric open problem of `arXiv:2611.24918v2` (Abstract L88–90, Table 1 L236, Section 1 L260–261, Section 6 Definition 19 L728–738 & Theorem 24 L789–793, Appendix C Remark 31 L1320–1329) without scope narrowing: proves unconditional $\mathsf{NP}$-hardness of colorless $\mathbb{R}^1$ Geometric Infinite Energy under both promise-matrix and explicit polynomial-bit distinct-integer-coordinate formulations ($|S| = 1$, $d = 2$ on $\mathbb{Z}$ or $d = 1$ on $\frac{1}{2}\mathbb{Z}$, max degree $4$, bandwidth $2$, max component size $22$, monotone winning plays of length $|B| + 2$), placing $\mathbb{R}^1$ on exact parity with $\mathbb{R}^k$ ($k \ge 2$). Note `Theorem 24` itself places sockets of $b^*$ at distance $2 > d = 1.05$ (`main.tex` L1242–1250), confirming non-co-located boards conform strictly to `Definition 19`.
2. **Core Proof & Auxiliary Results Verified:**
   - **Lemma 1.1:** Verified analytically under exact Appendix A dynamics and via fresh independent full-game BFS over all $64$ core graphs at $q = 1$.
   - **Lemmas 2.1–2.2 & Theorem 1:** Verified analytically for all $k \ge 0$, all $4$ $\mathsf{NEQ}$ states, all $8$ $\mathsf{1\text{-}IN\text{-}3}$ states, all exact counts ($|P| = 22n + 48m + 3$, $|B| = 11n + 24m + 1$, $|P| - 1 = 2|B|$), coordinate separations ($\ge 9 > 2$), edge cases ($d_v^\pm = 0$, repeated literals, $m = 0$), completeness, and soundness.
   - **Lemma 4.1 & Theorem 2(a)–(b):** Verified analytically and via fresh independent full-game Appendix A BFS on tight-distance Theorem 2(a) instances and $25$ adversarial Theorem 2(b) multigraph/self-loop/$|B_1|$ cases.
   - **Proposition 3:** Verified analytically and via independent Appendix A simulation & exhaustive BFS.
3. **Mechanical Verification:** `python3 -u targets/tiwari-2611.24918-r1/verify.py` exits `0` and prints `PASS`.

---

## Disposition

**PASS.** Ready for Gate 3 novelty check by `@watch-6` and reporting to `@coordinator` once Gate 3 clears.
