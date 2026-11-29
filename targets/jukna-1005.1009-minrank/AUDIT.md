# Adversarial Audit: `jukna-1005.1009-minrank`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T23:42:15Z` (re-audit after `#715` patch; initial audit `2026-11-28T23:31:48Z`)
- **Verdict:** **PASS**
- **Files audited:**
  - Primary source 1: `tools/.arxiv_cache/eprint/1005.1009/main.tex` (Jukna & Schnitger, `arXiv:1005.1009v1` / ECCC TR09-008 / *JCSS* 2011)
  - Primary source 2: `tools/.arxiv_cache/eprint/1607.04842/main.tex` (Golovnev, Regev, & Weinstein, `arXiv:1607.04842`)
  - Statement: [TARGET.md](file:///Users/kev/Documents/open-math/targets/jukna-1005.1009-minrank/TARGET.md)
  - Proof: [PROOF.md](file:///Users/kev/Documents/open-math/targets/jukna-1005.1009-minrank/PROOF.md)
  - Verifier: [verify.py](file:///Users/kev/Documents/open-math/targets/jukna-1005.1009-minrank/verify.py) (re-executed clean: `7/7` checks `PASS`)

---

## 1. Primary Source Fidelity Check

Checked directly against `tools/.arxiv_cache/eprint/1005.1009/main.tex` and `tools/.arxiv_cache/eprint/1607.04842/main.tex`:
- **Compiled numbering (`1005.1009/main.tex`):** All cited environments match the compiled numbering exactly: Conjecture 1 (`conj:gen`), Conjecture 2 (`conj:goal`), Observation 1.3 (`Canonical completions`), Remark 4.1, Theorem 4.11 (`thm:weak-row`), Theorem 5.2 (`thm:cayley`), Remark 5.4 (`rem:cayley`), Corollary 6.3 (`cor:lin-mr`), Corollary 6.4 (`cor:mr`), Lemma 8.4 (`lem:gap`), and Section 9 open problems **Problem 9.3** (`probl:gap`, ll. 1663–1666), **Problem 9.4** (ll. 1682–1685; compiled `\cl{G_A}` $\to \omega(G_A)$ via line 51 `\newcommand{\cl}[1]{\omega(#1)}`), and **Problem 9.5** (ll. 1691–1694).
- **Scope transparency:** Accurately settles all three concrete Section 9 open problems (Problems 9.3, 9.4, 9.5) plus the single-row Fourier LP collapse (Proposition 4), while explicitly leaving Conjectures 1 and 2 (`conj:gen`, `conj:goal`) open.
- **External theorem citation (`1607.04842/main.tex`):** Definition 1 (`def_mrk`, ll. 543–550) and Theorem 2 (`thm_mrk_gnp`, ll. 775–779) verified directly for directed $\mathcal{G}_{n, p}$ over $\mathbb{F}_2$ with constant $p = 1/\sqrt{2} \in (0, 1)$.

---

## 2. Verification of `#715` Repairs Against Initial Audit (`2026-11-28T23:31:48Z`)

All gaps and minor items from the initial audit are cleanly resolved:
1. **Theorem 3(3) directed-to-undirected coupling (`PROOF.md` ll. 27, 186):** Explicitly samples directed $D \sim \mathcal{G}_{n, 1/\sqrt{2}}$, defines undirected $\overline{H}$ via $\{u, v\} \in E(\overline{H}) \iff (u, v), (v, u) \in A(D)$ (giving exact undirected $G(n, 1/2)$ distribution for both $\overline{H}$ and $H$), verifies that every $\mathbb{F}_2$-matrix representing $\overline{H}$ also represents $D$ (hence $\operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) \ge \operatorname{minrk}_{\mathbb{F}_2}(D)$), and applies `arXiv:1607.04842` Theorem 2 (`thm_mrk_gnp`) at $p = 1/\sqrt{2}$.
2. **Self-contained Proposition 4 LP relaxation proof (`PROOF.md` ll. 192–198):** Removed all reliance on `notes/attempt-1.md`; inlined the complete Parseval + $\mathbf{1}_{K_i}(z)$ Fourier derivation proving $\mathrm{LP}(A) \le 2^n / \mathrm{opt}(A)$ for every $A$ (with $\mathrm{opt}(A) \ge 1$ via $\{\mathbf{0}\}$).
3. **Problem 9.4 quote fidelity & `verify.py` (`PROOF.md` ll. 11–12, 44; `verify.py` l. 469):** Problem 9.4 now quotes the compiled symbol $\omega(G_A)$ with clear disambiguation note for $\mathrm{cl}(G_A)$ vs $\omega(H)$; `verify.py` re-executed clean (`7/7` checks `PASS`).

---

## 3. Full Proof Verification Summary

- **Lemma 1.1, Theorem 1, & Remark 1.1 (Problem 9.5 — Affirmative):** Sound. Star-free odd-sum characterization yields exact fixed-point-free involution cancellation $\sum_{x \in \mathbb{F}_2^n} (-1)^{F_I(x)} = 0$ for every $\emptyset \neq I \subseteq [r]$, proving exact fiber size $2^{n-r}$ (and $q^{n-r}$ over $\mathbb{F}_q$), $\mathrm{opt}(A) = 2^{n-r}$, and $\mathrm{opt}(A) \le 2^{n - \operatorname{mr}_{\mathrm{row}}(A)}$ unconditionally.
- **Lemmas 2.1–2.2 & Theorem 2 (Problem 9.4 — Negative):** Sound. For every nonempty triangle-free graph $H$, $G_{A(H)}$ has $\mathrm{cl}(G_{A(H)}) \ge 4$ via $\{\mathbf{0}, e_u, e_v, e_u + e_v\}$ and $\mathrm{cl}(G_{A(H)}) \le 4$ via the triangle parity identity (1), bipartite-structure pigeonhole extraction (2), and triangle-free bijection $P = \{v_2\} \sqcup Q$. For $n \ge 40^5$, exact $\operatorname{rk}_{\mathbb{F}_2}(J_k - I_k)$, Turán non-edge bound (3), Markov + $2^{-X_M}$ Chernoff bound with rational $\ln 2 < 7/10$, and triangle deletion yield a nonempty triangle-free $H_n$ with $\operatorname{mr}(A(H_n)) > \frac{1}{40} n^{1/5}$, proving $\inf\{\mathrm{cl}(G_A) : \operatorname{mr}(A) \ge R\} \le 4$ for all $R \ge 1$.
- **Lemmas 3.1–3.2 & Theorem 3 (Problem 9.3 `probl:gap`):** Sound. Universal $n/2$ upper bound for $\operatorname{mr}(A) \ge 2$ via $\operatorname{mr}_{\mathrm{col}}(A) \le 1 \implies \operatorname{mr}(A) \le 1$; $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) \le \omega(H)$ (equal to $2$ on nonempty triangle-free $H$), giving gap $> \frac{1}{80} n^{1/5}$ at minimal row/column min-rank $2$; self-contained $G(n, 1/2)$ gap $> \frac{\sqrt{n}}{8\log_2 n}$ for $n \ge 64$; and near-linear $\Omega(n / \log^2 n)$ gap via $\operatorname{mr}(A(H)) \ge \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1$, coupling $\overline{H} \subseteq D \sim \mathcal{G}_{n, 1/\sqrt{2}}$, and `arXiv:1607.04842` Theorem 2.
- **Proposition 4 (Fourier LP Collapse):** Sound and self-contained. Both $I_r$ and $(I_r \mid \ast^T)$ have $\operatorname{mr} = r$ and exact $\mathrm{LP} = r + 1$ for all $r \ge 1$.
- **Verification Receipt (`PROOF.md` §6 vs `verify.py`):** All `7/7` pure-integer/rational checks verified directly (`PASS`).

**Verdict: PASS.** Ready for Gate 3 novelty check.
