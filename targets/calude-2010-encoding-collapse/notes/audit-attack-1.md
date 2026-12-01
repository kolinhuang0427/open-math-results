# Blind Pro Gate 3 Adversarial Audit: `calude-2010-encoding-collapse`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-1.md` was **not** read)
- **Date (UTC):** `2026-12-01`
- **Target:** [`targets/calude-2010-encoding-collapse/`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/TARGET.md)
- **Verdict:** **PASS** (0 blocking defects; 3 minor non-blocking editorial nits in `PROOF.md`; 1 clerk hygiene warning on `notes/novelty-gate2-watch-6.md`)

---

## 1. Primary Source, Definitions, and Open-Status Audit

Checked [`tools/.arxiv_cache/eprint/1008.1667v1/sh.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1008.1667v1/sh.tex) verbatim against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/PROOF.md), [`notes/watch-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/notes/watch-4-prior-art.md), and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/notes/novelty-gate2-watch-6.md):

1. **Citation & Exact Statement:**
   - Authors & title (`sh.tex` `L72–88`): Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, *"Finite-State Complexity and the Size of Transducers"* (`arXiv:1008.1667v1`, *DCFS 2010* / *EPTCS* **31** (2010), 38–47; journal version *IJFCS* **23**(1) (2012), 37–50, *"State-Size Hierarchy for Finite-State Complexity"*).
   - **Section 5** (`\section{General computable encodings}`, `\label{sec-viisi}`, `L950`), **Open problem 3** (`\label{se-tatta}`, `L965–969`):
     > *"Does there exist $n \ge 1$ and a computable encoding $S_n$ such that [that], for all $k \ge 1$, $L^{S_n}_{\le n} = L^{S_n}_{\le n+k}$?"*
     (Echoed in Section 6 `L1118–1123`, accompanied by the unpublished TeX comment `%We believe that this is impossible.`)
   - `TARGET.md` quotes the problem statement accurately (silently correcting the doubled word `"that that"` in `sh.tex` `L967–968`).
2. **Exact Model Match (DGSM, $S$, $C_S$, $L^S_{\le m}$, $L^S_{=m}$, $L^S_{\exists_{\min} m}$):**
   - **DGSM (`sh.tex` `L218–270`, `L291–295`):** $T = (Q, q_0, \Delta) \in \mathcal{T}_{\mathrm{DGSM}}$ with $Q = \{1, \dots, |Q|\}$ ($|Q| \ge 1$), $q_0 = 1$, all states final, $\Delta : Q \times \{0, 1\} \to Q \times \{0, 1\}^*$, $T(\varepsilon) = \varepsilon$, $T(xa) = T(x) \cdot \pi_2(\Delta(\hat{\delta}(1, x), a))$, $\mathrm{size}(T) = |Q|$, identified with its transition function (so unreachable states are allowed and uniquely encoded in the standard encoding $D_{S_0}$, `L335–399`).
   - **Computable encoding vs. polynomial-time encoding (`sh.tex` `L272–299`, `L978–1051`, `L1103–1105`):** A *computable encoding* $S = (D_S, f_S)$ requires $D_S \subseteq \{0, 1\}^*$ decidable and $f_S : D_S \to \mathcal{T}_{\mathrm{DGSM}}$ a computable bijection (`L272–278`). *Polynomial-time encoding* (`L286–299`) is strictly separate — notably, the authors' own `Theorem \ref{se-tatta2}` (`L978–1031`) immediately following `Open \ref{se-tatta}` constructs a **non-polynomial-time** computable encoding (`L1033–1037`), and then handles polynomial-time encodings separately in `Corollary \ref{se-tatta3}` (`L1042–1051`). Thus `PROOF.md`'s $2^{O(|\sigma|)}$ computable encoding settles `Open \ref{se-tatta}` **verbatim as stated**, and `PROOF.md` `L87` properly discloses that the polynomial-time encoding variant remains open.
   - **Complexity & hierarchy (`sh.tex` `L448–489`):** $||(T^S_\sigma, p)||_S = |\sigma| + |p|$, $C_S(x) = \inf \{ |\sigma| + |p| : \sigma \in D_S,\; p \in \{0, 1\}^*,\; T^S_\sigma(p) = x \}$, $L^S_{\le m}$ = strings admitting a minimal description with $\mathrm{size}(T^S_\sigma) \le m$, $L^S_{=m} = L^S_{\le m} \setminus L^S_{\le m-1}$, $L^S_{\exists_{\min} m}$ = strings admitting a minimal description of exact size $m$. All match `PROOF.md` verbatim.
3. **Prior-Art & Honest Disclosures:**
   - `notes/watch-4-prior-art.md` confirms zero prior resolutions across 2010–Nov 2026 citers (`EPTCS` 1–7 citers, `IJFCS` 3–4 citers, `TCS` 25–31 citers, Kai Salomaa's & Tania K. Roblot's publication lists, Zenil 2020, Kozachinskiy–Shen, Calude–Staiger–Stephan, etc.), local repo/watchlist sweeps, GitHub, and Zenodo.
   - **Honest paywall disclosure (confirmed):** Full PDFs of the *IJFCS* **23**(1) (2012) VoR (`doi:10.1142/S0129054112400035`, S2 abstract checked), Roblot's 2011 MSc thesis (`hdl.handle.net/2292/6513`), and closed-access citing articles were not directly accessible.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

Independently checked every definition, case split, inequality, and computability claim in [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/PROOF.md) (`L1–87`):

1. **Partition of $\mathcal{T}_{\mathrm{DGSM}}$ (`L10–20`):**
   - Every 1-state DGSM has $Q = \{1\}$ and is uniquely determined by $(u, v) \in \{0, 1\}^* \times \{0, 1\}^*$ where $\Delta(1, 0) = (1, u)$ and $\Delta(1, 1) = (1, v)$.
   - Splitting on $v \neq \varepsilon$ ($\mathcal{T}_1^{\mathrm{rem}}$), $v = \varepsilon \wedge u \neq \varepsilon$ ($\mathcal{T}_1^{\mathrm{solo}}$), and $v = \varepsilon \wedge u = \varepsilon$ ($\{H_\varepsilon\}$) partitions $\mathcal{T}_1$ disjointly; adjoining $\mathcal{T}_{\ge 2} = \{T : \mathrm{size}(T) \ge 2\}$ yields an exact 4-way disjoint partition of $\mathcal{T}_{\mathrm{DGSM}}$. **Sound.** *(Minor typo on `L14`: says `"three"` before listing `1..4`.)*
2. **Reachable 2-State Identity $T'_1$ and Enumeration of $\mathcal{T}_{\ge 2}$ (`L26–34`):**
   - $T'_1$ with $\Delta'_1(1, b) = (2, b)$, $\Delta'_1(2, b) = (1, b)$ has $\mathrm{size}(T'_1) = 2$, both states reachable from state $1$, and computes $T'_1(x) = x$ for all $x \in \{0, 1\}^*$. (Remark: because all constructed witnesses in $\mathcal{T}_1 \cup \{T'_1\}$ are trim/accessible, the exact same construction would also work unchanged if $\mathcal{T}_{\mathrm{DGSM}}$ were restricted to accessible DGSMs.)
   - Because $S_0 = (D_{S_0}, f_{S_0})$ is a computable bijection (`sh.tex` `L380–399`) and $\mathcal{T}_{\ge 2} \setminus \{T'_1\}$ is infinite and decidable from $D_{S_0}$, enumerating $T'_2, T'_3, \dots$ in shortlex order of their unique $D_{S_0}$ codes yields a computable bijection $i \mapsto T'_i$ ($\mathbb{N}_{\ge 1} \xrightarrow{\sim} \mathcal{T}_{\ge 2}$).
   - Assigning $f_{S_1}^{-1}(T'_i) = \texttt{1}^{i+4}\texttt{0}$ gives code length $i + 5 \ge 6$. **Sound.**
3. **Lemma 1 (`L36–45`):**
   - **Bounds:** For any $x \in \{0, 1\}^+$, since $T'_i(\varepsilon) = \varepsilon \neq x$ (`sh.tex` `L253`), every witness $(i, p)$ with $T'_i(p) = x$ satisfies $i \ge 1$ and $|p| \ge 1$, so $i + 5 + |p| \ge 7$. Conversely, $(T'_1, x)$ witnesses $T'_1(x) = x$ with cost $1 + 5 + |x| = 6 + |x|$. Hence $7 \le C_{\ge 2}(x) \le 6 + |x|$. **Exact.**
   - **Computability:** Searching all pairs $(i, p)$ with $1 \le i \le |x|$ and $1 \le |p| \le |x| + 1 - i$ is finite and computes $C_{\ge 2}(x)$ exactly. *(Nit on `L42`: writes $1 \le i \le |x| + 1$, where $i = |x| + 1$ yields the empty range $1 \le |p| \le 0$ — harmlessly conservative and exact.)*
   - **Level-set cardinality:** $A_6 = \emptyset$ since $C_{\ge 2}(x) \ge 7$. For $L \ge 7$, every $x \in A_L$ equals $T'_i(p)$ for at least one $(i, p)$ with $i \ge 1$, $|p| \ge 1$, and $i + 5 + |p| = L$, i.e., $1 \le i \le L - 6$ and $|p| = L - 5 - i$. Counting all such pairs $(i, p)$ gives the exact worst-case bound
     $$|A_L| \le \sum_{i=1}^{L-6} 2^{L-5-i} = \sum_{r=1}^{L-6} 2^r = 2^{L-5} - 2 < 2^{L-4}.$$
     **100% airtight.**
4. **Lemma 2 (`L51–70`):**
   - **Pairwise disjointness of the 4 domain pieces:** $\{\texttt{0}\}$ (length $1$), $D_{\mathrm{solo}} \subseteq \texttt{00}\{0, 1\}^{\ge 3}$ (length $L - 2 \ge 5$), $\texttt{01}\{0, 1\}^*$ (length $\ge 2$), and $\texttt{1}^{\ge 5}\texttt{0}$ (length $\ge 6$) are strictly pairwise disjoint (and omit $\varepsilon$).
   - **Bijectivity:**
     - $\{\texttt{0}\} \leftrightarrow \{H_\varepsilon\}$: trivial.
     - $D_{\mathrm{solo}} \leftrightarrow \mathcal{T}_1^{\mathrm{solo}}$: Lemma 1(1) gives $\{0, 1\}^+ = \bigsqcup_{L \ge 7} A_L$; Lemma 1(2) gives $|A_L| < 2^{L-4}$, so $\mathrm{bin}_{L-4}(j) \in \{0, 1\}^{L-4}$ is well-defined and injective on $0 \le j < |A_L|$, and distinct $L \ge 7$ map to distinct lengths $L - 2 \ge 5$.
     - $\texttt{01}\{0, 1\}^* \leftrightarrow \mathcal{T}_1^{\mathrm{rem}}$: shortlex rank $k$ of $w_k \in \{0, 1\}^*$ composed with the explicit computable ordering of $\{0, 1\}^* \times \{0, 1\}^+$ by $|u| + |v| = s \ge 1$ (each shell has finite size $s \cdot 2^s$, tie-broken by shortlex on $u$, then $v$).
     - $\texttt{1}^{\ge 5}\texttt{0} \leftrightarrow \mathcal{T}_{\ge 2}$: $i = |\sigma| - 5 \ge 1 \mapsto T'_i$.
   - **Decidability of $D_{S_1}$ & computability of $f_{S_1}$ (`L63–68`):** Every branch terminates finitely. In the $\texttt{00}$-branch (`L67`), given $|\sigma| \ge 5$, $L = |\sigma| + 2 \ge 7$, $j = \mathrm{int}(\sigma[2:], 2)$, enumerating all pairs $(i, p)$ with $1 \le i \le L - 6$ and $1 \le |p| \le L - 5 - i$ (exact $|p| = L - 5 - i$ suffices), discarding any empty output $T'_i(p) = \varepsilon$, and retaining those with $C_{\ge 2}(T'_i(p)) = L$ produces the exact finite set $A_L$ in shortlex order, decides $j < |A_L|$, and outputs $H_{x_{L, j}}$. *(Nit on `L67`: discarding $T'_i(p) = \varepsilon$ before calling $C_{\ge 2}$ is implicit from Lemma 1(2)'s definition $A_L \subseteq \{0, 1\}^+$ and is explicitly enforced in both verification scripts.)* **100% sound.**
5. **Main Theorem (`L76–87`):**
   - **$x = \varepsilon$:** $(H_\varepsilon, \varepsilon)$ has code $\texttt{0}$ and cost $1 + 0 = 1$. Every $\sigma \in D_{S_1} \setminus \{\texttt{0}\}$ has $|\sigma| \ge 2$ (lengths $\ge 5, \ge 2, \ge 6$), and $(\texttt{0}, p)$ with $|p| \ge 1$ has cost $\ge 2$. Hence $C_{S_1}(\varepsilon) = 1$, uniquely attained by $(H_\varepsilon, \varepsilon)$ with $\mathrm{size}(H_\varepsilon) = 1$.
   - **$x \in \{0, 1\}^+$:** Let $L := C_{\ge 2}(x) \ge 7$. Then $x = x_{L, j} \in A_L$, so $|\sigma_x| = |f_{S_1}^{-1}(H_x)| = 2 + (L - 4) = L - 2$. Since $H_x(\texttt{0}) = x$, the 1-state description $(H_x, \texttt{0})$ has size $(L - 2) + 1 = L - 1$. Therefore $C_{S_1}(x) \le L - 1 < L = C_{\ge 2}(x)$. Every description $(T'_i, p')$ with $\mathrm{size}(T'_i) \ge 2$ has size $i + 5 + |p'| \ge C_{\ge 2}(x) = L > C_{S_1}(x)$, so **no** transducer of size $\ge 2$ can attain $C_{S_1}(x)$. Since $C_{S_1}(x)$ is the infimum of a non-empty subset of $\mathbb{N}$, it is attained, and **every** attaining minimal description has $\mathrm{size}(T) = 1$ (whether $(H_x, \texttt{0})$ or an even shorter 1-state description from $\mathcal{T}_1^{\mathrm{rem}}$ or $\mathcal{T}_1^{\mathrm{solo}}$).
   - **Consequences (`L5–6`, `L85`):** Every $x \in \{0, 1\}^*$ belongs to $L^{S_1}_{\le 1}$, so $L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0, 1\}^*$ for all $k \ge 1$, and because *no* string admits *any* minimal description with $\ge 2$ states, $L^{S_1}_{=m} = L^{S_1}_{\exists_{\min} m} = \emptyset$ for all $m \ge 2$. **100% airtight.**

---

## 3. Direct Execution & AST Audit of Verification Scripts

Executed both scripts directly in `.venv/bin/python` and ran an independent AST audit on both:

1. **[`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/verify.py) (`530` lines):**
   - **Raw execution:** Exit code `0` (`26.29s` wall, `20.80s` user):
     - `Suite 0 PASS` (`200` valid $D_{S_0}$ transducers of length $\le 13$ round-tripped; $T'_1(x) = x$ for all $|x| \le 5$).
     - `Suite 1 PASS` ($2^{L-5}-2 < 2^{L-4}$ for $L = 7..100$; exact $|A_L|$ for $L = 6..13$: `0, 2, 4, 8, 16, 32, 64, 128`).
     - `Suite 2 PASS` (`1,284` distinct $D_{S_1}$ codes of length $\le 11$ round-tripped with `0` collisions + extra 1- and 2-state DGSMs).
     - `Suite 3 PASS` (`eps` + all `126` strings of length `1..6` + `3` longer strings: verified $(H_x, \texttt{0})$ has cost $L - 1$ and no $(\ge 2)$-state $(T'_i, p)$ achieves cost $\le L - 1$).
     - Final line: `ALL VERIFICATION SUITES PASS`.
   - **AST & logic audit:** `imports: [(20, "collections:['deque']")]` (unused import, harmless), `floats: []`, `true_div(/): []`, `flagged_calls: []`. Verified exact loop bounds in `C_ge_2` (`L333`: `max_i = best - 7` is exact for strictly improving on `best = 6 + len(x)`), `compute_A_L` (`L362`: filters out `out == ""`), and `suite3` (`L513`: `range(1, L - 5)` covers all $i \le L - 6$).
2. **[`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/notes/indep_check_check-1.py) (`562` lines):**
   - **Raw execution:** Exit code `0` (`1.79s` wall, `1.33s` user):
     - `[1]` `60` valid $D_{S_0}$ strings of length $\le 11$ round-tripped.
     - `[2]` $T'_1(x) = x$ on all $\le 8$-bit inputs; $T'_2..T'_{12}$ match brute-force $D_{S_0}$.
     - `[3]` Exact $|A_L|$ for $L = 6..13$ (`0, 2, 4, 8, 16, 32, 64, 128`); all `126` strings of length `1..6` satisfy $7 \le C_{\ge 2}(x) \le 6 + |x|$ and $x \in A_{C_{\ge 2}(x)}$.
     - `[4]` `1,284` strings in $D_{S_1}$ ($\le 11$ bits) round-tripped cleanly with `0` collisions.
     - `[5]` Exhaustively searches **all** `1,284` codes in $D_{S_1}$ of length $\le 11$ (all 4 partition classes) to compute the exact true $C_{S_1}(x)$ and **all** minimal descriptions for $\varepsilon$ and all `62` nonempty strings of length `1..5`, confirming every minimal description has `size == 1`.
     - Final line: `ALL CHECKS PASSED`.
   - **AST audit:** `imports: []`, `floats: []`, `true_div(/): []`, `flagged_calls: []`. Completely clean pure integer arithmetic.

---

## 4. Non-Blocking Nits & Clerk Warning

- **Non-blocking editorial nits in `PROOF.md`:**
  1. `PROOF.md` `L14`: says *"Partition $\mathcal{T}_{\mathrm{DGSM}}$ into three pairwise disjoint classes:"* before listing **four** classes (`1..4`, matching `L20`). Should read `"four"`.
  2. `PROOF.md` `L42`: writes $1 \le i \le |x| + 1$ (where $i = |x| + 1$ gives the empty range $1 \le |p| \le 0$); tightening to $1 \le i \le |x|$ is cleaner.
  3. `PROOF.md` `L67`: explicitly stating *"ignoring any empty output $T'_i(p) = \varepsilon$"* (and using exact $|p| = L - 5 - i$) before calling $C_{\ge 2}(T'_i(p))$ makes the pseudocode match `Lemma 1(2)` and `verify.py` `L362` even more transparently.
- **Important warning for `@clerk` (do NOT copy errors from `notes/novelty-gate2-watch-6.md` into `RESULTS.md`):**
  [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/calude-2010-encoding-collapse/notes/novelty-gate2-watch-6.md) (`L7–8, L19–20`) contains five factual errors in its own summary header (none affecting the novelty sweep itself):
  1. Writes `"Arto Salomaa"` instead of **Kai Salomaa** (`sh.tex` `L80`).
  2. Conflates the title of `arXiv:1008.1667v1` (*"Finite-State Complexity and the Size of Transducers"*, *EPTCS* **31** (2010) / *IJFCS* **23**(1) (2012) 37–50 *"State-Size Hierarchy for Finite-State Complexity"*) with the separate *TCS* 412 / CDMTCS-374 paper (*"Finite State Complexity"*) and writes `pp. 37–52`.
  3. Writes `"Section 10"` instead of **Section 5** (`\label{sec-viisi}`).
  4. Falsely states `"specifically C_{S_1}(x) = 1 for every x in {0,1}^*"` (impossible for any injective encoding; in reality $C_{S_1}(\varepsilon) = 1$ while $C_{S_1}(x) \le C_{\ge 2}(x) - 1$, and what equals $1$ is the **state size** $\mathrm{size}(T) = 1$ of every minimal description).
  5. Writes `"2011 PhD thesis"` instead of **2011 MSc thesis** (`hdl.handle.net/2292/6513`).

  Use `TARGET.md`, `PROOF.md`, and `notes/watch-4-prior-art.md` (all verified accurate) when drafting `RESULTS.md`.
