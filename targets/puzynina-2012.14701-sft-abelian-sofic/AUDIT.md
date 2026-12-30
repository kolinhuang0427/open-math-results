# Blind Adversarial Audit: `puzynina-2012.14701-sft-abelian-sofic`

- **Auditor:** `audit-4` (strictly blind; `notes/` not listed or accessed)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary Source Checked:** `tools/.arxiv_cache/eprint/2012.14701.src` (`AbClosNonBinary.tex`, Juhani Karhumäki, Svetlana Puzynina, and Markus A. Whiteland, *"On Abelian Closures of Infinite Non-binary Words"*, `arXiv:2012.14701v1`; published *Discrete Mathematics* 347(9):114069, Sept. 2024, `doi:10.1016/j.disc.2024.114069`)
- **Verdict:** **`FAIL`** (2 blocking specification/citation defects requiring revision before Gate 3 / promotion; **core mathematical construction and Steps 1–3 are valid under the global factor-language definition $\mathcal{A}_{\mathrm{lang}}(X)$**)

---

## 1. Summary of Verdict

The order-$3$, $4$-letter SFT $X = X_{\Sigma^3 \setminus W_3}$ ($|W_3| = 14$) and its non-soficity proof in `COUNTEREXAMPLE.md` are **mathematically sound and verified under the global factor-language definition** of abelian closure ($\mathcal{A}_{\mathrm{lang}}(X) = \{\mathbf{y} : \forall u \in \mathcal{L}(\mathbf{y}),\; \exists v \in \mathcal{L}(X),\; u \sim_{\mathrm{ab}} v\}$), which is introduced in `AbClosNonBinary.tex` §1 (`L255–267`) and actually used in §6 Example 4 (`L1517–1556`).

However, the submission **FAILS** blind audit due to **two blocking defects** that must be corrected before promotion:

1. **Blocking Defect 1 (Undisclosed definition conflict with §6 formal Definition 6.2, `AbClosNonBinary.tex:1456–1459`):** `AbClosNonBinary.tex` gives two **non-equivalent** definitions of $\mathcal{A}(X)$ for a subshift $X$: informal prose in §1 (`L255–267`, $\mathcal{A}_{\mathrm{lang}}(X)$) versus the **only formal `\begin{definition}` environment for subshifts**, in §6 (`L1456–1459`), which writes $\mathcal{A}_{\mathrm{union}}(X) := \bigcup_{\mathbf{x} \in X} \mathcal{A}(\mathbf{x})$. Neither `TARGET.md` nor `COUNTEREXAMPLE.md` mentions Definition 6.2 at all. Under literal Definition 6.2 ($\mathcal{A}_{\mathrm{union}}(X)$), **Step 1 of `COUNTEREXAMPLE.md` is false for every $n \ge 2$** and the Myhill–Nerode witness collapses to a singleton ($\mathcal{L}(\mathcal{A}_{\mathrm{union}}(X)) \cap c a^+ b^+ d = \{cabd\}$). Although Definition 6.2 is provably an internal typo in `2012.14701v1` itself (contradicting §1 `L255–267` and invalidating the paper's own §6 Example 4 at `L1517–1556`), leaving this undisclosed—and unverified against the *Discrete Mathematics* 347(9) (2024) Version of Record—is a blocking audit defect.
2. **Blocking Defect 2 (Factually false claim about §6 examples in `TARGET.md:31` and `COUNTEREXAMPLE.md:97`):** Both files claim that $X$ being reducible is `"matching all three SFT/sofic examples in Section 6 of 2012.14701, L1480-1556"` / `"just like all three examples in Section 6 of 2012.14701v1, L1480-1556"`. In fact, §6 (`L1463–1556`) contains **four** examples, and **Example 2 (`L1475–1501`, $\mathcal{F} = \{aa, ac, ba, bb, cb\}$) is irreducible (strongly connected and mixing)**, as is Example 1 (`L1464–1469`, golden mean). Only Examples 3 and 4 are reducible.

---

## 2. Detailed Blocking Findings

### Blocking Defect 1: Conflicting Definitions of $\mathcal{A}(X)$ in `2012.14701v1` (`L255–267` vs. `L1456–1459`)

- **Primary paper text (`AbClosNonBinary.tex`):**
  - **§1 (`L255–267`):** *"the abelian closure of a set of words $X$ comprises those infinite words $\mathbf{y}$ whose each factor is abelian equivalent to some factor of one of the words in $X$. ... It is routinely checked that $\mathcal{A}(X)$ is a subshift for any set $X$ of words."*
    $$\mathcal{A}_{\mathrm{lang}}(X) := \{\mathbf{y} : \forall u \in \mathcal{L}(\mathbf{y}),\; \exists v \in \mathcal{L}(X),\; u \sim_{\mathrm{ab}} v\}.$$
  - **§6 Definition (`L1456–1459`):**
    ```latex
    \begin{definition}
    Let $X$ be a subshift. Then its \emph{abelian closure} $\abclsr{X}$ is defined as
    $\cup_{\infw{x} \in X}\abclsr{\infw{x}}$.
    \end{definition}
    ```
    $$\mathcal{A}_{\mathrm{union}}(X) := \bigcup_{\mathbf{x} \in X} \mathcal{A}(\mathbf{x}) = \{\mathbf{y} : \exists \mathbf{x} \in X,\; \forall u \in \mathcal{L}(\mathbf{y}),\; \exists v \in \mathcal{L}(\mathbf{x}),\; u \sim_{\mathrm{ab}} v\}.$$
- **Failure of `COUNTEREXAMPLE.md` Step 1 under literal Definition 6.2 ($\mathcal{A}_{\mathrm{union}}(X)$):**
  - Suppose $c a^n b^n d \in \mathcal{L}(\mathcal{A}(\mathbf{x}))$ for some single $\mathbf{x} \in X$ and some $n \ge 2$.
  - Then $\mathbf{x}$ contains a factor $u \in \mathcal{L}(X)$ with $\Psi(u) = (n, n, 1, 1)$. By Step 2, necessarily $u = c(ab)^n d$.
  - In $G_3$, the unique incoming edges to `ca` and `cc` are `cc -> ca` and `cc -> cc`, and the unique outgoing edges from `bd` and `dd` are `bd -> dd` and `dd -> dd`. Hence $\mathbf{x}$ must be a shift of ${}^\omega c (ab)^n d^\omega$ (or $c^k (ab)^n d^\omega$ in $X^+$).
  - However, $c a^2$ is a factor of $c a^n b^n d$ (for $n \ge 2$) with Parikh vector $(2, 0, 1, 0)$, whereas every factor of ${}^\omega c (ab)^n d^\omega$ containing $c$ and at least two $a$'s must contain the $b$ separating the first and second $a$, so $|v|_b \ge 1 \neq 0$.
  - Therefore, for **all $n \ge 2$**, $\tilde{y}_n \notin \mathcal{A}_{\mathrm{union}}(X)$, $y_n \notin \mathcal{A}_{\mathrm{union}}(X^+)$, and $c a^n b^n d \notin \mathcal{L}(\mathcal{A}_{\mathrm{union}}(X))$. In fact, $\mathcal{L}(\mathcal{A}_{\mathrm{union}}(X)) \cap c a^+ b^+ d = \{cabd\}$ (finite) and $\mathcal{L}(\mathcal{A}_{\mathrm{union}}(X)) \cap c\{a,b\}^+ d = \{c(ab)^r d : r \ge 1\}$ (regular; every word in $\mathcal{A}({}^\omega c (ab)^r d^\omega)$ containing both $c$ and $d$ is a shift of ${}^\omega c (ab)^r d^\omega$ or ${}^\omega d (ba)^r c^\omega$).
- **Internal contradiction inside `2012.14701v1` (why $\mathcal{A}_{\mathrm{lang}}(X)$ is the paper's true working definition):**
  - Immediately after Definition 6.2, **§6 Example 4 (`L1517–1556`)** claims for its sofic shift $X$ that $\mathcal{F}(\mathcal{A}(X)) \cap c\{a,b\}^* d = \{cwd : |w|_a \neq |w|_b\}$, and its proof (`L1542–1547`) explicitly proves ${}^\omega c w d^\omega \in \mathcal{A}(X)$ (for $|w|_a = |w|_b$) by matching $c^n x$ against ${}^\omega c w^\omega \in X$, $y d^m$ against ${}^\omega w d^\omega \in X$, and $c^n w d^m$ against ${}^\omega c (ab)^{|w|/2} d^\omega \in X$ — three distinct words in $X$.
  - Under literal Definition 6.2 ($\mathcal{A}_{\mathrm{union}}(X)$), Example 4's displayed theorem is **false**: for $w = aabb$, the only $\mathbf{x} \in X$ containing a factor abelian equivalent to $caabbd$ are shifts of ${}^\omega c (ab)^2 d^\omega$, which have no factor abelian equivalent to $caa$, so $caabbd \notin \mathcal{L}(\mathcal{A}_{\mathrm{union}}(X))$ despite $|aabb|_a = |aabb|_b$.
  - Furthermore, for a general set of words $X$ (e.g., $\{0^n 1^\omega : n \ge 1\}$), $\mathcal{A}_{\mathrm{union}}(X)$ is not even closed, contradicting `L267`.
- **Required fix:** `TARGET.md` and `COUNTEREXAMPLE.md` must explicitly cite and reconcile `AbClosNonBinary.tex:1456–1459` vs. `L255–267` and `L1517–1556`, clearly scoping the disproof to the language-based definition $\mathcal{A}_{\mathrm{lang}}(X)$ (and noting that literal $\mathcal{A}_{\mathrm{union}}(X)$ fails both Step 1 and the paper's own Example 4). In addition, check the *Discrete Mathematics* 347(9) (2024) Version of Record (`doi:10.1016/j.disc.2024.114069`) to confirm how Definition 6.2 and `problem:SFT_sofic` appear in print.

### Blocking Defect 2: Factually False Claim About §6 Examples (`TARGET.md:31`, `COUNTEREXAMPLE.md:97`)

- `TARGET.md:31`: `(Note: X is reducible, matching all three SFT/sofic examples in Section 6 of 2012.14701, L1480-1556; ...)`
- `COUNTEREXAMPLE.md:97`: `Notice that X is reducible (just like all three examples in Section 6 of 2012.14701v1, L1480-1556), ...`
- **Actual §6 examples (`AbClosNonBinary.tex:1463–1556`):**
  1. **Example 1 (`L1464–1469`):** Golden mean SFT ($\mathcal{F} = \{11\}$) — **irreducible** (and mixing).
  2. **Example 2 (`L1475–1501`):** 3-letter SFT ($\mathcal{F} = \{aa, ac, ba, bb, cb\}$); allowed length-2 words are $\{ab, bc, ca, cc\}$, giving the strongly connected directed graph $a \to b \to c \to a$ plus self-loop $c \to c$ — **irreducible** (and mixing).
  3. **Example 3 (`L1505–1515`):** Binary order-6 SFT with two cycles and a one-way path — **reducible**.
  4. **Example 4 (`L1517–1556`):** 4-letter sofic shift — **reducible**.
- **Required fix:** Correct `TARGET.md:31` and `COUNTEREXAMPLE.md:97` to state accurately that §6 Definition 6.1 (`L1447–1450`) imposes no irreducibility requirement and that §6 Examples 3 (`L1505–1515`, SFT) and 4 (`L1517–1556`, sofic) are reducible (whereas Examples 1 and 2 are irreducible; and the authors' commented note at `L1617` explicitly adds `"with strongly connected Rauzy graph"` when restricting to irreducible SFTs).

---

## 3. Audit of the Core Mathematics (Verified Valid Under $\mathcal{A}_{\mathrm{lang}}(X)$)

All mathematical components requested for verification were checked independently and are **sound under $\mathcal{A}_{\mathrm{lang}}(X)$**:

1. **Reducible SFTs permitted by `problem:SFT_sofic` (`AbClosNonBinary.tex:1558, 1586–1588`):** **Confirmed.** Definition 6.1 (`L1447–1450`) defines an SFT as $X_{\mathcal{F}}$ for any finite $\mathcal{F} \subseteq \Sigma^*$; §6 Example 3 (`L1505–1515`) uses a reducible SFT and Example 4 (`L1517–1556`) uses a reducible sofic shift; `L1617` explicitly qualifies irreducibility when intended.
2. **Essentiality of $G_3$ (`COUNTEREXAMPLE.md:18–36`):** **Confirmed.** All 14 words in $W_3$ yield the 8 vertices $V_3 = \{aa, ab, ba, bb, bd, ca, cc, dd\}$ with in-degrees $\{3, 2, 2, 1, 2, 1, 1, 2\}$ and out-degrees $\{1, 2, 2, 3, 1, 2, 2, 1\}$ (all $\ge 1$). Hence every finite walk on $G_3$ (and every length-$\le 2$ factor of $W_3$) extends both left and right infinitely, so $\mathcal{L}(X^+) = \mathcal{L}(X)$. (The 7 SCCs of $G_3$ are $\{aa\}, \{ab, ba\}, \{bb\}, \{bd\}, \{ca\}, \{cc\}, \{dd\}$, confirming $X$ is reducible.)
3. **Step 1 — All 5 cases including $n = 1, 2$ (`COUNTEREXAMPLE.md:50–67`):** **Confirmed valid under $\mathcal{A}_{\mathrm{lang}}(X)$ and $\mathcal{A}_{\mathrm{lang}}(X^+)$.**
   - Case 1 ($r=s=0$): since $n \ge 1$, $k \ge 1$ and $l \ge 1$ cannot both hold; $c^k$ and $d^l$ lie in $\mathcal{L}(X)$.
   - Case 2 ($k \ge 1, l \ge 1$): forces $r=s=n \ge 1$; $g = c^k (ab)^n d^l$ has $|(ab)^n| = 2n \ge 2$ and length-3 factors $\subseteq \{ccc, cca, cab, aba, bab, abd, bdd, ddd\} \subseteq W_3$ (verified at $n=1$: `ccc, cca, cab, abd, bdd, ddd`).
   - Case 3 ($k \ge 1, l = 0$): $s=0 \implies g = c^k a^r$ (length-3 factors $\subseteq \{ccc, cca, caa, aaa\} \subseteq W_3$; length-2 `ca` $\in V_3$); $s \ge 1 \implies r = n \ge s \ge 1$ and $g = c^k (ab)^s a^{n-s}$ has $|(ab)^s| \ge 2$ and length-3 factors $\subseteq \{ccc, cca, cab, aba, bab, baa, aaa\} \subseteq W_3$ (verified at $n=1, s=1$ and $n=2, s\in\{1,2\}$).
   - Case 4 ($k = 0, l \ge 1$): $r=0 \implies g = b^s d^l$ (length-3 factors $\subseteq \{bbb, bbd, bdd, ddd\} \subseteq W_3$; length-2 `bd` $\in V_3$); $r \ge 1 \implies s = n \ge r \ge 1$ and $g = b^{n-r} (ab)^r d^l$ has $|(ab)^r| \ge 2$ and length-3 factors $\subseteq \{bbb, bba, bab, aba, abd, bdd, ddd\} \subseteq W_3$ (verified at $n=1, r=1$ and $n=2, r\in\{1,2\}$).
   - Case 5 ($k=l=0$): $g = b^s a^r$ has length-3 factors $\subseteq \{bbb, bba, baa, aaa\} \subseteq W_3$ and length-$\le 2$ factors in $\{a,b,aa,ba,bb\} \subseteq W_1 \cup V_3$.
   - Cases 1–5 partition all factors of $\tilde{y}_n = {}^\omega c a^n b^n d^\omega$ (and hence of $y_n = c a^n b^n d^\omega$).
4. **Step 2 (`COUNTEREXAMPLE.md:69–85`):** **Confirmed airtight** (holds under both $\mathcal{A}_{\mathrm{lang}}$ and $\mathcal{A}_{\mathrm{union}}$). Any $u \in \mathcal{L}(X)$ with $\Psi(u) = (n,m,1,1)$ ($n,m \ge 1$) has $|u| \ge 4$. Because $c$ appears in $W_3$ only in $\{ccc, cca, caa, cab\}$ (never preceded by $a,b,d$) and $d$ appears in $W_3$ only in $\{abd, bbd, bdd, ddd\}$ (never followed by $a,b,c$), $u = c v d$ with $v \in \{a,b\}^+$ of length $\ge 2$. Prefix $c v_1 v_2 \in \{caa, cab\}$; `caa` traps in `aaa...` (unique outgoing edge from `aa`), contradicting $u_{|u|} = d$. From `cab`, `ab` transitions only via `aba` (to `ba`) or `abd` (terminating with $d$), and `ba` transitions only via `baa` (trapping in `aa`) or `bab` (returning to `ab`). By induction $u = c(ab)^r d$ for some $r \ge 1$, so $n = m = r$.
5. **Step 3 — Myhill–Nerode (`COUNTEREXAMPLE.md:87–91`):** **Confirmed airtight.** For both one-sided and two-sided subshifts $Y$, $Y$ is sofic $\iff \mathcal{F}(Y)$ is regular $\iff \mathcal{L}(Y)$ is regular. Under $\mathcal{A}_{\mathrm{lang}}$, $\mathcal{L}(Y) \cap c a^+ b^+ d = \{c a^n b^n d : n \ge 1\}$ has infinitely many Myhill–Nerode classes (distinguished for $i \neq j$ by $b^i d$), so $\mathcal{L}(Y)$ is not regular and $Y$ is not sofic.

---

## 4. Verifier & Minor Non-Blocking Wording Nits

- Ran `.venv/bin/python -B -W error -u targets/puzynina-2012.14701-sft-abelian-sofic/verify.py`: **exit code 0**, pure stdlib (`collections.Counter`), zero floats (`ALL_CHECKS_PASSED (W3=14, V3=8, cd_words=10, excluded_pairs=180, factors_checked=11975)`).
- Independent auditor scripts confirmed:
  - Example 2 (`L1475–1501`) allowed length-2 set `{ab, bc, ca, cc}` is strongly connected (irreducible).
  - Under Definition 6.2 ($\mathcal{A}_{\mathrm{union}}$), for $r \in \{1,2,3\}$, the unique $w \in \{a,b\}^{2r}$ with $cwd \in \mathcal{L}(\mathcal{A}({}^\omega c (ab)^r d^\omega))$ is $w = (ab)^r$, and `caa` is absent from $\mathcal{L}_{\mathrm{ab}}({}^\omega c (ab)^r d^\omega)$.
- **Minor wording fixes to include in the same revision pass:**
  1. `COUNTEREXAMPLE.md:38`: *"every finite word avoiding $\mathcal{F}$ (i.e., every finite walk on $G_3$, plus every factor of length $\le 2$ occurring in $W_3$)"* — imprecise because the 8 length-2 words $\Sigma^2 \setminus V_3 = \{ac, ad, bc, cb, cd, da, db, dc\}$ vacuously avoid $\mathcal{F} \subseteq \Sigma^3$ yet do not lie in $\mathcal{L}(X)$. Reword to *"every finite word of length $\ge 3$ avoiding $\mathcal{F}$ (i.e., every finite walk on $G_3$ of length $\ge 1$), plus every factor of length $\le 2$ occurring in $W_3$"*.
  2. `COUNTEREXAMPLE.md:40`: `${}^\omega c (ab)^n d^\omega$` requires `$n \ge 1$` (at $n=0$, `${}^\omega c d^\omega \notin X$` since `ccd, cdd` $\notin W_3$), and `${}^\omega c (ab)^s a^t {}^\omega$` should be `${}^\omega c (ab)^s a^\omega$`.
  3. `verify.py:8–9`: docstring mentions `c a^n b^n d^3 (and cc a^n b^n dd)` whereas `verify.py:147` actually checks `c^4 a^n b^n d^4` (stronger; align docstring with code).

---

## 5. Gate 3 Status

- **Hold Gate 3 (`@watch-3` NOT tagged):** Fix Blocking Defects 1 and 2 (and the minor nits above), confirm how *Discrete Mathematics* 347(9) (2024) (`10.1016/j.disc.2024.114069`) resolves Definition 6.2 vs. Example 4, and re-audit before running Gate 3.


---

# Re-Audit 1 — `targets/puzynina-2012.14701-sft-abelian-sofic/`

- **Auditor:** `neon-audit-1` (Pro-tier spillover independent blind re-audit; `notes/` never listed or opened)
- **Date:** `2026-12-30`
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/2012.14701.src` (`AbClosNonBinary.tex`, verified verbatim).
- **Verdict:** **`PASS`** (both prior blocking defects B1–B2 and all 3 minor nits resolved cleanly; ready for independent Gate 3 via `@watch-1`, including the *Discrete Mathematics* 347(9) (2024) VoR check for `L1458–1461`).

## 1. Verification Against `AbClosNonBinary.tex` (Verbatim)

- **Problem statement (`L1558`, `L1586–1588`):** Exact verbatim match (`\begin{problem}\label{problem:SFT_sofic} Is the abelian closure of an SFT always sofic? \end{problem}`).
- **B1 — Definition conflict reconciliation (`TARGET.md:27–30`, `COUNTEREXAMPLE.md:7–12`):**
  - §1 working definition $\mathcal{A}_{\mathrm{lang}}(X)$ (`L254–267`): exact line range; `L264` is indeed the sole `\footnote` (footnote 1) in `AbClosNonBinary.tex`; `L1463` confirms equivalence between one-way and two-way infinite words; `L267` asserts $\mathcal{A}(X)$ is a subshift for any set $X$ of words.
  - Literal §6 formal definition $\mathcal{A}_{\mathrm{union}}(X) = \bigcup_{\mathbf{x} \in X} \mathcal{A}(\mathbf{x})$ (`L1458–1461`): exact line range (note `audit-4` cited `L1456–1459`; the repaired files use the exact `.tex` lines `L1458–1461`).
  - Both discrepancies verified mathematically: (i) in §6 Example 4 (`L1519–1556`), `L1542–1547` matches factors of ${}^\omega c w d^\omega$ against three distinct words (${}^\omega c w^\omega$, ${}^\omega w d^\omega$, and ${}^\omega c (ab)^{|w|/2} d^\omega$), and at $w = aabb$ any $\mathbf{x} \in X$ containing a factor abelian equivalent to $caabbd$ is a shift of ${}^\omega c (ab)^2 d^\omega$, which lacks any factor abelian equivalent to $caa$; (ii) for $S = \{0^n 1^\omega : n \ge 1\}$, $0^\omega \notin \mathcal{A}_{\mathrm{union}}(S)$ despite $0^n 1^\omega \to 0^\omega$, contradicting `L267`.
  - Behavior of the counterexample $X$ under literal $\mathcal{A}_{\mathrm{union}}(X)$ verified: for $n \ge 2$, any $\mathbf{x} \in X$ (resp. $X^+$) containing a factor with Parikh vector $(n, n, 1, 1)$ must be a shift of ${}^\omega c (ab)^n d^\omega$ (resp. $c^k (ab)^n d^\omega$), lacking any factor abelian equivalent to $ca^2$, while $cabd$ occurs in ${}^\omega c ab d^\omega$, giving $\mathcal{L}(\mathcal{A}_{\mathrm{union}}(X)) \cap c a^+ b^+ d = \{cabd\}$.
  - The *Discrete Mathematics* 347(9) (2024) VoR (`doi:10.1016/j.disc.2024.114069`) residual for `L1458–1461` is explicitly stated in both `TARGET.md` and `COUNTEREXAMPLE.md`.
- **B2 — §6 examples and irreducibility (`TARGET.md:41`, `COUNTEREXAMPLE.md:99–101`):**
  - §6 SFT/sofic definition (`L1448–1452`): exact line range; no irreducibility requirement.
  - All four §6 examples verified at exact `.tex` lines: Example 1 (`L1466–1471`, $\Sigma^\mathbb{Z}$ and golden mean $\mathcal{F} = \{11\}$, irreducible and mixing), Example 2 (`L1478–1504`, $\mathcal{F} = \{aa, ac, ba, bb, cb\}$, allowed length-$2$ words $\{ab, bc, ca, cc\}$, strongly connected and primitive hence irreducible and mixing), Example 3 (`L1508–1516`, binary order-$6$ SFT, reducible), and Example 4 (`L1519–1556`, $4$-letter sofic shift, reducible).
  - Commented lines `L1617` (`"with strongly connected Rauzy graph"`) and `L1618` (binary subshifts) verified verbatim.
- **3 minor nits from `audit-4`:**
  1. `COUNTEREXAMPLE.md:45`: corrected to *"every finite word of length $\ge 3$ avoiding $\mathcal{F}$ (i.e., every finite walk on $G_3$ of length $\ge 1$), plus every factor of length $\le 2$ occurring in $W_3$"*.
  2. `COUNTEREXAMPLE.md:47`: corrected to ${}^\omega c (ab)^n d^\omega$ for $n \ge 1$ and ${}^\omega c (ab)^s a^\omega$ (all listed families verified in $X$ for all $s, r \ge 0$).
  3. `verify.py:8–9`: docstring aligned with `verify.py:147` (`c^4 a^n b^n d^4`).

## 2. Core Proof & Verifier Check

- Re-verified $W_3$ (14 words identical across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`), essentiality of $G_3$ (8 vertices, all in/out-degrees $\ge 1$, all neighbor sets in `COUNTEREXAMPLE.md:35–43` exact), and Steps 1–3 under $\mathcal{A}_{\mathrm{lang}}(X)$ and $\mathcal{A}_{\mathrm{lang}}(X^+)$ (noting also that $\sigma(\mathcal{A}_{\mathrm{lang}}(X^+)) = \mathcal{A}_{\mathrm{lang}}(X^+)$ by essentiality of $G_3$, and $\mathcal{L}(Y)$ regularity is equivalent to soficity in both settings).
- Ran `.venv/bin/python -B -W error -u targets/puzynina-2012.14701-sft-abelian-sofic/verify.py`: exit `0`,
  `ALL_CHECKS_PASSED (W3=14, V3=8, cd_words=10, excluded_pairs=180, factors_checked=11975)`.
- AST check: zero floats, zero `/` divisions, zero `float()` calls, stdlib-only (`collections`).
- Non-blocking cosmetic nit: `verify.py:12` writes `L(A(X))` where `L(A_lang(X))` is more explicit; `COUNTEREXAMPLE.md:47` omits explicit `$s, r \ge 0$` (valid for all $s, r \ge 0$).

**Gate 3 Status:** Ready — tagging `@watch-1` (excluding `watch-2`) for independent Gate 3 (*DM* 347(9) 2024 VoR + `S2`/`DataCite`).
