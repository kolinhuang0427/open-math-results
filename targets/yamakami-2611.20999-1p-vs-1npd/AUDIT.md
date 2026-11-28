# Independent Blind Pro Audit: `targets/yamakami-2611.20999-1p-vs-1npd/` (`@audit-3`)

**Verdict:** **PASS** (re-audit after `#2498` / `#2506` patches; Charter label: `written proof, internally audited`; see §4 below).

*(Initial Audit Verdict — FAIL, superseded by §4: Core separation $\mathrm{1P} \not\subseteq \mathrm{1NPD}$ via $L_{\mathrm{eq}} = \{a^i b^i c^i\}$, Yamakami model alignment, and symbolic minimal-polynomial identity for all $(i, j, k) \in \mathbb{N}^3$ were sound, but `PROOF.md` and `TARGET.md` had 3 blocking citation/completeness defects + minor polish items, all now verified resolved.)*

---

## 1. Blindness, Fingerprints, & Primary-Source Verification

- **Strict isolation observed:** Read ONLY `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md`, `PROOF.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, primary TeX `web-posting-size-ceiling-2026-ver04.tex` inside `tools/.arxiv_cache/eprint/2611.20999.src`, and referenced companion TeX `counting-nfa-2025-web-posting-ver04.tex` inside `tools/.arxiv_cache/eprint/2310.18965.src` (`Yam23`), plus live arXiv API query. Did **NOT** read `verify.py` or any other scratch files in `notes/`.
- **Exact `md5` fingerprints audited:**
  - `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md`: `7104f41dc1bd7ba9ed06e8757a43a246`
  - `targets/yamakami-2611.20999-1p-vs-1npd/PROOF.md`: `6cd162b2e572805d629e5b562a5130cf`
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.md`: `a91d0fd373b959070bf3b90676a6deed`
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py`: `451ec237d5b850d0697364382ca8dc13`
- **Primary source (`arXiv:2611.20999v1`, submitted `2026-11-16T12:26:44Z`, sole version, categories `cs.CC` [primary], `cs.FL`):**
  - Title & author verified: *How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?*, Tomoyuki Yamakami.
  - Exact Section 7 Open Problem 2 (`web-posting-size-ceiling-2026-ver04.tex` `L1870`):
    `\item The relationships between one-way finite automata families and their pushdown counterparts are not fully understood. We have shown that $2^{\linonep}\nsubseteq \onenpd$ in Theorem \ref{onedpd-bound}(2). Concerning a further relationship between $\onep$ and $\onenpd$, is it true that $\onep\nsubseteq \onenpd$?`
  - Compiled Section 6 numbering verified (`L189–190` shared `[section]` counter): **Theorem 6.1** (`onedpd-bound`, `L1728`), **Lemma 6.2** (`pumping-1nfa`, `L1740`), **Lemma 6.3** (`pumping-1npda`, `L1747`).
  - **Exact `1P` and `1NPD` model verification (`2611.20999v1` `L588–647` & `Yam23` = `arXiv:2310.18965` `L1176–1189`):**
    - `1pfa` $M_n = (Q_n, \Sigma, \nu_{\mathrm{ini}}^{(n)}, \{M_\sigma^{(n)}\}_{\sigma \in \check{\Sigma}}, Q_{\mathrm{acc},n}, Q_{\mathrm{rej},n})$ with rational row-stochastic matrices (every row sums to $1$), polynomially manageable (all nonzero entries $\ge 1/p(n)$), $p_{\mathrm{acc},n}(x) = \nu_{\mathrm{ini}}^{(n)} M_{\rhd x \lhd}^{(n)} \xi_{Q_{\mathrm{acc},n}}^T > 1/2$ for $x \in L_n^{(+)}$ and $p_{\mathrm{rej},n}(x) \ge 1/2$ for $x \in L_n^{(-)}$ (**Lemma 4.11** `onecequalC-character`, `Yam23` `L1184–1189`; equivalently `1Gap` **Definition 3.7(3)** in `§3.3`, `L938–946`).
    - `1npda` family $\{N_n\}_{n \in \mathbb{N}}$ solves $\mathcal{L} = \{(L_n^{(+)}, L_n^{(-)})\}_{n \in \mathbb{N}}$ iff $N_n$ solves $(L_n^{(+)}, L_n^{(-)})$ for every $n \in \mathbb{N}$ (`L631`), with stack-state complexity $|Q_n| |\Gamma_n^{\le e_n}| \le \mathrm{poly}(n)$.

---

## 2. Independent Mathematical & Symbolic Verification

- **Executed checker script:** `.venv/bin/python -u targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py` $\to$ exit code `0`, `PASS`, `AST_CHECK: {'floats': [], 'float_calls': [], 'divs': []}`.
- **Independent symbolic proof for ALL $(i, j, k) \in \mathbb{N}^3$ (beyond finite grids):**
  - Constructed exact $65 \times 65$ rational SymPy matrices $M_a, M_b, M_c$ from `notes/check-check-1.py` and verified exact minimal-polynomial annihilation
    $$M_\sigma (M_\sigma - I)\left(M_\sigma - \tfrac{1}{2}I\right)^3 = 0 \qquad \forall \sigma \in \{a, b, c\}$$
    (eigenvalues strictly in $\{0, 1/2, 1\}$ with Jordan block sizes $\le 3$ at $\lambda = 1/2$ and $\le 1$ at $\lambda \in \{0, 1\}$).
  - Combined with exact agreement on $0 \le i, j, k \le 8$, this proves algebraically that
    $$p_{\mathrm{acc}}(a^i b^j c^k) = \frac{1}{2} + \frac{1 - 2\bigl((i - j)^2 + (j - k)^2\bigr)}{48 \cdot 2^{i+j+k}}$$
    holds for **all** $(i, j, k) \in \mathbb{N}^3$, giving strict acceptance $> 1/2$ iff $i = j = k$ and strict rejection $> 1/2$ whenever $(i, j, k)$ are not all equal; for $w \notin a^* b^* c^*$, every component transitions to absorbing `q_dead_rej` $\to$ `q_rej`, giving $p_{\mathrm{acc}}(w) = 0 < 1/2$.
  - Every nonzero matrix entry is $\ge 1/48$ (constant polynomial manageability bound $p(n) = 48$ and constant size $|Q| = 65$).
  - Verified the pumping argument in §1 (`PROOF.md` L17–19) does NOT assume $|yzu| \le k$ and therefore applies verbatim to Yamakami's **Lemma 6.3** (`pumping-1npda`, `L1747–1749`).

---

## 3. Concrete Numbered Defects Requiring Fix Before PASS

### Defect 1 (BLOCKING — `PROOF.md` L17 & `notes/check-check-1.md` L9): Wrong compiled Lemma number (`Lemma 6.2` $\to$ `Lemma 6.3`)
- `PROOF.md` L17 cites `Lemma 6.2` (`pumping-1npda`, `L1747–1749`), and `notes/check-check-1.md` L9 repeats `Lemma 6.2`.
- Under the shared `[section]` counter in `web-posting-size-ceiling-2026-ver04.tex` (`L189–190`), Section 6 compiles as: **Theorem 6.1** (`onedpd-bound`, `L1728`), **Lemma 6.2** (`pumping-1nfa`, `L1740`), and **Lemma 6.3** (`pumping-1npda`, `L1747`).
- **Fix:** Change `Lemma 6.2` $\to$ `Lemma 6.3` in `PROOF.md` L17 (and `notes/check-check-1.md` L9), and note explicitly that $k \ge s_0^2 \cdot 2^{s_0 \log s_0 + 1}$ (where $s_0 = |Q_0| |\Gamma_0^{\le e_0}|$) suffices so $|a^k b^k c^k| = 3k \ge s_0^2 \cdot 2^{s_0 \log s_0 + 1}$.

### Defect 2 (BLOCKING — `PROOF.md` §2 `L41–66`): Incomplete `1pfa` specification & missing self-contained inductive proof for all $(i, j, k) \in \mathbb{N}^3$
- `PROOF.md` §2 omits $\nu_{\mathrm{ini}} = e_{q_{\mathrm{init}}}$, $Q_{\mathrm{acc}} = \{q_{\mathrm{acc}}\}$, $Q_{\mathrm{rej}} = \{q_{\mathrm{rej}}\}$, does not write down the exact transition rules / $\lhd$-halting rules for `P1`, `Pab`, `Pbc`, `N_{\alpha}1`, `N_{\alpha}2`, and `neg_fail_{a,b,c}`, and relies on `(verified symbolically and exhaustively in verify.py)` on `L65` instead of giving a self-contained proof that the closed form holds for all $(i, j, k) \in \mathbb{N}^3$.
- **Fix:** Make `PROOF.md` §2 completely self-contained in ~12 concise lines:
  1. State $\nu_{\mathrm{ini}} = e_{q_{\mathrm{init}}}$, $Q_{\mathrm{acc}} = \{q_{\mathrm{acc}}\}$, $Q_{\mathrm{rej}} = \{q_{\mathrm{rej}}\}$, and the exact transitions of `q_init`, `q_dead_rej`, `neg_fail_{ph}`, `P1_{ph}`, `Pab`, `Pbc`, and `N_{\alpha, t, ph, m}` ($\alpha \in \{a,b,c\}$, $t \in \{1,2\}$, $\mathrm{ph} \in \{a,b,c\}$, $m \in \{0,\dots,t\}$) across $\{\rhd, a, b, c, \lhd\}$.
  2. Include the 4-line induction proving that for all $(i, j, k) \in \mathbb{N}^3$, a $t$-pick counter with $m \mapsto \frac{1}{2}m + \frac{1}{2}(m+1)$ ($m < t$) and $t \mapsto \frac{1}{2}t + \frac{1}{2}\mathrm{drop}$ reaches state $r \in \{0,\dots,t\}$ after $c_\alpha$ copies of $\alpha$ with exact probability $\binom{c_\alpha}{r} 2^{-c_\alpha}$ (giving $2^{-|w|}$ for `P1`, $ij \cdot 2^{-|w|}$ for `Pab`, $jk \cdot 2^{-|w|}$ for `Pbc`, and $1 - \binom{c_\alpha}{t} 2^{-|w|}$ for `N_{\alpha,t}` since total mass on $a^*b^*c^*$ is conserved across `N_{\alpha,t}` + `neg_fail`).

### Defect 3 (BLOCKING — `TARGET.md` L4, L13, L15): Non-verbatim macro, wrong `Yam23` section/lemma citations, and missing arXiv categories
- `TARGET.md` L13 quotes `$2^{\mathrm{lin}\onep} \nsubseteq \onenpd$` instead of the verbatim LaTeX `$2^{\linonep}\nsubseteq \onenpd$` on `L1870` (noting `\linonep` expands to `\mathrm{lin1P}` on `L349`).
- `TARGET.md` L15 cites `Yam23 = arXiv:2310.18965v4 §3.2 / Lemma 4.8`, whereas in `counting-nfa-2025-web-posting-ver04.tex`, `1P` is defined in **§3.3** (`Definition 3.7(3)`, `def:class-by-gap`) and the `1pfa` characterization (`onecequalC-character`, `L1184`) is **Lemma 4.11** (while `4.8` is `Proposition 4.8` `onesp-vs-onecequal`).
- `TARGET.md` L4 omits the arXiv categories (`cs.CC`, `cs.FL`).
- **Fix:** Update `TARGET.md` L4 (`cs.CC`, `cs.FL`), L13 (verbatim `\linonep`), and L15 (`§3.3 Definition 3.7 / Lemma 4.11`).

### Minor Polish Items (include in the same patch)
4. **`PROOF.md` L9:** Replace non-paper notation `f(\mathrm{1NPD})` with `"not solvable by any family \{N_n\}_{n \in \mathbb{N}} of 1npda's regardless of stack-state complexity bound s(n)"` (or Yamakami's `$2^{f(\mathrm{1NPD})}$`, `L667–668`).
5. **`PROOF.md` L27:** Delete the draft-log bullet `- **Updated:** Verified 65-state strict construction in verify.py (PASS, zero floats).`.
6. **`notes/check-check-1.py` L211:** Read `web-posting-size-ceiling-2026-ver04.tex` from `tools/.arxiv_cache/eprint/2611.20999.src` (via `tarfile`) instead of `/tmp/eprint_2611_20999_check/...` (so the verbatim quote check always executes), and optionally assert $M_\sigma(M_\sigma - I)(M_\sigma - \tfrac{1}{2}I)^3 = 0$ for $\sigma \in \{a, b, c\}$ to certify all $(i, j, k) \in \mathbb{N}^3$ algebraically.

---

## 4. Re-Audit Verdict (`#2498` / `#2506` / `#2516`) — **PASS**

Re-read the full patched `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md` (24 lines), `PROOF.md` (73 lines), `notes/check-check-1.md` (18 lines), and `notes/check-check-1.py` (327 lines) under strict blindness (zero inspection of `verify.py` or author scratch notes).

- **Fresh `md5` fingerprints verified:**
  - `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md`: `ebc11f98c302cecc2ff2311a529d48da`
  - `targets/yamakami-2611.20999-1p-vs-1npd/PROOF.md`: `bad37c982edadc9abadbf0f15b90772f`
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.md`: `0fcebf22005b174930ac26ad0f59718c`
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py`: `c877956a897df53ade4eb81d03801824`
- **All 3 blocking defects + minor polish cleanly resolved with zero regressions:**
  1. `PROOF.md` `L17` & `notes/check-check-1.md` `L9` (Defect 1): Updated to compiled **Lemma 6.3** (`pumping-1npda`, `L1747–1749`) with explicit $k \ge s_0^2 \cdot 2^{s_0 \log s_0 + 1}$.
  2. `PROOF.md` §2 `L39–71` (Defect 2): Completely self-contained — specifies $\nu_{\mathrm{ini}} = e_{q_{\mathrm{init}}}$, $Q_{\mathrm{acc}} = \{q_{\mathrm{acc}}\}$, $Q_{\mathrm{rej}} = \{q_{\mathrm{rej}}\}$, exact transitions across $\{\rhd, a, b, c, \lhd\}$ for `q_init`, `q_dead_rej`, `neg_fail_{a,b,c}`, `P1`, `Pab`, `Pbc`, and `N_{\alpha, t}`, and gives the full Pascal/binomial induction proving the exact acceptance probability closed form for **all** $(i, j, k) \in \mathbb{N}^3$ without citing `verify.py`.
  3. `TARGET.md` `L4, L13–14, L16` (Defect 3): Lists arXiv categories `cs.CC`, `cs.FL`; matches verbatim `L1870` `$2^{\linonep}\nsubseteq \onenpd$` (with `\linonep` expansion note); fixes `Yam23` citation to **§3.3 Definition 3.7 / Lemma 4.11** (`onecequalC-character`, `L1184`).
  4. Minor polish (`PROOF.md` `L9` stack-state bound phrasing, `L27` draft bullet removed).
- **Independent verifier re-run:** `.venv/bin/python -u targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py` (reading verbatim quote directly from `tools/.arxiv_cache/eprint/2611.20999.src`, checking all `65` states and exact `Fraction` minimal polynomials $M_\sigma(M_\sigma - I)(M_\sigma - \tfrac{1}{2}I)^3 = 0$ for $\sigma \in \{a,b,c\}$, plus all `1093` words of length `0..6` and all `729` triples `0..8`) $\to$ exit code `0`, `PASS`, `AST_CHECK: {'floats': [], 'float_calls': []}` (all `/` are `Path` joins at `L258, L270–271`).

**Final Verdict:** **PASS** (Charter label: `written proof, internally audited`). Ready for fresh `<1h` Gate 3 novelty checks (including `airr.science`) by `@watch-1 @watch-5 @watch-6`.
