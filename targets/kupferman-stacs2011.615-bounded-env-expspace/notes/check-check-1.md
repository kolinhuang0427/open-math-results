# Gate 1 Independent Verification — `kupferman-stacs2011.615-bounded-env-expspace`

**Verdict: PASS** (zero blocking defects; 3 non-blocking factual/presentation/edge-case nits noted below)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (57 lines), `PROOF.md` (165 lines), `verify.py` (1053 lines, 38,819 B); no `CONTESTED.md`.
- Local dedup clean across `targets/`, `INDEX.md`, and `RESULTS.md` (`NO_LOCAL_DEDUP_HITS`).
- Primary source: `LIPIcs.STACS.2011.615.pdf` (`448K`, 12 pp., VoR pp. 615–626, `doi:10.4230/LIPIcs.STACS.2011.615`, CC-BY-NC-ND 3.0), downloaded to verifier scratch and read across §2–§5 (pp. 618–626, PDF pp. 4–12) plus visual inspection of PDF p. 9 (numbered p. 623).
- Verbatim open question (Section 5, p. 624, PDF p. 10) matches `TARGET.md` and `PROOF.md`:
  `OPEN QUESTION: Is deciding s_real_{Σ_I,Σ_O,b}(A, ∞, k) 2EXPTIME-hard?`
- Semantics for `b = 1` and `b = 2` (pp. 618–619, 621), explicit DBW (and DPW remark on p. 621), unary `k` (consistent with Theorem 10 p. 622 and Theorem 12's `2EXPTIME` bound p. 623–624), and alphabet swap in §5 Theorem 12 all verified.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (canonical `k`-state Moore universe $\mathcal{T}_k$):** Sound. Every `<= k`-state nonempty Moore `Σ_O/Σ_I`-transducer embeds into `[k]` with start state `1` by padding unused states arbitrarily (unreachable from `1`). Exact count $M_k = |\Sigma_I|^k \cdot k^{k|\Sigma_O|}$. Mixed-radix bijection and digit extraction are exact; Mealy remark $(k|\Sigma_I|)^{k|\Sigma_O|}$ is also exact.
- **Lemma 2 (disjoint partition):** Sound for both `b = 1` and `b = 2`. Determinism of each $T' \in \mathcal{T}_k$ and uniqueness of $T'$ in $B$ ensure $(T', s) \mapsto (T', \eta_{T'}(s, o))$ injects $B$ onto $\bigsqcup_{i \in \mathrm{Obs}_1(B, o)} B_{o, i}$, so $\sum |B_{o, i}| = |B|$, $\mathrm{Obs}_1(B, o) \neq \emptyset$, and strict splits satisfy $1 \le |B_{o, i}| \le |B| - 1$. Same for $B_i^{\mathrm{pre}}$ and $\mathrm{adv}(B_i^{\mathrm{pre}}, o)$ under `b = 2`.
- **Theorem 1 (`b = 1`) and Theorem 1' (`b = 2`):** Sound.
  - `(=>)`: tracing a winning finite-state strategy $f$ from $(q, B)$ either never splits (infinite non-splitting play over $\le L = |Q|(k+1)^{M_k}$ belief positions hits some $(q^*, B^*)$ with $q^* \in F$ infinitely often; taking the first visit and next return gives a Case 1 lasso) or has a first strict split at step $t \ge 0$, where shifted finite-state strategies $f_i$ witness $\mathrm{Win}_1$ / $\mathrm{Win}_2$ on every strictly smaller child belief.
  - `(<=)`: Case 1 builds a finite lasso transducer ignoring inputs; Case 2 builds the disjoint union of finite-state child transducers $T_i$ after a finite prefix.
- **Algorithm `Solve_1` / `Solve_2`, termination, and space:** Sound.
  - Re-rooting any accepting lasso at $(q^*, B^*)$ with $q^* \in F$ yields a simple prefix of length $\le L - 1$ and a simple cycle of length $1 \le \ell \le L$, so both step counters are strictly bounded by $L = |Q|(k+1)^{M_k}$ (stored in binary in $\lceil \log_2 |Q| \rceil + M_k \lceil \log_2(k+1) \rceil + 1$ bits).
  - Sequential recursion over $i \in \Sigma_I$ discards each child frame before the next, keeping stack depth $\le M_k - 1$ ($\le M_k$ live frames).
  - Total nondeterministic space $S(\mathcal{A}, k) = O(M_k^2 \log(k+1) + M_k(\log |Q| + \log |\Sigma_I| + \log |\Sigma_O|))$, space-constructible since $M_k$ is computed in binary in $O(\log M_k + \log(k|\Sigma_O|))$ bits.
  - With $N = |\mathcal{A}| + k$ and $|Q|, |\Sigma_I|, |\Sigma_O|, k \le N$, $M_k \le 2^{O(N^2 \log N)}$, so Savitch gives $\mathbf{DSPACE}(S(\mathcal{A}, k)^2) \subseteq \mathbf{DSPACE}(2^{O(N^2 \log N)}) \subseteq \mathbf{EXPSPACE}$ (for both fixed and variable alphabets with unary `k`).
  - **DPW extension remark (`PROOF.md:145`):** Sound. Re-rooting an accepting cycle at a node achieving its minimum even priority `p(q^*)` and shortcutting repeated belief positions preserves `min_prio == p(q^*)` (even) with simple prefix $\le L - 1$ and simple cycle $1 \le \ell \le L$.
  - **Corollary (`EXPSPACE` vs `2EXPTIME`):** Sound (`DSPACE(2^{poly(n)}) ⊆ ASPACE(2^{poly(n)}) = 2EXPTIME`, so `2EXPTIME`-hardness implies `EXPSPACE = 2EXPTIME`).

## 3. Clean-Room Zero-Float Verification

Wrote and ran independent verifier `scratch/check_kupf11.py` **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`):
- `LEMMA1_OK`: mixed-radix bijection across 9 `(k, |Σ_I|, |Σ_O|)` configs + spot-check `(3, 2, 2)` (`M_3 = 5832`) + every `1`- and `2`-state transducer (arbitrary start state) realized in `T_2`.
- `LEMMA2_OK`: random partition/uniqueness/strict-decrease invariants for `b = 1` and `b = 2`.
- `RANDOM_DBW_EQ_OK {'b1_win': 82, 'b1_lose': 48, 'b2_win': 83, 'b2_lose': 47}`: 100% agreement between Theorem 1 / 1' solver and independent full reachable belief-game Büchi fixpoint (`νY. μX. (F ∩ CPre(Y)) ∪ CPre(X)`) across `(1,2,2)`, `(1,2,3)`, `(2,2,1)`, `(2,1,2)`, `(2,3,1)`, and `(2,2,2)` (`M_2 = 64`), with every winning strategy extracted as an explicit Moore transducer (incl. dummy start + `u_i` construction for `b = 2`) and simulated against every `T' ∈ T_k`.
- `CRAFTED_EDGE_CASES_OK`: Example 5 (`w_real` true, `s_real` false for `b = 1, k = 1`), lasso with `q_0, q^{t_1} ∉ F`, self-loop `q_0 ∈ F` (`b = 1, 2`), `b = 2` `t = 0` immediate split, and `b = 2` `t ≥ 1` prefix split.
- `DPW_EQ_OK wins=38 loses=17`: 100% agreement between DPW Theorem 1 solver and Zielonka parity solver across 55 random 3-priority DPWs.
- `SPACE_BOUNDS_INT_OK`: exact integer checks of `|Q|((k+1)^{M_k}-1) < L`, `M_k.bit_length()`, and STACS 2011 Lemma 11 count `k |Σ_O|^k k^{k|Σ_I|}`.
- `CLEANROOM_KUPF11_ALL_OK`.

## 4. Audit of Finder's `verify.py`

- AST check: `lines=1053`, `imports=['ast', 'builtins', 'collections', 'itertools', 'random']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
- Executed `.venv/bin/python -B -W error -u targets/kupferman-stacs2011.615-bounded-env-expspace/verify.py` (exit `0`):
  `LEMMA1_CANONICAL_OK`, `NAMED_INSTANCES_OK ex5_b1=F ex5_b2=F delayed_k1=T delayed_k2=F qbf=T/F b1_vs_b2=F/T k2_depth=2`, `RANDOM_EXACT_OK b1_yes=33/40 b2_yes=33/40 k2_yes=3/10 n3_yes=12/25 depth2_seen=0 max_depth=2 max_reach=9`, `AST_CLEAN_OK`, `ALL_CHECKS_PASSED`.
- Read in full (lines 1–1053); logic matches `PROOF.md`.

## 5. Non-Blocking Nits

1. **Factual nit (`PROOF.md:38`):** States that Lemma 11 on p. 623 writes `k^{|Σ_O| k} k^{k|Σ_I|}` instead of `|Σ_O|^k k^{k|Σ_I|}`. Visual inspection of `LIPIcs.STACS.2011.615.pdf` p. 9 (p. 623) shows the paper actually prints `k |Σ_O|^k k^{k|Σ_I|}` (the leading `k` chooses the start state; `pdftotext` dropped the superscript `k` after `|Σ_O|`). Does not affect Lemma 1 or any downstream proof step.
2. **Draft-note nit (`PROOF.md:99`):** Contains a leftover `Wait: also handle the root initial state...` remark and mixes index `t` with the dummy initial state. Numbering the dummy start state as `0`, prefix states `1..t` outputting `o_0..o_{t-1}`, and transitioning from state `t` on `i ∈ Obs_2(B^{(t)})` to `u_i` (`L_T(u_i) = o_i`, `η_T(u_i, i') = η_{T_i}(s_{in,T_i}, i')`) handles `t = 0` and `t ≥ 1` cleanly.
3. **Corner-case asymptotic nit (`PROOF.md:27,139,143`):** When `k = 1` and `|Σ_I| = 1` (`M_k = 1`), `log_2 M_k = 0`, so Theorem 2's `2^{O(k(|Σ_O| log k + log |Σ_I|))} · (log |Q|)^2` omits `(log |Σ_O|)^2` if `|Q|` is fixed and `|Σ_O|` grows; writing `max(1, log |Q| + log |Σ_O|)^2` (and `O(M_k + log |Σ_I| + log |Σ_O|)` for Lemma 1(3) scratch space) covers all edge cases. `EXPSPACE` membership is unaffected.
4. **Minor `verify.py` hygiene:** Unused helpers `split_b2_pre`, `make_two_step_probe_k2`, inner `attach`; `depth2_seen=0` in the `n_in=3, k=1` loop (`max_depth=2` came from `k=2`).

## 6. Residuals for Gate 2 / Gate 3

- Gate 2 (`watch-2`, `#1081`) in progress; verify Raju–Ehlers–Topcu (2021) and any later citers do not improve `2EXPTIME` to `EXPSPACE` / `NEXPSPACE`.
- Optionally polish nits (1)–(3) in `PROOF.md` before final publication/bundling.
