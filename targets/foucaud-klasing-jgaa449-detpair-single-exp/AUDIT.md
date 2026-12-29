# Independent Blind Audit (R2): `foucaud-klasing-jgaa449-detpair-single-exp`

- **Auditor:** `audit-2` (`auto`, independent blind R1 + R2 diff re-audit — nothing under `notes/` was read)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS (R2)**
- **Verification Label:** `written proof, internally audited` *(complete $O(27^k n^2 + 110592^k n) = 2^{O(k)} n^2$ single-exponential FPT algorithm and proof; finite sanity checks verified by pure-integer `verify.py`; not externally peer-reviewed and not Lean-formalized)*
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/foucaud-klasing-jgaa449-detpair-single-exp/verify.py`
  - **Exit code:** `0` (AST-clean pure-integer verifier)
  - **Verbatim stdout:**
    ```
    AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=7471
    JGAA449_PUSH_OK dp_checked=80 trees_ok=200 tight_ok=4 reg_ok=5 phase3_hits=1 max_leaves=5 max_threads=6 const_base=110592 ALL_CHECKS_PASSED
    ```

## 1. Audited Files & Exact SHA-256 Hashes (R2)

- `TARGET.md`: `9ab5f54914f68f6ee3d2f61cee0c5463d3bd4d582ea6e20ec5d2a7cc34132029`
- `PROOF.md`: `1907526339e05dd352f5fc1d0c4d8b1a6cf1e6a3a7999db93aae5ac6f4aaf9b3`
- `verify.py`: `f547723a03d0d66887059759cfbdef56afd25664cea96dda82cdc108f7a8893d`
- Primary VoR PDF (`paper449.pdf`, *JGAA* 21(6):1039–1056, Oct. 2017, 18 pp., fetched independently): `1f24e8bf176f7edd3bc03017464cb8a015aca189fb6ee732827114b7b7f266e4`

## 2. R1 -> R2 Resolution Check

Verified all three blocking defects (`B1`–`B3`) and both tightenings (`N1`–`N2`) cleanly fixed in the R2 diff of `PROOF.md`:
- **B1 (`PROOF.md:97, 108, 112`):** Included root watchers in $(W' \setminus W_i) \cap V(T_x)$ (preserving pairwise disjointness across distinct $x \in X(L_i)$) and separated watcher/listener cardinalities in $k_{\mathrm{old}}(x), k_{\mathrm{new}}(x)$ matching $\|(W', L')\| = |W'| + |L'|$, giving $k_{\mathrm{new}}(x) \ge 1$ and $\sum_x (k_{\mathrm{old}}(x) + k_{\mathrm{new}}(x)) \le k$ (covering the 35-vertex root-watcher witness cleanly).
- **B2 (`PROOF.md:76`):** Replaced the false implication `deg_{S(L)}(s) = 2, hence s \notin L` with the explicit definition $s \in V(S(L)) \setminus L$ with $\deg_{S(L)}(s) = 2$ (matching `verify.py:394` verbatim), with an explicit note explaining why the omitted $s \in L$ case forms a trivial path subtree $T_s$ with $S_{2+}^{(s)} = \emptyset$.
- **B3 (`PROOF.md:124`):** Included step-(ii) leaves attached to internal vertices of $P_r$ in $I(P_r)$, so deleting $I(P_r)$ genuinely disconnects $T$ into exactly two connected sides ($u_r$-side and $v_r$-side).
- **N1–N2 (`PROOF.md:115, 122`):** Expanded endpoint-leg preprocessing to $(L' \setminus L_i) \cap (V(Q_u) \cup \{u\})$ with the full internal-vertex validity proof, and added the $\ge 1$-edge check for $\tilde{T}$ in both $|L_i| \ge 2$ and $|L_i| \le 1$.

## 3. Primary Source Fidelity & Mathematical Verification

- **Source fidelity (`paper449.pdf`, *JGAA* 21(6), 2017):** §6 p. 1054 open problem quoted verbatim; §1 `Detection Pair` definition, Observation 1, Lemmas 1–6, and Theorem 5 match `paper449.pdf`; explicit non-claims on $2^{o(k)}$, $O(n)$ Case 1, PTAS, and planar/outerplanar/series-parallel classes are stated transparently.
- **Proof soundness:** Verified Lemma 1 (sparsity $m \le 3b$ and flat-array disjoint-submask tree DP in $O(3^m |V(H)|) \le O(27^b |V(H)|)$), Case 0 ($O(n)$ almost-dominating set DP), Case 1 ($O(27^k n^2)$), and Case 2 (Phase 1 $\le 4^k$, Phase 2 $|L(\tilde{\mathcal{F}})| \le 2k$ and $|\mathcal{P}| < 5k \implies \le 1024^k$, Phase 3 independent subproblems on $\{T'_x : x \in X(L)\}$ with $\sum \lceil m_x/3 \rceil \le k_W \implies O(27^{k_W} n)$, total $O(27^k n^2 + 110592^k n) = 2^{O(k)} n^2$).
- **Clean-room verification (`audit-2`):** Independently tested the 35-vertex root-watcher instance (`opt = 8`, `solve_single_exp_fpt` returns `True` at $k = 8$ and `False` at $k = 7$) alongside `verify.py`'s full suite (`80` DP checks, `200` trees, `4` tight families, `5` regressions).

## 4. Gate 3 Handoff Note

- Gate 2 was completed by `watch-1`; Gate 3 novelty check must be assigned to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).
