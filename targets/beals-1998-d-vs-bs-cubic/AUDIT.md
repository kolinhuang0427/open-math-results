# Adversarial Audit Report: `targets/beals-1998-d-vs-bs-cubic`

- **Auditor:** `audit-65` (blind Pro adversarial auditor; `CHARTER.md` Rule 2)
- **Date (UTC):** `2026-12-07`
- **Verdict:** **PASS**
- **Strict Blindness Attestation:** Inspected ONLY `CHARTER.md`, `targets/beals-1998-d-vs-bs-cubic/{TARGET.md, PROOF.md, verify.py}`, and primary published sources (`arXiv:2209.08042v1` `main.tex`, *FSTTCS 2023* `10.4230/LIPIcs.FSTTCS.2023.27`, Gilmer–Saks–Srinivasan `arXiv:1306.0630`, Dahiya–Mahajan `arXiv:2209.12877`, Tal `ECCC TR12-163`). Never listed, opened, read, or grepped `targets/beals-1998-d-vs-bs-cubic/notes/*`.

---

## Executive Summary

Every mathematical claim, lemma, inequality, polarity sign, boundary condition, finite-arithmetic check, primary-source quotation, and scoping disclosure in `PROOF.md` and `verify.py` survived full adversarial verification from scratch.

**Main result verified:** Theorem 1 establishes an unconditional infinite sequence $(F_k)_{k \ge 1}$ of total Boolean functions on $60000^k$ variables with $\mathrm{bs}(F_k) \ge 27786^{k/2} \to \infty$ satisfying
$$\mathrm{cmin}^*(F_k) \;\ge\; \mathrm{cmin}(F_k) \;>\; \bigl(\mathrm{fbs}(F_k)\bigr)^{40/39} \;\ge\; \bigl(\mathrm{bs}(F_k)\bigr)^{40/39} \qquad (\forall k \ge 1),$$
which unconditionally refutes Open Question 1 ($\mathrm{cmin}^*(f) \stackrel{?}{=} O(\mathrm{bs}(f))$) from Chugh–Podder–Sanyal (`arXiv:2209.08042v1`, `main.tex` L264–273) and yields the immediate corollaries that Lemma `lemma:d_n_cstar`(1) cannot deliver $D(f) = O(\mathrm{bs}(f)^2)$ via $\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$ and that decision-tree rank satisfies $\mathrm{rank}(F_k) > \mathrm{fbs}(F_k)^{40/39} \ge \mathrm{bs}(F_k)^{40/39}$.

Only two minor, strictly non-blocking editorial observations were found (noted in Section 6); neither affects any definition, lemma, proof step, or theorem statement.

---

## 1. Primary-Source Fidelity (`CHARTER.md` Rule 1)

Fetched and directly inspected both `arXiv:2209.08042v1` (`main.tex`, the sole arXiv version, submitted 16 Sep 2022) and the published *FSTTCS 2023* proceedings PDF (`LIPIcs` Vol. 284, `10.4230/LIPIcs.FSTTCS.2023.27`):

- **Question 1 (`main.tex` L135–139; *FSTTCS 2023* Question 1):** Verbatim match in both `TARGET.md` and `PROOF.md`.
- **Lemma `lemma:d_n_cstar` (`main.tex` L254–261; *FSTTCS 2023* Lemma 6):** Verified `D(f) = O(C^*_{min}(f) \cdot bs(f))` is indeed **Lemma 6** in *FSTTCS 2023* (`10.4230/LIPIcs.FSTTCS.2023.27`), matching `PROOF.md` L5 and L19 exactly.
- **Open Question 1 (`main.tex` L264–273):** Directly verified that `main.tex` L264–273 contains `\begin{comment} \subsection{Open questions} ... \item Is \cminstar(f)=O(\bs(f)) true for all functions f? By \Cref{lemma:d_n_cstar} (1), a positive answer to this question will imply that \dclass(f)=O(\bs(f)^2) for all functions f. ... \end{comment}`, and that this block is omitted from the compiled arXiv PDF and from the *FSTTCS 2023* proceedings PDF. `PROOF.md` §1.1 (L26–28) discloses this exact status transparently and accurately, and `TARGET.md` L19–20 quotes the exact question verbatim.
- **Definitions (`main.tex` Appendix A, L792–905):**
  - `def:bs` (L861–867), `def:fbs` (L880–892), `def:certificate` (L893–905), and `def:subsube` (L792–795) match `PROOF.md` §2 verbatim.
  - Specifically verified `def:subsube` (L794) permits $\mathcal{I} = \emptyset \subseteq [n]$, so the full hypercube $\{0,1\}^N$ is a valid codimension-$0$ subcube (also required by `Algorithm 1`, L967 & L980); hence $\mathrm{cmin}^*(f) = \max_{\mathcal{C}} \mathrm{cmin}(f|_{\mathcal{C}}) \ge \mathrm{cmin}(f)$ holds unconditionally.
  - Independently verified from `def:rank` (`main.tex` L830–835) that every reduced decision tree $T$ computing $f$ has a reachable leaf at depth $\le \mathrm{rank}(T)$ (by induction on tree size, and reduction never increases rank), giving $\mathrm{rank}(f) \ge \mathrm{cmin}^*(f) \ge \mathrm{cmin}(f)$ (consistent with Dahiya–Mahajan, *FSTTCS 2021* / *Theor. Comput. Sci.* 2023, `arXiv:2209.12877` Prop. 2.5(3) & Thm. 5.8).
- **Honest Scoping (`PROOF.md` §1.3):** Explicitly and accurately states that Question 1(1) itself ($D(f) \stackrel{?}{=} O(\mathrm{bs}(f)^2)$ vs. $O(\mathrm{bs}(f)^3)$) remains open, verified the sanity bound $D(F) \le 60000 \le 6\,\mathrm{bs}(F)$ (at $y = 1 = (1,0,0,0,0,0)$, $f_6(1)=0 \neq 1=f_6(9)$ with $y_3=0$, and every $0$-input of $h_{10000}$ has sensitivity $10000$), and transparently notes non-explicitness of $h_{10000}$ and the remaining open range $[\frac{40}{39}, 2]$ for the supremum exponent.
- **Gilmer–Saks–Srinivasan reference (`arXiv:1306.0630` §5.1.1):** Directly checked §5.1.1 (pp. 30–31) of `1306.0630`: confirms GSS uses a naive pairwise union bound with $N = 2^{n/50}$ and covering codimension $L = n/100 < n/2$, and composes $\mathrm{OR}_n \circ g_n$, for which $\mathrm{cmin}^* \le \min(C_0, C_1) = O(\mathrm{bs})$ (and independently confirmed the general identity $\mathrm{cmin}^*(f) \le \min(C_0(f), C_1(f))$, since every non-constant restriction subcube contains both a $0$-input and a $1$-input).

---

## 2. Independent Verification of Lemma 3.1 (6-Bit Outer Gadget $f_6$)

Wrote a completely independent Python verification script parsing `PROOF.md` directly (without importing `verify.py`'s logic):

- **Truth-table consistency:** All three representations in `PROOF.md` L92–94 (`f_6^{-1}(1)` of size $19$, hex `0xece0a0403808aa00`, and 64-bit truth string) agree on all 64 inputs $r \in \{0, \dots, 63\}$.
- **Part 1 ($\mathrm{cmin}(f_6) = 3$):**
  - Independently computed $C(f_6, x)$ for all $64$ inputs $x \in \{0,1\}^6$ directly from the subcube definition: confirmed $\mathrm{cmin}(f_6) = 3$, $(\mathrm{cmin}_0, \mathrm{cmin}_1, C_0, C_1) = (3, 4, 4, 5)$, $\mathrm{bs}(f_6) = 5$, and $\mathrm{cmin}^*(f_6) = 3$ over all $3^6 = 729$ subcubes.
  - Checked every single explicit witness in the human proof of Part 1 (`PROOF.md` L105–116): all 8 points of $(y_0, y_1, y_2) = (0,0,0)$ are $0$-inputs; $9$ is the unique weight-$\le 2$ point in $f_6^{-1}(1)$ and $25 \notin f_6^{-1}(1)$; all 15 $(0,0)$-pair witnesses, all $(0,1)/(1,0)$ witnesses ($63 \oplus 2^i$ for $i \le 4$, and $29, 27$ for $i = 5$), and $63$ for $(1,1)$ hold exactly.
- **Part 2 (64-row fractional certificate table in `PROOF.md` L123–154):**
  - Parsed all 64 rows directly from `PROOF.md`'s markdown table.
  - Verified 100% verbatim match between `PROOF.md`'s 64-row table and `verify.py`'s `CERTS_F6`.
  - Verified every column (`bin` $= y_5 y_4 y_3 y_2 y_1 y_0$, $f_6(y)$, $u^{(y)} \in \{0,1,2\}^6$, and $(U_0(y), U_1(y))$) for all 64 rows with zero discrepancies.
  - Verified in exact rational arithmetic (`fractions.Fraction`) that $w^{(y)} = \frac{1}{2} u^{(y)} \in \{0, \frac{1}{2}, 1\}^6$ satisfies $\sum_{i : z_i \neq y_i} w^{(y)}_i \ge 1$ for all $1{,}710$ opposite-value pairs $(y, z) \in \{0,1\}^6 \times \{0,1\}^6$ with $f_6(z) \neq f_6(y)$.
  - Verified the Pareto condition $(U_0(y) \le 4 \land U_1(y) \le 6) \lor (U_0(y) \le 2 \land U_1(y) \le 8)$ for all 64 rows, which algebraically yields $U_0(y)n + U_1(y)C \le 4n + 6C$ (hence $\frac{1}{2}(U_0(y)n + U_1(y)C) \le 2n + 3C$) for all reals $n \ge C \ge 0$ (since $2n + 8C = 4n + 6C - 2(n - C) \le 4n + 6C$).

---

## 3. Line-by-Line Audit of Lemma 3.2 (Dense-Covering Well-Separated Nonlinear Code)

Checked every parameter constraint, probabilistic independence claim, inequality, and boundary condition:

- **Parameter constraints:** $d = 2t \ge 4$ even ($t \ge 2$), $1 \le L \le n - 2d$, $m = n - L \ge 2d$, so $n \ge 2d + 1 \ge 9$, $d - 1 < n$, $2d - 1 < m$, $B_1 \ge 1 + n \ge 10 > 5$, and $p = \frac{1}{2 B_1} \in (0, \frac{1}{20}] \subset (0, \frac{1}{10}]$.
- **Deterministic separation (P1):** For distinct $u, v \in \mathcal{C}$, $u, v \in \mathcal{C}_0$ and $u \in \mathcal{C}$ forces $v \notin B_n(u, d-1) \setminus \{u\}$, so $\delta(u, v) \ge d$ deterministically.
- **Gilbert–Varshamov packing inside a codimension-$L$ subcube $S$:** $|S| = 2^m$. Maximality of $P_S \subseteq S$ (minimum pairwise distance $\ge 2d$) guarantees $S = \bigcup_{x \in P_S} (B_n(x, 2d-1) \cap S)$. Every $x \in S$ has $|B_n(x, 2d-1) \cap S| = \sum_{r=0}^{2d-1} \binom{m}{r} = B_2$ (exact since $m \ge 2d$). Thus $|P_S| \ge 2^m / B_2 \ge 4 K_0 B_1$ by $(\star)$.
- **Exact mutual independence of $\{E_x : x \in P_S\}$:** For distinct $x, x' \in P_S$, the ambient balls $B_n(x, d-1)$ and $B_n(x', d-1)$ in $\{0,1\}^n$ are pairwise disjoint (triangle inequality: $\delta(x, x') \le 2d - 2 < 2d$ would contradict $\delta(x, x') \ge 2d$). Since $E_x$ depends solely on the independent Bernoulli($p$) choices inside $B_n(x, d-1)$, $\{E_x : x \in P_S\}$ are mutually independent.
- **Zero-calculus Bernoulli probability bounds:**
  - $\Pr[E_x] = p(1 - p)^{B_1 - 1} \ge p(1 - (B_1 - 1)p) > p(1 - B_1 p) = \frac{p}{2} = \frac{1}{4 B_1}$ (strict since $p^2 > 0$).
  - For $M = 4 B_1 \ge 40$, $(1 - \frac{1}{M})(1 + \frac{1}{M}) = 1 - \frac{1}{M^2} < 1$ and $(1 + \frac{1}{M})^M \ge 2$ give $(1 - \frac{1}{M})^M < \frac{1}{2}$.
  - Hence $\Pr[S \cap \mathcal{C} = \emptyset] \le \prod_{x \in P_S} (1 - \Pr[E_x]) \le (1 - \frac{1}{4B_1})^{|P_S|} \le (1 - \frac{1}{4B_1})^{4 B_1 K_0} < 2^{-K_0}$.
- **Union bound:** There are exactly $N_{\mathrm{sub}} = \binom{n}{L} 2^L \ge 1$ codimension-$L$ subcubes; with $N_{\mathrm{sub}} < 2^{K_0}$, the failure probability is $< N_{\mathrm{sub}} 2^{-K_0} < 1$. Hence a code $\mathcal{C}$ satisfying both (P1) and (P2) exists.
- **Non-constancy & $\mathrm{cmin}(h_n) \ge L + 1$:** (P2) gives $\mathcal{C} \neq \emptyset$; (P1) with $d \ge 4 > 1$ gives $u^{\oplus\{j\}} \notin \mathcal{C}$ for every $u \in \mathcal{C}$ and $j \in [n]$, so $\mathcal{C} \neq \{0,1\}^n$ and $C(h_n, x) = n \ge L + 1$ on $0$-inputs $x \in \mathcal{C}$. On $1$-inputs $x \notin \mathcal{C}$, any certificate $S$ of size $\le L$ yields a subcube $Q \ni x$ disjoint from $\mathcal{C}$, which contains a codimension-$L$ subcube $Q' \subseteq Q$ disjoint from $\mathcal{C}$, contradicting (P2); hence $C(h_n, x) \ge L + 1$.
- **Fractional certificates for $h_n$:**
  - $0$-inputs ($x \in \mathcal{C}$): $u^{(x)} = (1, \dots, 1)$ hits every nonempty sensitive block with weight $\ge 1$; total weight $= n$.
  - $1$-inputs ($x \notin \mathcal{C}$): By (P1) and the triangle inequality, at most one $u^* \in \mathcal{C}$ satisfies $\delta(x, u^*) \le t - 1$ (since $2(t-1) = d - 2 < d$).
    - *Case 3a* (unique $u^*$ with $1 \le \delta(x, u^*) \le t - 1$): pick any $j^*$ with $x_{j^*} \neq u^*_{j^*}$, set $u^{(x)}_{j^*} = 1$ and $u^{(x)}_j = \frac{1}{t}$ for $j \neq j^*$. Any sensitive block $B$ has $u := x^{\oplus B} \in \mathcal{C}$: if $u = u^*$, then $j^* \in B$, giving weight $\ge 1$; if $u \neq u^*$, then $|B| = \delta(x, u) \ge t$ and every coordinate has weight $\ge \frac{1}{t}$, giving weight $\ge t \cdot \frac{1}{t} = 1$. Total weight $= 1 + \frac{n-1}{t} = C$.
    - *Case 3b* ($\delta(x, u) \ge t$ for all $u \in \mathcal{C}$): $u^{(x)}_j = \frac{1}{t}$ for all $j$ gives weight $\ge \frac{|B|}{t} \ge 1$ on every sensitive block, with total weight $\frac{n}{t} \le 1 + \frac{n-1}{t} = C$ (since $t \ge 2$).
  - Every case ($r = 0$, $1 \le r \le t - 1$, $r \ge t$) is completely airtight.

---

## 4. Audit of Lemmas 3.3, 3.4, and Theorem 1

- **Lemma 3.3(1) ($\mathrm{cmin}(g \circ h) \ge \mathrm{cmin}(g)\cdot \mathrm{cmin}(h)$):** Proof by contradiction on $T = \{i \in [r] : S_i \text{ certifies } h \text{ at } x^{(i)}\}$ is completely rigorous (handles $S_i = \emptyset$ cleanly when $h$ is non-constant, and confirms $g \circ h$ remains non-constant whenever $g, h$ are non-constant, justifying induction on $F_k$).
- **Lemma 3.3(2) (Polarity-sensitive fractional certificate composition):** Verified $W^{(X)}_{i,j} = w^{(y)}_i u^{(x^{(i)})}_j \in [0, 1]$, hitting-set validity on every sensitive block $B$ via $T = \{i : h((x^{(i)})^{\oplus B_i}) \neq y_i\} \in \mathcal{B}(g, y)$, and **polarity match**:
  - $y_i = 0 \iff x^{(i)} \in h^{-1}(0) = \mathcal{C}$ (cost $\beta_0 = n = 10000$), multiplying $w^{(y)}_i$ in $U_0(y)$;
  - $y_i = 1 \iff x^{(i)} \in h^{-1}(1) = \{0,1\}^n \setminus \mathcal{C}$ (cost $\beta_1 = C = \frac{10019}{20}$), multiplying $w^{(y)}_i$ in $U_1(y)$.
  - Signs and polarities match 100% across Lemmas 3.1, 3.2, 3.3, and Section 5.
- **Lemma 3.4 ($C(G) \le \mathrm{bs}(G)^2$, $\mathrm{bs}(G) \ge \sqrt{\mathrm{cmin}(G)}$):** Standard self-contained proof via maximal pairwise-disjoint inclusion-minimal sensitive blocks; verified every step including the constant-function edge case.
- **Section 5 & Theorem 1 exact arithmetic (independently recomputed):**
  - Parameters: $n = 10000$, $d = 40$ ($t = 20$), $L = 9261$, $m = 739$, $K_0 = 13059$.
  - $N_{\mathrm{sub}} = \binom{10000}{9261} 2^{9261}$ has exact bit-length $13059$, so $2^{13058} \le N_{\mathrm{sub}} < 2^{13059} = 2^{K_0}$.
  - $B_1 = \sum_{r=0}^{39} \binom{10000}{r}$ has bit-length $365$; $B_2 = \sum_{r=0}^{79} \binom{739}{r}$ has bit-length $359$.
  - $4 K_0 B_1 B_2$ has bit-length $739$, while $2^{739}$ has bit-length $740$; exact ratio $2^{739} / (4 K_0 B_1 B_2) \approx 1.7189 > 1$, so $(\star)$ holds strictly with comfortable margin.
  - $A = 3(L + 1) = 27786$, $B = 2n + 3C = 20000 + 3 \cdot \frac{10019}{20} = \frac{430057}{20} = 21502.85 < 21503$.
  - Exact integer check: $27786^{39} \cdot 20^{40} > 430057^{40}$ holds ($\log A / \log B \approx 1.02569651 > 40/39 \approx 1.02564103$), as does $27786^{40} > 21503^{41}$.
  - Raising to power $k \ge 1$ and using weak duality ($\mathrm{bs}(F_k) \le \mathrm{fbs}(F_k) \le B^k$) and Lemma 3.4 ($\mathrm{bs}(F_k) \ge 27786^{k/2} \to \infty$) yields Theorem 1 cleanly for all $k \ge 1$.

---

## 5. Execution and Purity Audit of `verify.py`

Executed:
```bash
.venv/bin/python -W error -u targets/beals-1998-d-vs-bs-cubic/verify.py
```
- **Exit code:** `0` (`ALL SUITES PASS`).
- **AST & Arithmetic Purity:** Inspected every line of `verify.py` manually in addition to Suite 0:
  - Imports strictly stdlib: `ast`, `itertools`, `math`, `pathlib`, `sys`.
  - Zero `float` or `complex` literals/casts, zero `ast.Div` (`/`), zero negative exponents, and the only `math` function invoked is `math.comb` (exact integer).
  - Exact algorithms `exact_cert_stats` (subcube enumeration + integer SOS Möbius transform) and `exact_bs` (inclusion-minimal sensitive blocks + exact branch-and-bound) were line-audited and confirmed bug-free.

---

## 6. Minor Non-Blocking Editorial Observations

1. **`PROOF.md` L73 (informal overview remark):** The overview sentence *"for every Boolean function $f$ on $n \le 4$ variables, $\mathrm{cmin}(f) \le \mathrm{bs}^\uparrow(f) \le \mathrm{bs}(f)$"* uses the undefined notation $\mathrm{bs}^\uparrow(f)$. An independent exhaustive C & Python check over all $65{,}536$ $4$-bit Boolean functions confirmed $\mathrm{cmin}(f) \le \mathrm{bs}(f)$ holds universally for $n \le 4$ ($\max(\mathrm{cmin} - \mathrm{bs}) = 0$). Because this sentence is purely motivational prose unused in any lemma or proof, it is non-blocking.
2. **`TARGET.md` L36–38:** The `## Verdict for Triage` footer still retains the earlier `status: screened` text while the YAML header has been updated to `status: candidate`. Purely cosmetic.

---

## Final Verdict

**AUDIT PASS.** All lemmas, exact parameters, finite integer inequalities, truth-table/certificate tables, primary-source citations, scoping disclaimers, and `verify.py` checks are mathematically sound and independently verified.
