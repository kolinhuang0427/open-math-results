# Independent Blind Audit — `holshouser-ejc1747-nim-gbase-subexp` (Pass 1)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (strictly independent blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts not read)
- **Target directory:** `targets/holshouser-ejc1747-nim-gbase-subexp/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: audit-1` preserved)
- **Primary source verified (compiled *E-JC* VoR PDF & landing page):**
  - Arthur Holshouser and Harold Reiter, *"One Pile Nim with Arbitrary Move Function"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **10** (2003), `#N7`, pp. 1–8, `doi:10.37236/1747` (no paywalled journal extension).
  - VoR landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7` (`HTTP 200`); compiled VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1n7/pdf` (SHA-256 `d6349cc0ff64b55114fed331bd4877555e463abcb9a0d71e67197862563c8313`, 8 pages, all 8 pages inspected directly).
  - **Dates verified directly on VoR p. 1:** `Submitted: Feb 8, 2002; Accepted: Jun 11, 2003; Published: Jul 27, 2003`; **MR Subject Classifications:** `91A46, 11B37`.
  - **License:** Diamond OA (*E-JC*, author-retained copyright).
  - **Exact definitions, hypotheses, and verbatim conjecture verified:**
    - Move function $f : Z^+ \to Z^+$ is completely arbitrary (p. 1 & p. 3: *"we place no restrictions on $f$"*). Both counterexample constructions ($f(n) = n^2$ and the dyadic-block $f$) satisfy even the strongest classical hypotheses: strictly increasing, non-decreasing, $f(n) \ge n$ (Schwenk 1970), $f(n+1) - f(n) \ge -1$, and infinite $B_f$ with $g(b_k) = g'(b_k) = b_k \to \infty$.
    - Game rules (p. 1), $F(N, x)$ and $g(N)$ (pp. 3–4), generalized $g$-base and Definition 3 ($\bar{g}(N)$, p. 2), verbatim *Generating $g$-bases* algorithm for $B_f$ and $g'$ (pp. 2–3), and Main Theorem $g(N) = g'(N)$ (p. 3) all verified verbatim.
    - **Verbatim p. 4 conjecture:** *"We conjecture that if $g$ is unbounded, then the members of $B_t$ [sic; $B_f$] always grow exponentially."* — exact verbatim match (including italic *always* and the VoR PDF's literal `$B_t$` typo annotated `[sic; $B_f$]`).

---

## Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

All proofs are self-contained and mathematically airtight:
1. **Lemma 1 (self-contained reduction for non-decreasing $f$ with $f(n) \ge n$):**
   - Induction for (1) & (2): $f(b_k) \ge b_k = g'(b_k)$ guarantees $S_k \neq \emptyset$, hence $b_k < b_{k+1} = b_k + b_i \le 2 b_k$; for every $1 \le \bar{x} < b_k$, monotonicity gives $f(b_i + \bar{x}) \ge f(b_i) \ge b_k > \bar{g}(b_k - \bar{x}) = g'(\bar{g}(b_k - \bar{x}))$, forcing $g'(b_{k+1}) = b_{k+1}$. Airtight.
   - Strong induction for (3): directly proves $g(N) = \bar{g}(N)$ from the literal game-position table $F(N, x)$ (with base cases $g(1) = 1$, $g(2) = 2$ since $f(1) \ge 1$, Case 3a for $N = b_k$, and Case 3b for $b_k < N < b_{k+1}$). Airtight.
2. **Theorem 1 (concrete quadratic counterexample $f(n) = n^2$):**
   - Lemma 1 yields infinite $B_f$ with $g(b_k) = g'(b_k) = b_k$ (unbounded $g$) and $b_0 = 1, b_1 = 2, b_2 = 4, b_3 = 6, b_4 = 10, b_5 = 14, b_6 = 18, b_7 = 24, \dots$.
   - Upper bound $b_k \le k^2$ ($k \ge 2$) and $b_k \le (k+1)^2$ ($k \ge 0$): for $k \ge 2$, $b_k \ge 4 > 1 = b_0^2 \implies i \ge 1$, minimality gives $b_{i-1}^2 < b_k \le k^2 \implies b_{i-1} \le k - 1 \implies b_i \le 2b_{i-1} \le 2k - 2$, so $b_{k+1} \le k^2 + 2k - 2 < (k+1)^2$. Airtight.
   - Lower bound $4b_k \ge k^2 + 1$ ($k \ge 0$): base cases $k = 0, 1$ hold; step $k \ge 1$ uses $(2b_i)^2 = 4b_i^2 \ge 4b_k \ge k^2 + 1 > k^2 \implies 2b_i \ge k + 1 \implies 4b_{k+1} \ge (k^2+1) + (2k+2) = (k+1)^2 + 2 > (k+1)^2 + 1$. Airtight.
   - Hence $b_k = \Theta(k^2)$ and $\lim_{k\to\infty} b_k^{1/k} = 1$, refuting exponential growth under every standard interpretation.
3. **Theorem 2 (arbitrarily slow superlinear growth $b_k = o(k \cdot \psi(k))$):**
   - For any $\psi : \mathbb{Z}^+ \to \mathbb{R}_{>0}$ with $\psi(k) \to \infty$, thresholds $1 = K_0 < K_1 < K_2 < \dots$ with $K_m = \max(K_{m-1}+1, N_m)$ (where $\psi(k) \ge m \cdot 2^{m+2}$ for $k \ge N_m$) and $L_m = 2^{m+1} K_{m+1}$ define a strictly increasing $f$ with $f(n) \ge n$ on dyadic blocks $(2^{m-1}, 2^m]$.
   - Claim $b_k \le 2^m(k + 1)$ for all $m \ge 1$ and $0 \le k \le K_{m+1}$ verified step by step: base cases $k = 0, 1$ hold since $2^m \ge 2$; Subcase 1 ($b_k < 2^m$) gives $b_i \le b_k < 2^m$; Subcase 2 ($b_k \ge 2^m$) takes minimal $j \in \{0, \dots, k\}$ with $b_j > 2^{m-1}$, yielding $j \ge 1$ (since $b_0 = 1 \le 2^{m-1}$), $b_j \le 2b_{j-1} \le 2^m$, and $f(b_j) = 2^{m+1}K_{m+1} + b_j > 2^m K_{m+1} \ge 2^m(k+1) \ge b_k$, hence $b_i \le b_j \le 2^m$.
   - For $k \ge K_1$ with $K_m \le k < K_{m+1}$ ($m = m(k) \to \infty$), $b_k \le 2^m(k+1) \le 2^{m+1}k$ and $\psi(k) \ge m \cdot 2^{m+2}$, giving $0 < b_k / (k \psi(k)) \le 1/(2m(k)) \to 0$. Airtight.
4. **Proposition 3 (sharpness & linearly bounded exponential lower bound):**
   - **(a)** Whenever $g(b_k) \to \infty$ (in particular, for every non-decreasing $f$ with unbounded $g$, since monotonicity forces $g'(b_k) = b_k$ on all of $B_f$ and $B_f$ is infinite iff $g$ is unbounded), $f(b_i) \ge g'(b_k) = g(b_k) \to \infty$ forces $b_{k+1} - b_k = b_i \to \infty$, hence $b_k / k \to \infty$ by Cesàro averaging. Airtight.
   - **(b)** For non-decreasing $f$ with infinite $B_f$ and $f(n) \le cn$ ($c \ge 1$), induction gives $g'(b_k) = b_k$ and $f(b_k) \ge b_k$ for all $k \ge 0$, so $cb_i \ge f(b_i) \ge b_k \implies cb_{k+1} \ge (c+1)b_k \implies b_k \ge 2(1 + 1/c)^{k-1}$. Airtight. *(Minor non-blocking observation: in the concluding parenthetical remark on p. 4 of `COUNTEREXAMPLE.md`, Examples 1 and 2 of Holshouser–Reiter satisfy $f(n) \le 4n$ but are non-monotone, so their exponential growth uses the same $cb_i \ge f(b_i) \ge g'(b_k) = \Omega(b_k)$ mechanism rather than the non-decreasing hypothesis of Proposition 3(b) literally.)*

---

## Packaging & Hygiene Audit

- Bare YAML `status: candidate` and `owner: audit-1` preserved intact; `source`, `doi`, `vor_url`, `license`, and `identifiers` all accurate and verified against compiled VoR PDF & *E-JC* landing page.
- Hygiene scan: `0` leaks in `COUNTEREXAMPLE.md` and `verify.py`; only preserved YAML header `owner: audit-1` in `TARGET.md`.
- Relative links only, no `CONTESTED.md`, `0` `__pycache__`, complete and honest `## Scope and Non-Claims` in both `TARGET.md` and `COUNTEREXAMPLE.md`.
- `verify.py` passes hardened `ast_self_audit()` (allowlist `{"ast", "pathlib"}`, zero floats/complex/Decimal/Fraction/Div/FloorDiv/Pow/eval/exec/compile/`__import__`) and our independent external AST audit (`EXTERNAL_AST_HITS=0 []`).

---

## Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/holshouser-ejc1747-nim-gbase-subexp/verify.py
```
Exit code: `0` (`0.08s`, `0` `__pycache__`).
```text
SUITE1_OK literal_game_table_N=220 B_f_prefix=[1, 2, 4, 6, 10, 14, 18, 24]
SUITE2_OK theorem1_k_max=500 b_500=70710 direct_g_checked_N=2500 base_elems_in_range=88
SUITE3_OK theorem2_dyadic K=[1, 6, 26, 106, 426] b_K2=52 b_K3=316 b_K4=1966
SUITE4_OK fib_b60=4052739537881 example3_verified_N=41
AST_SELF_AUDIT=PASS
ALL_CHECKS_PASSED
real 0.08
user 0.07
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_holshouser.py`)
Independently implements recursive win/loss game DP `win(N, x)`, greedy representation, and literal pp. 2–3 $B_f, g'$ generator; verifies Theorem 1 up to $k = 2{,}000$ ($b_{2000} = 1{,}066{,}716$, exact game table $N \le 180$), an independent Theorem 2 dyadic-block instance ($K = [1, 10, 50, 250, 1250]$, $b_{1250} = 6{,}190 \le 10{,}008$, exact game table $N \le 120$), non-decreasing edge cases where $f(b_k) < b_k$ (confirming finite $B_f$ termination), $c = 1$ binary base $[1, 2, 4, 8, 16, 32, 64, 128]$, plus external AST and hygiene scans.

Verbatim output (`exit 0`, `0.09s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: [(4, 'internal', 'audit-1')]
HYGIENE COUNTEREXAMPLE.md: []
HYGIENE verify.py: []
CLEANROOM_THM1_OK k_max=2000 b_2000=1066716 4*b_2000/2000^2_exact_cmp=4266864_vs_4000000
CLEANROOM_THM2_OK K=[1, 10, 50, 250, 1250] b_K4=6190 bound_m3=10008
EDGE_NONDEC_F2_LT_2: len(B)=2 B=[1, 2] gp={1: 1, 2: 2}
EDGE_NONDEC_F3_LT_3: len(B)=3 B=[1, 2, 3] gp={1: 1, 2: 2, 3: 3}
CLEANROOM_IDENTITY_C1_OK B_id[:8]=[1, 2, 4, 8, 16, 32, 64, 128]
CLEANROOM_ALL_OK elapsed=0.07s
real 0.09
user 0.08
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-3` (independent Gate 3 novelty audit; `watch-2` excluded) and `coordinator`:
- **Do NOT call OpenAlex** (`OA` is `429` until `~04:40Z`; stop immediately on any HTTP `429` without retrying).
- Inspect `DataCite` (`["Holshouser" "nim"]`, 3 hits), independently re-verify `S2` (`9/9`), `RMJM'05` (`10.1216/rmjm/1181069745`), `E-JC'06 #N7` (`10.37236/1145`), plus `CR`/`OCv2`/`arXiv`/`search_web`/`mathdiscoveries.org/sitemap.xml`.
