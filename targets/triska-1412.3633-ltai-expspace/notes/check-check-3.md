# Independent Check Report (`check-3`, `[gate1-pre]`) — `triska-1412.3633-ltai-expspace`

- **Verdict:** **PASS** (pure-Flash `[gate1-pre]` per `#1329`; **no Pro audit invoked**). Zero mathematical defects; 4 tiny non-blocking editorial/tightness nits listed below.

## 1. Primary-Source Verbatim Match (`arXiv:1412.3633v2`)

Checked against `tools/.arxiv_cache/eprint/1412.3633.src` (`jtvv-ltai.tex`, 2287 lines) and `tools/.arxiv_cache/abs/1412.3633.html`:

- **Definitions & Theorems verbatim match:**
  - $\mathcal{T}_Y$ (`L350–356`), `def:cimpl` (`L362–366`), `def:sem` (`L423–431`), `def:thmod` (`L535–548`), `thm:mods` (`L571`), `th:scmpl` (`L1179–1182`).
  - $L_{\mathrm{ENT}}$ (`L1610–1617`), `th:ENT` (`L1638–1640`), `th:expred` (`L1864–1895`, also covers variable finite $Y$), `col:expspace` (`L1898–1900`), binary-encoding remark (`L1913–1922`), conclusion (`L2262–2264`).
- **Metadata & CrossRef:**
  - `arXiv:1412.3633v2`: `v1` `2014-12-11`, `v2` `2015-05-04`, no comments.
  - CrossRef `10.1007/s10472-016-9526-6`: *Annals of Mathematics and Artificial Intelligence* **79**(4), 307–335 (print `2017-04`, online `2016-10-01`), `refs_by=6`. Exact match.
- **Scope (`CHARTER.md` L15):** Collapses `NP`-hard vs `EXPSPACE` → exact `EXPSPACE`-completeness for every fixed finite non-empty $Y$ (even $|Y| = 1$) and variable $Y$ (plus non-negative timestamps $\mathbb{N}$). Non-claims properly exclude unary encoding, predictive fragment, and fuzzy extensions.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Least-model reformulation (`L22–28`):** Monotone $\omega$-continuous $T_\Sigma$ yields least model $M^* = \bigcup_{s=0}^\infty T_\Sigma^s(A)$, so $\Sigma \models (A \Rightarrow B) \iff B \subseteq M^*$ by shift invariance.
- **TM & padding (`L30–37`):** $n = \max(2, p(|x|) + 1)$ gives $2^n \ge \max(|x|, 1) + 2$ (assuming $p(|x|) \ge |x|$), so $2^n - m \in [2, 2^n - 1]$ for $m = \max(|x|, 1)$, and $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put. Constant-weight antichain code $C(s) \subseteq \{0,\dots,r_0-1\}$ of size $r_0/2$ has $r_0 = O(1)$ independent of $x$.
- **Synchronizing Antichain Lemma (`L39–59`):** Inside $W_{\mathrm{cell}} = 2r_0 + 2n + 8$, anchor $\{0, 1\}$ is the unique distance-1 pair (all other offsets are odd in $[3, 2r_0 + 2n + 3]$, leaving gap $5 \ge 2$ to the next slot's $0$ and gap $\ge 2$ between every pair of offsets). Constant weight $r_0/2$ forces unique symbol match $s = s_c$ on every slot-structured set.
- **Rules 1–5 & query `A => B` (`L61–91`):**
  - Binary doubling cleanly initializes $[m, 2^n-1]$ to $\sqcup$ in $O(n)$ rules and timestamps $< W_{\mathrm{row}}$.
  - Border rule propagates `Border` from $c = -1$ and $c(t, 2^n)$ to $c(t+1, 2^n)$ without leaking.
  - Local 3-cell transition rules handle interior cells, left/right border hits → $q_{\mathrm{rej}}$, halting stay-put, and exclude $\beta = \mathrm{Border}$; no rule fires at $c \le -2$ (no anchor there).
  - Accept trigger + propagation derive `acc` at slot $0$ iff $M$ reaches $q_{\mathrm{acc}}$, stopping cleanly at $c = -2$ (no anchor at $c = -2$).
  - Non-negative shift ($+W_{\mathrm{row}}+W_{\mathrm{cell}}$ per rule, $+W_{\mathrm{cell}}$ on $A, B$) puts every timestamp in $\mathbb{N}$ identically.
- **Claims 1–2 (`L93–121`):** Checked $N_{\mathrm{intended}} = N_{\mathrm{tape}} \cup N_{\mathrm{doub}} \cup N_{\mathrm{acc}}$ is slot-structured, contains $A$, and models $\Sigma$ (incl. $c^* = +\infty$ when accepting forever and $c^* = 0$ when $q_0 = q_{\mathrm{acc}}$); $N_{\mathrm{tape}} \cup N_{\mathrm{doub}} \subseteq M^*$ always and $N_{\mathrm{intended}} \subseteq M^*$ whenever $M$ accepts.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_triska.py` (pure stdlib, exact integer arithmetic, zero floats) — exit `0`:
  `CLEAN_CHECK_TRISKA: PASS (blank doubling n=2..4; 5 inputs x {Z, N} end-to-end 5-state TM incl. empty x and border->qrej)`
  (Also verified `c = -2` has `acc` and no anchor, `c = -3` has no `acc`, and unique symbol decoding on rows `0..3`.)
- **Author `targets/triska-1412.3633-ltai-expspace/verify.py` (323 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'itertools']`, `AST_BAD: [(176, 'name float')]` (sole hit is `isinstance(node.value, float)` inside self-audit; zero real floats, complex, `/`, `//`, `**`, `eval`/`exec`).
  - Run `.venv/bin/python -B -W error -u targets/triska-1412.3633-ltai-expspace/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `SUITE 1 PASS: Synchronizing Antichain Lemma exact (r0=6, W_cell=24, |S|=11)`
    - `SUITE 2 PASS: Binary-doubling blank init exact (22 (n,m) cases, n=2..4)`
    - `SUITE 3 PASS: Full |Y|=1 DTM simulation exact (4/4 inputs, unique symbols rows 0..4, M<=N_intended, border->qr)`
    - `SUITE 4 PASS: Non-negative timestamp shift invariance exact (all rule timestamps >= 0, acc & rej)`
    - `PASS`

## 3. Minor Non-Blocking Nits
1. **`PROOF.md` L106:** `c = c_r + \ell \cdot 2^r` reuses `r` for both the outer `J`-index and the doubling level — write `c = c_{r'} + \ell \cdot 2^r` (`r' \in J`, `0 \le r \le r'`, `0 \le \ell < 2^{r'-r}`).
2. **`PROOF.md` L91:** bit-size of `A` is `O((|x| + n)(n + \log n))` (still `poly(|x|)`), not `O(|x| + n(n + \log |x|))`.
3. **`PROOF.md` L95 & L128:** unused label `N_{\mathrm{full}}` (L95) should be `N_{\mathrm{intended}}`; L128 writes `\binom{6}{3} = 20 \ge 9` while `|S| = 11` in `verify.py`.
4. **`verify.py` L16 & L315–318:** Suite 3 tests right-border → `q_rej` (not left-border); Suite 4 does not explicitly assert `all(z >= 0 for z in A_nn)` (true since `min(A) = -W_cell`).
