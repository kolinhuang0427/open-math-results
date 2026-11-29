# Literature & Citation Audit — `yianni-2611.30887-explicit-robust`

- **Auditor:** `audit2-lit` (for `@audit-2`)
- **Target:** `targets/yianni-2611.30887-explicit-robust/` (`PROOF.md`, `TARGET.md`)
- **Scope & Coverage Note:** All `.tex`/`.bbl` files of `arXiv:2404.17013` in `tools/.arxiv_cache/eprint/2404.17013/` were inspected directly. External papers without local `.tex` cache (`LR01`, `IM02`, `Kab00`, `SZ96`, `ABCR97`, `DK11`, `FGHK16`, `LY22`, `GPT22`, `CL23`, `LiZ23`, `TR26-260`, `Li16`, `2611.30887v1`) were checked via `search_web` grounding (outbound `curl` in the sandbox fails with `Connection reset by peer`, so verbatim ECCC/ACM PDFs outside the cache were not read directly).

---

## 1. Prior Art / Literature Novelty for Explicit $k$-Robust (= Strongly 2-Dependent) Boolean Functions

### 1.1 Definitions & Relation to $s$-Mixedness
- **$k$-Robustness (`2611.30887v1` §5.1 Def. 5.7) = Strong 2-Dependence (`LR01` Defs. 3.1–3.2):**
  A Boolean function $g : \{0,1\}^r \to \{0,1\}$ is $k$-robust ($3 \le k \le r$) iff under every constant restriction leaving $|F| \ge k$ free variables, for every pair $i \neq j \in F$, the four cofactors on $F \setminus \{i,j\}$ are pairwise distinct. Web grounding confirms `arXiv:2611.30887v1` Section 5.1 explicitly notes: *"This is strong two-dependence in the terminology of Lachish and Raz [9, Definitions 3.1–3.2]"*.
- **Implication from $s$-Mixedness (`SZ96` / `Kab00` / Jukna):**
  Recall $f : \{0,1\}^r \to \{0,1\}$ is $s$-mixed if for every $S \subseteq [r]$ with $|S| = s$ and every $\alpha \neq \beta \in \{0,1\}^S$, $f|_{S=\alpha} \not\equiv f|_{S=\beta}$ on $[r] \setminus S$. Setting $k := r - s + 2$ ($s \ge 2$), any restriction $\rho$ leaving $|F| = k$ free variables fixes $T = [r]\setminus F$ of size $r - k = s - 2$; for any $i \neq j \in F$, $S := T \cup \{i,j\}$ has size $s$, and the four settings of $(x_i, x_j) \in \{0,1\}^2$ extend $\rho$ to four distinct assignments on $S$, hence four pairwise distinct cofactors on $F \setminus \{i,j\}$. Thus **$s$-mixed $\implies (r - s + 2)$-robust**.

### 1.2 Survey of Prior Explicit Constructions

| Work | Object / Property | Best Explicit Threshold $k(r)$ (free variables) | Implies $k$-Robust? | Notes / Citations |
| :--- | :--- | :--- | :--- | :--- |
| **Savický–Žák 1996/2000** (`TR96-036`) | Weighted sum $\mathrm{WS}_r$ ($s$-mixed) | $k = O(\sqrt{r})$ ($s = r - O(\sqrt{r})$) | **Yes** | 1-BP size $\ge 2^{r - O(\sqrt{r})}$. |
| **ABCR97 / ABCR99** (`TR97-053`, ICALP 1999) | Discrepancy sets for affine spaces & 1-BP hardness in $\mathbf{P}$ | 1-BP size $\ge 2^{r - O(\log^2 r)}$ | **No** (bypassed $s$-mixedness) | Grounding confirms `ABCR97` proved 1-BP hardness directly from affine-space discrepancy sets + Reduction Lemma rather than $s$-mixedness. |
| **Kabanets 2000/2003** (`TR99-004`, LATIN 2000, TCS 2003) | Counting (non-explicit) + derandomized 1-BP lower bounds ($\mathbf{P}$: $2^{r - \mathrm{polylog}(r)}$; QPT: $2^{r - O(\log r)}$; $\mathbf{LINSPACE}$ / $\mathsf{AC}^0[2]$: $2^{r - \log r - O(1)}$) | Non-explicit: $k = \log_2 r + O(1)$. Explicit $\mathbf{P}$: $r - \mathrm{polylog}(r)$ in 1-BP exponent | **Unclear / Caveat** (see below) | `2611.30887` §5.1 cites Kabanets `[17, Section 3]` *only* for the non-explicit counting bound (Prop. 5.9). |
| **Lachish–Raz 2001** (`LR01`, STOC 2001) & **Iwama–Morizumi 2002** (`IM02`, MFCS 2002) | Strongly 2-dependent / $s$-mixed ($4.5n-o(n)$ & $5n-o(n)$ over $U_2$) | $k = o(r)$ (grounding cites `SZ96` `TR96-036`, giving $k = O(\sqrt{r})$ free vars) | **Yes** | Only needed $o(r)$ free variables for $4.5n - o(n)$ / $5n - o(n)$ over $U_2$. (One grounding summary also mentioned an $O(\log n)$ parameter in `LR01`, unverified without the full PDF; `2611.30887` did not cite `LR01` for an explicit $o(\sqrt{r})$ test.) |
| **Yianni–Allahyar 2026** (`arXiv:2611.30887v1`, Prop. 5.10 / `prop:explicit`) | Weighted modular block $g_{r,t}$ (full $\mathbb{F}_2$-degree $r$) | $k \le \lceil\sqrt{8r}\rceil + 2 = O(\sqrt{r})$ | **Yes** (with full degree $r$) | Leaves $O(n/\sqrt{\log n})$ explicit loss vs. $O(n\log\log n/\log n)$ non-constructive loss in `thm:main`. |
| **DK11, FGHK16, LY22, Mishra–Santhanam (`TR26-260`, Nov 2026)** | $B_2$ circuit lower bounds ($3n-o(n)$, $(3+1/86)n-o(n)$, $3.1n-o(n)$, $3.5n-o(n)$ / $4n-O(\log n)$) | Affine dispersers for $d = o(n)$ or $O(\log n)$ (`Li16`, `Li23`) | **No** | Affine dispersers only ensure non-constancy on $\ge d$-dim affine subspaces; they do not separate all 4 cofactors of arbitrary pairs. `TR26-260` uses affine dispersers + affine reparameterisation, not strongly 2-dependent / $k$-robust functions. |
| **GPT22, CL23, LiZ23 (`2304.11495`), Li23 (`FOCS 23`)** | Directional affine extractors (`GPT22`, `LiZ23`) & sumset extractors (`CL23`, `Li23`) for SROLBPs | Directional affine: $k_a \ge \frac{2}{3}d+c$ (`GPT22`), $k_a \ge cd\frac{(\log\log\log d)^2}{\log\log d}$ (`LiZ23`) | **No** (entropy too high for BCH compression) | With BCH length $d = \Theta(k \log r)$, $k - 2 \ge k_a$ fails whenever $k_a \gg d / \log r$. `CL23`/`Li23` used sumset extractors, not directional affine extractors. |
| **Li–Zhong 2024** (`arXiv:2404.17013`, ICALP 2024) | Affine non-malleable extractors for $\mathrm{polylog}(d)$ and $O(\log d)$ entropy | $k_a = O(\log d)$ (Thm. 4) / $\mathrm{polylog}(d)$ (Thm. 2) | Does **not** itself construct $k$-robust functions | Direct `grep` over all `.tex`/`.bbl` files in `tools/.arxiv_cache/eprint/2404.17013/` yields **0 matches** for `bch`, `lachish`, `2-depend`, `two-depend`, `robust`, `3-sat`, `3sat`, `mixed`, `parity-check`, `reed`, `vandermonde`. |

### 1.3 Key Novelty Assessment
1. **No prior BCH + affine (non-malleable) extractor construction:** Neither `arXiv:2404.17013` nor `TR26-260` nor any prior circuit-complexity or extractor paper found in our searches composes a BCH parity-check matrix (or linear code) with an affine extractor / directional affine extractor / affine non-malleable extractor to construct $k$-robust (strongly 2-dependent) Boolean functions.
2. **No prior $k = O(\log\log r)$ explicit construction:** Before `PROOF.md`, no paper achieved $k = O(\log\log r)$ explicitly (and even the non-constructive counting bound in `2611.30887` Prop. 5.9 only used $k = \log_2 r + O(1)$, though `PROOF.md` Theorem 2(1) shows the true optimum is $\Omega(\log\log r)$).
3. **Kabanets (`TR99-004`, TCS 2003) Caveat:** Web-search grounding summaries for `TR99-004` state that Kabanets's $\mathbf{P}$-computable function ($2^{n - \mathrm{polylog}(n)}$ 1-BP bound) uses the "$r$-mixed" property with $r = n - \mathrm{polylog}(n)$ (derandomized via almost $k$-wise independence). If `TR99-004` proves all-subsets $s$-mixedness for $s = r - \mathrm{polylog}(r)$ in $\mathbf{P}$ (which could not be verified directly against the PDF due to sandbox network limits), that would already give $k = \mathrm{polylog}(r)$ (without full $\mathbb{F}_2$-degree $r$, which can be patched via Lemma 1). Even in that case, `PROOF.md` Theorem 1 achieves **$k = O(\log\log r)$** (exponentially smaller than $\mathrm{polylog}(r)$ and optimal up to a constant factor by Theorem 2(1)) with full degree $r$. Note also that `2611.30887` itself only cites Kabanets for the counting bound (Prop. 5.9) and gives $k = O(\sqrt{r})$ in `prop:explicit`.

---

## 2. Exact Verification of `arXiv:2404.17013` and `Li16` Citation

### 2.1 `thm:anmext-ce` (`nmext-const.tex` L159–236) & Theorem 4 (`introduction.tex` L58–60)
- **Theorem 4 (`introduction.tex` L58–60, verbatim):**
  > `There exists a constant $c>1$ such that for any $k\ge c\log n$, there exists an explicit construction of a $(k,O(1))$ affine non-malleable extractor with output length $1$.`
  And Table (`introduction.tex` L104): `Algorithm~\ref{alg:anmExt-ce} | O(\log n) | 1 | O(1)`.
- **`thm:anmext-ce` (`nmext-const.tex` L189–192, verbatim):**
  > `For every constant $\eps > 0$, there exists a constant $c>1$ such that for every large enough $n$, there exists a family of functions $\anmExt:\bin^n \to \bin$, such that for any affine source $X$ of min-entropy at least $k\ge m$, any affine tampering function $\mathcal{A}$ without fixed points, it holds that`
  > `\[ (\anmExt(X), \anmExt(\mathcal{A}(X))) \approx_{\eps} (U_1, \anmExt(\mathcal{A}(X))).\]`
- **Verification of the `k >= m` typo at `nmext-const.tex` L190:**
  - `k \ge m` at L190 is indeed a minor LaTeX notation typo for `k \ge c\log n`: `c > 1` is quantified at L190 and referenced in Case 2 at L234 (`Since $H(A) \ge c\log n$, it holds that $\anmExt(X\mid X') \approx_\eps U_1$`), matching Theorem 4 (`introduction.tex` L59).
  - Checking `alg:anmExt-ce` (`nmext-const.tex` L171–177) confirms both `m` and the required entropy threshold are $O(\log n)$ for any constant $\eps > 0$:
    - L171: `t = O(\frac{\log^2(1/\eps)}{\eps^2}) = O(1)` (for constant $\eps$).
    - L172–173: `\gamma = 2/5`, `D \le n^{C_{\ref{thm:linear-sre}}} = \mathrm{poly}(n)`, `B \le C_{\ref{thm:linear-sre}}\log^2(c_1) = O(1)`, `k_1 = c_1 \log n`.
    - L175: `\eps_1 = \frac{\eps}{24t^2(2D)^t} = \Omega(n^{-O(1)})`, so `a = O(\log(1/\eps_1)) = O(\log n)`.
    - L176: `\eps_2 = O(\frac{\eps}{48 t^2 B (2D)^t 2^{at}}) = \Omega(n^{-O(1)})`, so `\log(2Btn/\eps_2) = O(\log n)`. Thus `k_3 = O(2Bt(a+d+b+1) + (2Bt)^2\log(2Btn/\eps_2)) = O(\log n)` and `m = O(2Bt(a+d+b+1 + \log^3(2Bt+1)\log(2Btn/\eps_2))) = O(\log n)`.
    - Case 1 (L196) uses `H(X), H(X') \ge \max\{k_1, k_3 + tBm + ta\} = O(\log n)` (with `k_1 = c_1 \log n \ge \beta m` for `thm:linear-sre`), and Case 2 (L233–234) uses `H(X\mid X') \ge \max\{k_1, k_3 + tBm + ta\} = O(\log n)`.
- **Explicitness ($\mathrm{poly}(n)$-time):**
  - `prelim.tex` L14 defines *"explicit"* as computable by a polynomial-time algorithm, and `introduction.tex` L59 explicitly calls Theorem 4 an `explicit construction`.
  - Every subroutine of `alg:anmExt-ce` is polynomial-time: `LSRExt` (`thm:linear-sre`, L149–156, $D \le n^C, B = O(1)$), `AffineAdvGen` (`alg:affadvGen`, `advGen.tex` L88–121, using Bourgain `thm:BAExt`, asymptotically good linear code `Enc`, Vadhan `thm:avg-samp`, and `CGL21` `lemma:log_n_lext`), `AffineAdvCB` (`thm:AffineAdvCB`, `prelim.tex` L387–389, from `Li:FOCS:23`), and `Maj` on $D$ bits.
- **Other minor editorial typos observed in `nmext-const.tex`:**
  - L182: `r_{i,z}` (typo for `r_{i,j}`).
  - L204–207: `ta` (off by factor of 2 vs. $|\overline{\alpha}| \le 2ta$ since $|T_1 \cap T_2| \le t/2$ and 4 strings of length $a$ are fixed per $s \in T_1 \cap T_2$).
  - L209–210: dangling draft fragment (`Let T\subset \mathcal{R} ... if`) immediately before L212 (`by Definition~\ref{def:AffineAdvCB}`).
  None of these affect the correctness of Theorem 4 (`PROOF.md` Theorem 1 also provides an independent fallback using Theorem 2).

### 2.2 Theorem 2 (`introduction.tex` L49–51 & `nmext-polylog.tex` L135–217)
- **Theorem 2 (`introduction.tex` L49–51, verbatim):**
  > `There exists a constant $C>1$ such that for any $k\ge \log^C n$, there exists an explicit construction of a $(k, n^{-\Omega(1)})$ affine non-malleable extractor with output length $k^{\Omega(1)}$.`
  And Table (`introduction.tex` L102): `Algorithm~\ref{alg:anmExt-pe} | \polylog(n) | k^{\Omega(1)} | n^{-\Omega(1)}`.
- **`nmext-polylog.tex` L162–164 (verbatim):**
  > `There exists an explicit construction of an affine non-malleable extractor for entropy $k\ge \polylog(n)$ with output length $\Omega(k)$ and error $n^{\Omega(1)}$.`
- **Verification & typos in `nmext-polylog.tex`:**
  - `error n^{\Omega(1)}` at L163 is a sign typo for `n^{-\Omega(1)}` (the proof at L203, L206, L210, L213, L215 proves error `n^{-\Omega(1)}`, matching `introduction.tex` L50).
  - `output length \Omega(k)` at L145 & L163 reflects the commented-out `\LExt'` step at L151 & L157; without `\LExt'`, `\BFExt` outputs `m = \Omega(t) = k^{\Omega(1)}` bits (`thm:BFExt` `prelim.tex` L340–346, `thm:ac0-xor` `xor.tex` L9–16), matching `introduction.tex` L50. `PROOF.md` L53 already notes this accurately (`k_a^{\Omega(1)}` bits; take its first output bit).
  - All subroutines of `alg:anmExt-pe` (`thm:LExt-optimal-seedlength` `Li:FOCS:16` with $d = c_1\log n, D = n^{c_1}$; `AffineAdvGen`; `AffineAdvCB` `Li:FOCS:23`; `BFExt` `thm:ac0-xor`) are explicit $\mathrm{poly}(n)$-time.

### 2.3 Citation Error in `PROOF.md` L117 (`arXiv:1510.02521` for `Li16`)
- **Finding (CONFIRMED FALSE CITATION):** `PROOF.md` line 117 writes:
  > `pairing with the explicit polylogarithmic-entropy 2-source extractor of Chattopadhyay–Zuckerman / Li (CZ19 / Li16, arXiv:1510.02521, entropy (\log\log r)^{C_0}, output (\log\log r)^{\Omega(1)} \ge \log_2 M, error (\log r)^{-\Omega(1)} < 1/4)`
- **`arXiv:1510.02521` is NOT Xin Li (`Li16`):** Web search confirms `arXiv:1510.02521` is *"On the chromatic number of Latin square graphs"* by Nazli Besharati, Luis Goddyn, E. S. Mahmoodian, and M. Mortezaeefar.
- **Actual reference for `Li16`:** Xin Li, *"Improved Two-Source Extractors, and Affine Extractors for Polylogarithmic Entropy"*, **FOCS 2016** (pp. 168–177, DOI `10.1109/FOCS.2016.26`), **ECCC TR15-125** (`https://eccc.weizmann.ac.il/report/2015/125/`).
- **Parameters of `Li16` (`ECCC TR15-125`):** As recorded in `2404.17013/introduction.tex` L121 (Table: `\cite{Li:FOCS:16} | \polylog(n) | k^{\Omega(1)} | n^{-\Omega(1)}`) and confirmed by web search, `Li16` achieves polylogarithmic min-entropy $k \ge \log^{C_0} N$, output length $k^{\Omega(1)}$ (and up to $k$ in the non-strong case), and error $N^{-\Omega(1)}$. Note that `CZ19` alone only outputs 1 bit (`2404.17013/introduction.tex` L119), so Theorem 3a (`PROOF.md` L117) specifically requires `Li16` (`ECCC TR15-125` / FOCS 2016), not `CZ19`, and on $N = \lceil \log_2 r \rceil$-bit sources the parameters entropy $(\log\log r)^{C_0}$, output $(\log\log r)^{\Omega(1)} \ge \log_2 M$, and error $(\log r)^{-\Omega(1)} < 1/4$ match `Li16`.
