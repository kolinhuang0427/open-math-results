# Independent Blind Audit (R1): `guo-shrestha-jgaa339-disjoint-threshold-vd`

- **Auditor:** `audit-2` (`auto`, independent blind R1 — nothing under `notes/` was read)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS (R1)** (`0` blocking defects; `2` minor expositional notes `N1`–`N2`)
- **Verification Label:** `written proof, internally audited` *(complete deterministic strongly polynomial $O(n^{11})$ algorithm and correctness proof; finite sanity checks verified by exact-integer `verify.py`; not externally peer-reviewed and not Lean-formalized)*
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/guo-shrestha-jgaa339-disjoint-threshold-vd/verify.py`
  - **Exit code:** `0` (AST-clean pure-integer verifier, zero floats/div/mod/pow)
  - **Verbatim stdout:**
    ```
    AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=6709
    JGAA339_PUSH_OK edge_cases=8 random=1200 yes=663 no=537 nonthresh_x=86 wit_2k2c4p4_ok=1114 max_states=16 tvd_ic=80(yes=58,no=22) ALL_CHECKS_PASSED
    ```

## 1. Audited Files & Exact SHA-256 Hashes

- `TARGET.md`: `fe21b36965dab1fe32455b026327bf9b1cb5d33c27376a290e4d91fd38c80dfb`
- `PROOF.md`: `9612ea62c389efa0f1a053f742af7b3ffbfcb38bb695d60a0c30a1e5cbeb69ef`
- `verify.py`: `df02f43684aac96173eb001cde811ce278bb6125d7ad5313c571a229205240e5`
- Primary VoR PDF (`paper339.pdf`, *JGAA* 18(4):603–631, Dec. 2014, 29 pp., fetched independently from `https://jgaa.info/index.php/jgaa/article/download/paper339/2626`): `b5ab00fa621be5b7f380020af65d77dfe1ff8c3cacbe884ba1a29d67a07d8cb0`

## 2. Primary Source & Statement Fidelity

Verified verbatim against J. Guo and Y. R. Shrestha, *Complexity of Disjoint $\Pi$-Vertex Deletion for Disconnected Forbidden Subgraphs*, *JGAA* **18**(4):603–631 (2014):
- **Problem definition (§1, p. 604):** `Disjoint Π-Vertex Deletion (D-Π-VD)` takes $(G, X)$ with $G[V \setminus X] \in \Pi$ and asks whether there exists $X' \subseteq V$ with $|X'| < |X|$ and $X \cap X' = \emptyset$ such that $G[V \setminus X'] \in \Pi$ (noting the abstract uses $S, S'$ for $X, X'$).
- **Open Problem (§4, p. 629):** Quoted word-for-word verbatim in `TARGET.md` and `PROOF.md` (`\Pi` being threshold graphs, $\mathcal{H} = \{2K_2, C_4, P_4\}$).
- **Explicit non-claims:** Honestly states non-resolution of the general ($\le 1$)-all-star dichotomy, directed `D-Π-VD`, and edge-deletion `D-Π-VD`, and makes no record claim for the $O(2^k n^{12})$ iterative-compression corollary.

## 3. Line-by-Line Mathematical Verification

- **Lemma 1 (Creation-order / split-chain characterization):** Verified both directions of $\{2K_2, C_4, P_4\}$-free $\iff$ creation order $(K, I, \prec)$ $\iff$ $B_H(I, K)$ is $2K_2$-free, plus $O(|S|^2)$ peeling algorithm.
- **Lemma 2 (Split-partition reduction to `MaxChainIns`):** Verified clique–independent-set intersection $\le 1$ across all 4 parts ($K_X^0 \cap I, I_X^0 \cap K, K_Y^0 \cap Z \cap I, I_Y^0 \cap Z \cap K$), exactness of validity/filtering, disjoint union $Z = F_\tau \sqcup Z_0$, edge cases ($X = \emptyset$, $Y = \emptyset$, non-threshold $G[X]$), and $(n + 1)^4 = O(n^4)$ tuple bound.
- **Step 3.1 & Lemma 3 (Slot decomposition):** Verified strict alternation of canonical twin-blocks $B_0^{\mathrm{fix}}, \dots, B_{T-1}^{\mathrm{fix}}$ ($T \le |I_{\mathrm{fix}} \cup K_{\mathrm{fix}}|$), contiguity of compatible intervals $[L(v), R(v)]$, strict separation of blocks under $\prec$ ($\Rightarrow$), and exact block-slot interleaving $W_0 \prec u_1 \prec W_1 \prec \dots \prec u_d \prec W_d$ with same-type vertices inserted without violating Lemma 1(2) ($\Leftarrow$).
- **Step 3.2, Lemma 4 (`best_slice`), & Lemma 5 (Alternating-run staircase DP):**
  - Verified prefix property $u_i k \in E_B \iff i < \alpha(k)$ from $2K_2$-freeness of $B_0$, strict acyclicity of DP evaluation order ($p = 0 \dots M$), and boundary-state preservation when $s_1 = s_2$ and $\mathrm{type}(s_1) \neq \overline{\mathrm{tp}}$ (keeping opposite-side neighborhood constraint $\sigma_1$ intact across same-slot runs).
  - Verified Soundness ($\le$): strict disjointness of $\mathrm{K}$-runs ($c_{p_d} < c_{r_{d+1}}$) and $\mathrm{I}$-runs ($c_{r_c} \le c_{p_c}$), exact $E_B$ agreement across all cross-run pairs, and slot/boundary consistency across all transitions.
  - Verified Completeness ($\ge$): covers all edge cases ($I' = K' = \emptyset$, $I' = \emptyset$, $K' = \emptyset$, $a = 0 / M = 0$, final $\mathrm{K}$-run with $p_h < M$ via empty $\mathrm{I}$-transition to $M$, and multi-run alternation).
- **Step 3.3 (State bound & deterministic worst-case $O(n^{11})$ runtime):**
  - Verified the exact boundary-state count: for any opposite-type block slot $s$, $L(v) < s$ forces $N_B(v) \cap V_s \in \{\emptyset, V_s\}$ via compatibility with the adjacent gap slot, and $L(v) < s < R(v)$ is impossible since $V_s \neq \emptyset$. Hence total $(s, \sigma)$ keys across all slots $\le (2T + 1) + 2T + |I_0 \cup K_0| = 4T + 1 + |I_0 \cup K_0| \le 4n + 1 = O(n)$ (since $T + |I_0 \cup K_0| \le |I_{\mathrm{fix}} \cup K_{\mathrm{fix}}| + |I_0 \cup K_0| \le n$).
  - Verified $O(n^4)$ `best_slice` calls per tuple $\tau$, deterministic $O(n^3)$ time per `best_slice` via boolean neighborhood vectors + trie/radix grouping + subset-chain DP ($\sum n_{s^*}^2 |V_{s^*}| \le n^3$), giving $O(n^7)$ per tuple and $O(n^{11})$ overall.
- **Section 4 Corollary (`Threshold Vertex Deletion` in $O(2^k n^{12})$):** Verified iterative compression step (including $k \ge n$, $k = 0$, $|X| \le k$, proper subsets $X_0 \subsetneq X$, and `D-Threshold-VD` precondition $G_i - X = G_{i-1} - S_{i-1}$ threshold).

## 4. Non-Blocking Expositional Notes (Cosmetic Only)

- **N1 (`PROOF.md:156`, Lemma 5 completeness):** Explicitly noting that each single-type run $t$ spanning $[s_{t-1}, s_t]$ is first normalized (shifting any vertex whose clipped interval contains a gap or same-type slot into that non-opposite-type slot, as in Lemma 4's proof) makes the literal presence of $(s_t, \sigma_t)$ in `best_slice`'s output table immediately transparent.
- **N2 (`PROOF.md:161–162`, Step 3.3):** Pre-assigning integer state IDs for all $\le 4n + 1$ candidate $(s, \sigma)$ vectors once per tuple $\tau$ via trie before the DP makes the $O(1)$ DP-table lookup per `best_slice` output explicit.

## 5. Independent Clean-Room Stress-Test (`audit-2`)

In addition to running `verify.py` (exit `0`), independently tested `max_dtvd_poly` against an independent $O(|V|^4)$ $\{2K_2, C_4, P_4\}$-freeness brute-force solver on `300` adversarial twin-block-biased instances ($1 \le |X| \le 8, 1 \le |Y| \le 9$, varied cross-edge densities) and verified the tight $4n + 1$ state bound on a 24-vertex twin-block graph (`CLEAN_ROOM_JGAA339_OK trials=300 max_st=18 big24_opt=0 big24_max_st=15<=97`), with `0` discrepancies.

## 6. Gate 3 Handoff Note

- Gate 2 was completed by `watch-1`; Gate 3 novelty check must be assigned to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).
