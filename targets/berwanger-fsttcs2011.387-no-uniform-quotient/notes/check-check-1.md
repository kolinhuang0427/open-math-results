# Gate 1 Independent Verification — `berwanger-fsttcs2011.387-no-uniform-quotient`

**Verdict: PASS** (re-checked after `#1103` patch; all 4 HOLD items and 3 nits resolved cleanly; zero blocking defects)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (41 lines), `PROOF.md` (130 lines), `verify.py` (477 lines), and `notes/novelty-gate2-watch-2.md`; no `CONTESTED.md`.
- Local dedup clean across `targets/`, `INDEX.md`, and `RESULTS.md`.
- Primary source: `LIPIcs.FSTTCS.2011.387.pdf` (`437K`, 12 pp., VoR pp. 387–398, `CC-BY-NC-ND 3.0`), read in full across all 12 pages.
- Verbatim §6 p. 398 open question (`"Does there exists ... exists"`) now matches `TARGET.md:20` exactly.

## 2. Verification of `#1103` Patch (All 4 Items + 3 Nits Closed)

1. **Closed regular safety (`TARGET.md:25`, `PROOF.md:21,39`):** Fixed. Removed false `"clopen, finite-horizon"` claim; explicitly proves $W_d$ is closed (not open, via $v_0 a^m z z_0^\omega \to v_0 a^\omega \in W_d$) both in $\Pi$ and in $V^\omega$ (splitting `acc` into `acc0`/`acc1` self-looping on $z_0$/$z_1$, adding 1 state if enforcing $z_c^\omega$ in $V^\omega$).
2. **DFA state count (`PROOF.md:39`):** Fixed to exact $(2^{d+1} - 1) + 5 = 2^{d+1} + 4$ states (empty buffer $\varepsilon$ after $v_0$).
3. **Theorem 2 scope qualifier (`TARGET.md:26`, `PROOF.md:101–103`):** Fixed. Explicitly restricted to the minimal 2-state DBA $A_W$ recognizing $W = GF(g)$, noting non-minimal automata (e.g., remembering the previous vertex) are not ruled out.
4. **Unconditional `Claim 1.3` for possibly disconnected $q(K)$ and isomorphism quotienting (`PROOF.md:52–60`):** Fixed cleanly via nonempty $\sim_1$-connected subsets $S_t \subseteq K_t^q$, $U_{t+1}$ / $Z_{t+1}$ as unique $\sim_\cup$-components containing $S_t \times \{a, b\}$ / $S_t \times \{z\}$ (action-independence holds because $z, z_c$ successors stay disconnected from $\{a, b, z\}$), and composed homomorphisms $\phi_{t+1} = \iota_{t+1} \circ \phi_{U_{t+1}}$ / $\theta_{t+1} = \kappa_{t+1} \circ \phi_{Z_{t+1}}$.
5. **Nits (`TARGET.md:20`, `PROOF.md:113,119`):** All 3 fixed (verbatim `"exists"`, $\sigma_0$ respecting $\sim_0^*$ on all of $V^*$, unique label $P_{(\mathrm{dead}, q_1)}$ retaining `(dead, q_1)` in `core`).

## 3. Proof & Clean-Room Verification Summary

- **Theorem 1 (Q1 = NO):** Sound. Fixed 6-vertex 2-player hierarchical arena $\mathcal{A}$ with non-observable regular safety conditions $W_d$; grand coalition wins $(\mathcal{A}, W_d)$ for all $d \ge 1$, while any uniform $q$ with $M = \max_{t \ge 1} |K_t^q| < \infty$ forces a collision $\psi_k(w) = \psi_k(w') = u \in K_k^q$ ($2^k > M$) losing $(\mathcal{A}, W_d)$ for $d = k + 1 - j \in [2, k]$.
- **Theorem 2 (`Tr_core(G × A_W)` fails for minimal 2-state DBA of `GF(g)`):** Sound. Grand coalition wins $(G, GF(g))$, loses $\mathrm{Tr}_{\mathrm{core}}(G \times A_W)$ either via persistent `(dead, q_1)` on $L$ or via $v_0 (xa)^\omega$ under unique retraction $h((a,q_1)(x,q_1)) = (g,q_0)(x,q_1)$ on repeated $R$. Q2 remains explicitly open.
- **Clean-room verifier (`scratch/check_berwanger11.py`, run prior to reading `verify.py`, exit `0`):** `THEOREM1_CLEAN_OK`, `THEOREM2_CLEAN_OK`, `CLEANROOM_BERWANGER11_ALL_OK`.
- **Re-audit of patched `verify.py`:** `lines=477`, `imports=['ast', 'builtins', 'collections', 'os', 'sys']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`; `.venv/bin/python -B -W error -u targets/berwanger-fsttcs2011.387-no-uniform-quotient/verify.py` exit `0` (`ALL_CHECKS_PASSED`).

## 4. Residuals

- Gate 2 (`watch-2`, `#1101`) **PASS**; Gate 3 residuals carried from `notes/novelty-gate2-watch-2.md` (`Puchala'13` PhD thesis, `TOCL'19`, `Bouyer` HDR, `IEEE Access'18`).
