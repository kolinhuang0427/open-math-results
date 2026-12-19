# Independent Check Report (`check1b`) — `targets/watson-tr13-124-logspace-indep-exch/`

**Checker:** `check1b` (Flash)  
**Date:** 2026-12-12T06:20Z  
**Verdict:** **PASS** — zero blocking defects, zero mathematical errors (4 minor non-blocking phrasing/cross-reference notes below).

---

## 1. Primary Source Verification (Verbatim against `tools/.eccc_cache/watson_{v011a001,min}.txt`)

- **Open problem (`watson_v011a001.txt` §2.2 p. 6 L262–267 & §7 p. 27 L1385–1386):**
  - §2.2: *"the complexities of deciding full independence and exchangeability remain open."*
  - §7: *"What are the complexities of deciding full independence and exchangeability for logspace samplers?"*
  Matches `TARGET.md` and `PROOF.md` **verbatim**.
- **Logspace sampler model (`watson_min.txt` §1.1 L87–104):** Layered directed graph from unique start vertex, distributions on outgoing edges, Moore vertex labels / Mealy edge labels, silent layers for one-way logspace TMs. Matches Definition 1.1 & Lemma 1.2 **verbatim**.
- **`Fact 2.3` (`watson_v011a001.txt` L165–176):** All `15` languages (`UNIFORM`, `IID`, `FULLY-INDEPENDENT`, `IDENTICALLY-DISTRIBUTED`, `EXCHANGEABLE`, `K-WISE-{UNIFORM,INDEPENDENT,EXCHANGEABLE}`, `2-WISE-UNCORRELATED`, `K-EXISTS-{UNIFORM,INDEPENDENT,IDENTICALLY-DISTRIBUTED,EXCHANGEABLE}`, `2-EXISTS-UNCORRELATED`, `NON-DISCORDANT`), with `min(K, n)` caveat (L175–176), match Theorem 4 **verbatim**.
- **`Lemma 3.1` (`watson_v011a001.txt` L347–362):** The width-6 silent-layer automaton `T_G` in Theorem 4 Part 3 reproduces Watson's Lemma 3.1 sampling algorithm verbatim.

---

## 2. Independent Zero-Float Verification (`notes/check-1-verify.py`)

Written from scratch without reading `verify.py`. Executed with:
```bash
.venv/bin/python -B -W error -u targets/watson-tr13-124-logspace-indep-exch/notes/check-1-verify.py
```
**AST audit:** `CHECK1 AST FLOATS: [] DIVS: []` (zero floats/complex, zero true divisions).

**Output (exit 0):**
- **Check 1 (Canonical + Unequal Silent Layers + Multiedges + Fuzz):** Verified exact equality among literal `#L` cleared-denominator counts (`BranchInt`, `BranchLayerDenom`, `R_i, Q_i, R, D`, `T_1, T_2, T_3, Δ_ind, A_exch, B_exch, Δ_i`), Theorem 3 sequential DP + lex-first witness search (`search_lex_ind`, `search_lex_exch`), and exact `Fraction` `2^{kn}` / `n!` brute force across:
  - `3-bit XOR` (pairwise indep, not fully indep, exchangeable; witness `(0,0,0)`),
  - non-dyadic unreduced biases (`2/6, 4/10, 6/14`),
  - **unequal silent layers (`2, 0, 1` + `2` trailing silent layers) with parallel multiedges** (verifying Remark 3.4(1) exact `D^2` cancellation!),
  - `k = 2, n = 2` exchangeable non-independent urn (`(00,11)` / `(11,00)`, witness `(0,0,0,0)`),
  - `n = 1` edge case, and
  - `80` random fuzz samplers (`k ∈ {1,2}, n ∈ {2,3}`, unreduced non-dyadic rational weights, zero weights, parallel edges).
- **Check 2 (Hardness Reductions, Lemma 6.1, Remark 5.2):**
  - `S_ind` (`k = 1, 2`): out-degree `<= 2`, probs `{1/2, 1}`, exact `indep ⇔ p_1 = p_2`.
  - `S_both` (`k = 1, 2`): identical marginals ALWAYS, `p = 1/2 ⇒ i.i.d.` (uniform for `k = 1`), `p ≠ 1/2 ⇒` neither indep nor exch, matching exact formulas `P[1,1]=(1-p)/2`, `P[1,0,1]=p/4`, `P[0,1,1]=(1-p)/4`, and probs `{1/2, 1}` for `k >= 2`.
  - Width-6 silent-layer `PANOPTIC-STATS` sampler `T_G` (`k = 1, 2`, `n = 2, 3, 4`): `p = 1/2 ⇒ uniform`, `p ≠ 1/2 ⇒ discordant` (every pair neither uncorrelated nor identically distributed).
  - `Lemma 6.1` (`G_∧`, `G_∨`) and `Remark 5.2` exact `Fraction` `(1 - Q)^{-1} R` check on a cyclic rejection sampler (`p = 1/3`).
- **Author's `verify.py`:** Also re-run under `.venv/bin/python -B -W error -u`: `ALL VERIFICATION CHECKS PASSED (ZERO FLOATS, ZERO DIVISIONS)!` (incl. `220` fuzz samplers and `k=4, n=12` `2^48`-outcome stress test; exit 0).

---

## 3. Mathematical Audit — Every Key Detail Verified

- **`Lemma 3.1` & `Prop. 3.2–3.3`:** Cleared-denominator `#L` subroutines avoid iterated integer multiplication in `TC^0`; `T_1, T_2, T_3` and `A_exch, B_exch` match identically (including multiedges via edge-index guessing, `n = 1`, zero-weight edges, and unequal silent layers in `Remark 3.4`).
- **`Theorem 3`:** Bit-length bounds (`D < 2^L`, `T_1, T_2 <= 2 · 2^{(2n+2)L}`, `U, W, Δ_i <= 2^{2L}`), bilinear recurrences `F_t, B_t, H_j^{(a,b)}`, contractions `U, W` (all indices verified: `T^{(i)}_{(u, v'), (v, z')}` and `T^{(i)}_{(u', v), (v', z)}`), and `Δ_ind(p)` / `Δ_i(p)` prefix-fixing search are all exact.
- **`Remark 5.1` & `5.2`:** Width-`w` `S^{ind}`, width-`O(w^3)` `S^{τ_i}`, and `det(I - Q) ∈ GapL` cyclic silent-layer extension are mathematically sound.
- **`Theorem 4`:** `UNIFORM` identity `∑(2^N f̃ - D)^2 = 2^N(2^N ∑ f̃^2 - D^2)`, `IDENTICALLY-DISTRIBUTED`, `K-WISE-*`, `2-WISE-UNCORRELATED`, `K-EXISTS-*`, `NON-DISCORDANT`, strict Moore/Mealy 9-language hardness, and width-6 `PANOPTIC-STATS` are all mathematically sound.

---

## 4. Minor Non-Blocking Phrasing / Cross-Reference Notes

1. **Theorem 1 L45 parenthetical:** Clarify that the *"identically uniform marginals"* variant uses edge probabilities in `{1/4, 1/2, 1}` (Prop. 4.3 `k = 1` / Thm. 4 Part 2 `k >= 2`), whereas `S_ind` (Prop. 4.2) uses `{1/2, 1}` with non-uniform `D_2 = 0^k`, and `S_both` (`k >= 2`) uses `{1/2, 1}` with identically distributed non-uniform marginals `(Ber(1/2), 0^{k-1})`.
2. **Lemma 4.1 L190 phrasing:** Replace *"distinct accepting paths diverge before halting, their extensions are disjoint"* with *"distinct accepting computation paths produce distinct walks in `G_j` reaching `t_j`, each of probability `2^{-m}`"* (and note dead-end `0`-successor non-halting configs map to two edges to `c_rej`).
3. **Cross-reference & phrasing nits (`PROOF.md` L36):** `"Remark 3.3"` should be `"Remark 3.4"`; `"probability-1 self-loops"` means copy edges `(v, t) -> (v, t+1)` across layers of the layered DAG.
4. **`2-WISE-UNCORRELATED` (`PROOF.md` §6 Part 1):** `2^{k-r}` / `2^{2k-r-s}` can be generated directly by `k - r` (resp. `2k - r - s`) consecutive 2-way nondeterministic choices in `O(log k)` bits (no `BranchInt` needed).
