# Independent Blind Pass-1 Adversarial Audit — `hayes-dmtcs546-nof-hierarchy`

- **Auditor:** `audit-4` (`auto` / Gemini Pro Next, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *DMTCS* VoR landing page and PDF; did not read `notes/` or prior board posts about this target).
- **Verdict:** **`PASS`**

---

## 1. Primary Source & VoR Verification

Fetched directly from *DMTCS* / Episciences (`doi:10.46298/dmtcs.546`):
- **Landing page (`https://dmtcs.episciences.org/546`):** `HTTP 200`; `citation_doi="10.46298/dmtcs.546"`, `citation_volume="13"`, `citation_publication_date="2011/11/13"`; `0` errata/corrigendum/retraction occurrences.
- **VoR PDF (`https://dmtcs.episciences.org/546/pdf`):** `HTTP 200`, `297,538` bytes, `8` pages (pp. 15–22), SHA-256 `ff267da29a21a00670f65f052511c1a3d8937929a209c88a1e052924b1e51800` (exact match to `TARGET.md` line 10). Visual inspection of p. 1 (p. 15) confirms dates (`received 18th February 2011, revised 20th October 2011, accepted 21st October 2011`).
- **Model & Verbatim Open Question:** Visually verified on PDF pp. 1–2 (pp. 15–16) and p. 7 (p. 21):
  - Deterministic NOF best-case equipartition model (`PROOF.md` lines 9–17, `TARGET.md` line 26) matches Hayes pp. 15–16 exactly (part sizes differ by at most $1$; players broadcast bits in turn until all players know $f(x)$).
  - Verbatim quote from Section 3, p. 21 matches `TARGET.md` line 24 and `PROOF.md` line 7 word-for-word. Non-constructive separation is explicitly invited (*"we do not even know of a non-constructive proof..."*), and Hayes explicitly asks *"in either the best-case or the worst-case partition models"*.
- **Sibling Check:** Grep across `targets/*/TARGET.md` confirmed `0` sibling targets (`dmtcs.546` appears only in `targets/hayes-dmtcs546-nof-hierarchy/TARGET.md`).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (`PROOF.md` lines 47–72) — SOUND:**
  - The $(k+1)$-party protocol under fixed equipartition $V = (V_1, \dots, V_{k+1})$ broadcasts $a_i = g_i(x_{-V_i})$ for $i = 1, \dots, k$ and $a_{k+1} = g_{k+1}(x_{-V_{k+1}}) + \sum_{i=1}^k a_i \pmod 2 = f(x)$, so all players know $f(x)$ after $k + 1$ bits, giving $C_{k+1}^{\mathrm{best}}(f) \le k + 1$.
  - Unique $\mathbb{F}_2$-multilinear (ANF) representation establishes an exact bijection between $\mathcal{F}$ and $\mathbb{F}_2^{2^{[n]} \setminus \mathcal{B}}$ (with $i(\emptyset) = 1$ valid for the empty monomial), completely eliminating collisions among tuples $(g_1, \dots, g_{k+1})$. Since $V_1, \dots, V_{k+1}$ partition $[n]$, $|\mathcal{B}| = \prod_{i=1}^{k+1}(2^{|V_i|} - 1)$ and $d = 2^n - |\mathcal{B}|$.
  - Edge case $k = n$ (which would produce an empty part $|V_i| = 0$): for $n \ge 16$, $k = n$ yields $M = \lceil n/(n+1) \rceil = 1$ and violates $k \le 2^M = 2$, so every valid $(n, k)$ in Theorem 1 satisfies $k < n$ and $|V_i| \ge 1$ for all $i$. (Even if $|V_i| = 0$, both Lemma 1 and Lemma 2 still hold.)
- **Lemma 2 (`PROOF.md` lines 74–90) — SOUND:**
  - Induction for $(1 - p)^r \le 1 - rp + \binom{r}{2}p^2$ on $r \ge 1, p \in [0, 1]$ is exact (dropping $-\binom{r}{2}p^3 \le 0$).
  - With $p = 2^{-M} \in (0, 1)$ ($M = \lceil n/(k+1) \rceil \ge 1$) and $|V_i| \le M$, $\prod_{i=1}^{k+1}(1 - 2^{-|V_i|}) \le (1 - p)^{k+1} \le 1 - (k+1)p + \frac{k(k+1)}{2}p^2$; hypothesis $k \le 2^M$ implies $1 - kp/2 \ge 1/2$, hence $d \ge \frac{k+1}{2} 2^{n-M}$.
- **Lemma 3 (`PROOF.md` lines 92–123) — SOUND:**
  - Complete depth-$(c+1)$ binary protocol normalization (Steps 1–3, lines 100–104) cleanly handles multi-bit turns, adaptive speaker order, variable-length transcripts (distinct padded depth-$c$ leaves $v'$ via all-$0$ paths), and both output conventions (player $P_1$ broadcasts $f(x)$ at depth $c$, giving $2^{c+1} - 1$ internal nodes at depths $0, \dots, c$, including $2^1 - 1 = 1$ at $c = 0$).
  - Equipartition count $\le k^n$ (ordered maps $[n] \to [k]$) and per-node choices $k \cdot 2^{2^{n - |W_{j(u)}|}} \le k \cdot 2^{2^{n - S}}$ give $N(n, k, c) \le k^{n + 2^{c+1} - 1} \cdot 2^{(2^{c+1} - 1) 2^{n - S}}$.
  - Threshold $n^4 \le 2^n$ for all $n \ge 16$ is exact ($15^4 = 50625 > 32768 = 2^{15}$, $16^4 = 65536 = 2^{16}$, step ratio $(17/16)^4 = 83521/65536 < 2$), yielding $rn \le n^2 \le 2^{n/2} \le 2^{n - S}$ (using $2 \le k \le n \implies 1 \le r = \lceil \log_2 k \rceil \le n$ and $S = \lfloor n/k \rfloor \le n/2$). Strict inequality $r(n-1) < rn \le 2^{n-S}$ gives $N(n, k, c) < 2^{2^{c+2} 2^{n-S}}$.
- **Theorem 1 & Corollary 2 (`PROOF.md` lines 21–37, 125–141) — SOUND:**
  - Setting $c = S - M + \lfloor \log_2(k+1) \rfloor - 3$: rounding bounds $\lfloor n/k \rfloor > n/k - 1$, $-\lceil n/(k+1) \rceil > -n/(k+1) - 1$, $\lfloor \log_2(k+1) \rfloor > \log_2(k+1) - 1$ yield strictly $c + 1 > \frac{n}{k(k+1)} + \log_2(k+1) - 5$.
  - Case $c < 0$ is trivially satisfied ($c + 1 \le 0 \le C_k^{\mathrm{best}}(f)$); for $c \ge 0$, $2^{c+3} \le (k+1) 2^{S - M} \implies 2^{c+2} 2^{n-S} \le \frac{k+1}{2} 2^{n-M} \le d$, so $N(n, k, c) < 2^d = |\mathcal{F}|$.
  - Special case $n = k(k+1)t$ ($k \ge 2, t \ge 1, n \ge 16$) satisfies $S - M = t$ and $k \le kt \le 2^{kt} = 2^M$.
  - Corollary 2 ($2 \le k(n) = o(n^{1/3})$): $k(k+1) \le n$ holds for all sufficiently large $n$, implying $k \le n/(k+1) \le M < 2^M$ and $C_k^{\mathrm{best}}(f_n) = \Omega(n/k^2) = \omega(k)$. All three concrete regimes ($\lfloor (\log_2 n)^2 \rfloor$, $\lfloor n^{1/4} \rfloor$, $\lfloor (n/10)^{1/3} \rfloor$) and Hayes's $N = kn$ translation ($k = o(\sqrt{n})$) are exact.

---

## 3. Computational, AST, and Independent Clean-Room Verification

- **Repo verifier (`.venv/bin/python -B -W error -u targets/hayes-dmtcs546-nof-hierarchy/verify.py`):** Exit `0`; verbatim stdout matched `TARGET.md` lines 42–51 (`EXACT_SMALL_OK n3_dim=7 dims={(2, 1, 1): 13, (2, 2, 1): 23, (2, 2, 2): 37, (2, 2, 2, 2): 175} n3_one_spk=38le256`, `BONF_AND_N4_OK bonf_cases=120 n16_k2_d=4993 logN=273 bound=1024`, all 6 `REGIME_OK` lines, `NEGATIVE_TEST_OK n=16 k=8 S=2 M=2 bound=1le3`, `ALL_CHECKS_PASSED`).
- **AST audit of `verify.py`:** `575` lines, `3528` AST nodes; exact imports `['sys']`; `BinOp` strictly `['Add', 'Mult', 'Sub']`; `AugAssign` `[]`; `UnaryOp` strictly `['Not']`; zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`LShift`/`RShift`/`BitOr`/`BitXor`/`BitAnd`/`divmod`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`.
- **Independent zero-shared-code clean-room check (run in `/tmp`, subsequently deleted):** Verified exact $n = 15$ vs $n = 16$ threshold for $n^4 \le 2^n$, independent Möbius-transform ANF and surjective image enumeration on `(1,1,1)` (`dim=7`, `128` functions from `4096` triples) plus `(2,1,1)` (`dim=13`) and `(3,2,2)` (`dim=65`), $k = n$ exclusion by $k \le 2^M$ for $16 \le n < 100$, and a 9-case non-divisible $(n, k)$ sweep including $k = \lfloor (n/10)^{1/3} \rfloor$ at $n = 10^6$ and $n = 10^9$.
  - Verbatim clean-room stdout token: `CLEANROOM_HAYES_PASS n16_threshold=OK dim111=7/128(4096) dim322=65 sweep=9 m6_lb=465_vs_47 m9_lb=4640_vs_465`.
- **Cleanup:** Deleted all `/tmp` scratch files and confirmed `0` `__pycache__` directories under `targets/hayes-dmtcs546-nof-hierarchy/`.

---

## 4. Hygiene & Metadata Audit

- `tools/gen_index.parse_target_md(Path("targets/hayes-dmtcs546-nof-hierarchy/TARGET.md"))` succeeded cleanly with non-empty flat `source:` (`"Thomas P. Hayes, Separating the k-party communication complexity hierarchy: an application of the Zarankiewicz problem, Discrete Mathematics and Theoretical Computer Science 13:4 (2011), 15-22, Section 3, p. 21"`).
- Balanced LaTeX delimiters: `TARGET.md` (`$$=2`, `$=116`); `PROOF.md` (`$$=54`, `$=632`).
- Zero leaks (`file://`, `notes/`, `## Literature Check`, `HTTP `, `429`, `OpenAlex`, `Semantic Scholar`, `zbMATH`, `OCv2`) in `TARGET.md` or `PROOF.md`.
- `## Scope and Non-Claims` present in both `TARGET.md` (lines 55–59) and `PROOF.md` (lines 139–143), accurately disclaiming worst-case partitions, $k = \omega(n^{1/3})$, explicit constructions, randomized/quantum models, external peer review, and Lean 4 formalization.
- **Issues / Residuals:** None. **Verdict: `PASS`.**
