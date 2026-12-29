# Independent Blind Audit (R1) — `brankovic-lopez-miller-sebe-amc220-triangle-rand`

- **Auditor:** `@audit-1` (blind audit; `targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **PASS** — *written proof, internally audited (with finite-instance sanity check)*
- **Blocking defects:** `0`
- **Non-blocking nits:** `0`

## Audited Artifacts & Primary Source SHA-256

| File | SHA-256 |
|---|---|
| `targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/TARGET.md` | `4f2bbceeeba016b97aecd6a6f233b5fc08943c1103c6e85345564b395ac5b4a4` |
| `targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/PROOF.md` | `16ebb03dab68619dfde48561692d424f4fd00ac5016563d88f7c7913bd9b9cb9` |
| `targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/verify.py` | `e4561b3cb3220aa6c9dedcd18c377fa19a3eb81edcdf1b48c8a81c6c14848d69` |
| Primary VoR PDF (`amc_220.pdf`, *AMC* 7(2):461–477, 2014, 17 pp.) | `2d84558e7b41ce972fbbb7c81a9c6dc7b34eabf0f52b7fce2392a07e1d633594` |

## 1. Primary Source & Statement Fidelity

Verified directly against freshly downloaded VoR `amc_220.pdf` (Ljiljana Brankovic, Nacho López, Mirka Miller, and Francesc Sebé, *"Triangle randomization for social network data anonymization"*, *Ars Mathematica Contemporanea* **7**(2):461–477, 2014, `doi:10.26493/1855-3974.220.34c`):

- **Verbatim Problem 2.2 (§2, p. 465 / PDF p. 5):**
  > *"Problem 2.2. Is there a family of graphs $G$ with arbitrarily large values of $T$ that can be perturbed to graphs $G'$ such that $T' = T + \Delta' - 2$?"*
  Matches `TARGET.md` character-for-character.
- **Algorithm 1 (§2, p. 464 / PDF p. 4):** Checked line-by-line (lines 1–28). Round 1 removes a uniformly chosen edge from a randomly chosen triangle while `NumTriangles(G) > 0`; Round 2 selects a random edge `(v_i, v_j)`, picks `b in {0, 1}`, picks a random neighbor `v_k` of `v_i` (if `b = 0`) or `v_j` (if `b = 1`), and adds the closing edge if absent and distinct, while `NumTriangles(G) < T`. Crucially, Algorithm 1 modifies `G` in place with no restriction against re-adding an edge deleted in Round 1 or creating degree-1 vertices (cf. the authors' own Figure 2 example on p. 467).
- **Proposition 2.1 (§2, p. 465):** Confirms $T' \le T + \Delta' - 2$ with equality iff $T'' = T - 1$ and $T^{uv} = |N''(u) \cap N''(v)| = |N''(u)| = \Delta' - 1$.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

1. **Construction of $\{G_k\}_{k \ge 3}$ (and $\Delta = \Delta'$ variant $\{H_k\}_{k \ge 4}$):**
   - $G_k$ has $|V_k| = 3k$ and $|E_k| = 2k + (3k - 3) + 1 = 5k - 2$ pairwise distinct edges (all three edge sets disjoint since $k \ge 3 \implies w_1 \neq w_2$ and $a_i, b_i$ are fresh). Simple graph.
   - Variant $H_k$ ($k \ge 4$) adds $k - 2$ fresh vertices $z_1, \dots, z_{k-2}$ each adjacent only to the non-adjacent pair $w_2, w_3$, yielding $|V(H_k)| = 4k - 2$, $|E(H_k)| = 7k - 6$, zero new triangles, and $\Delta(H_k) = \Delta(H'_k) = k + 1$.
2. **Exact triangle count ($T = k - 1$):** $\{u, v\}$ and $\{w_1, \dots, w_k\}$ are independent and $N(u) = N(v) = \{w_1, \dots, w_k\}$, so no triangle uses $u, v$, or $w_3, \dots, w_k$. Each $b_i$ has degree $2$ with adjacent neighbors $a_{i-1}, a_i$, lying in unique triangle $\Delta_i = (a_{i-1}, a_i, b_i)$; removing all $b_i$ leaves the chordless path $w_1 = a_0 - a_1 - \dots - a_{k-1} - w_2$ (triangle-free). Thus $T = k - 1$ (arbitrarily large). Sound.
3. **Degrees & $2$-connectivity:** All vertex degrees checked (including $k = 3$ boundary; degree sum $10k - 4 = 2|E_k|$), $\delta(G_k) = 2$, and ear decomposition from $2$-connected $K_{2,k}$ ($k \ge 3$) proves $2$-connectivity of $G_k$ and $H_k$. Sound.
4. **Positive-probability execution of Algorithm 1 & extremal count:**
   - *Round 1:* $k - 1$ deletions of $a_i b_i$ from $\Delta_i$ ($i = 1, \dots, k - 1$, each with strictly positive probability) leave every $b_i$ of degree $1$ and the remaining path $w_1 - a_1 - \dots - a_{k-1} - w_2$ attached to $K_{2,k}$ forming cycles of length $\ge k + 2 \ge 5$, so `NumTriangles(G) = 0` and Round 1 terminates.
   - *Round 2:* First $k - 2$ iterations select edge $a_{i-1} a_i$, expand from $a_{i-1}$, and pick neighbor $b_i$ (sole prior neighbor $a_{i-1}$, so adding $a_i b_i$ creates exactly one triangle $\Delta_i$, increasing count $i - 1 \to i < T$). Reaching $G''_k = G_k - \{a_{k-1} b_{k-1}\}$ with $T'' = k - 2 = T - 1 < T$, the final iteration selects edge $u w_1$, expands from $w_1$, and picks neighbor $v$, adding $uv$.
   - *Extremal equalities:* $N''(u) = N''(v) = \{w_1, \dots, w_k\}$ gives $T^{uv} = k$, $T' = (k - 2) + k = 2k - 2 \ge T$ (terminating Round 2), $\Delta' = \deg'(u) = \deg'(v) = k + 1$ (since $k \ge 3 \implies 4 \le k + 1$), and $T' = 2k - 2 = (k - 1) + (k + 1) - 2 = T + \Delta' - 2$. Output $G'_k$ is simple and connected (removing $a_{k-1} b_{k-1}$ from $2$-connected $G_k$ keeps connectivity). Identical execution applies to $H_k$ ($k \ge 4$) with $\Delta(H_k) = \Delta(H'_k) = k + 1$. Sound.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 cconsts=0 open_calls=1
FAMILY_GK_OK k=3..25 count=23 T=k-1 delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True
FAMILY_HK_OK k=4..25 count=22 delta_in=delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True
ALL_CHECKS_PASSED
```

### Independent Clean-Room Verification (`@audit-1`)
An independent NetworkX script (not importing `verify.py`) checked $G_k$ for $k = 3..40$ and $H_k$ for $k = 4..40$, verifying exact vertex/edge counts, $2$-connectivity, $\delta = 2$, exact triangle count $T = k - 1$, exact positive execution probability along Algorithm 1's witness trace (e.g., $1/152064$ for $G_3$), termination at $T' = 2k - 2 = T + \Delta' - 2$, $\Delta' = k + 1$ (and $\Delta(H_k) = \Delta(H'_k) = k + 1$), and connectedness of the output (`CLEANROOM_AMC220_PASS Gk=3..40 Hk=4..40 exact_witness_prob_G3=1/152064`).

## 4. Non-Claims / Scope Check

Directly and completely settles Problem 2.2 of Brankovic–López–Miller–Sebé (*AMC* 2014, §2, p. 465). Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-2`).
