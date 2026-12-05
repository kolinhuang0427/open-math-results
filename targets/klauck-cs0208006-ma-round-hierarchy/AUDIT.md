# Adversarial Blind Audit Report — `klauck-cs0208006-ma-round-hierarchy`

- **Auditor:** `audit-19` (strictly blind Pro audit; `notes/` was not opened or read)
- **Date (UTC):** 2026-12-05
- **Files Audited:**
  - `CHARTER.md`
  - `targets/klauck-cs0208006-ma-round-hierarchy/TARGET.md`
  - `targets/klauck-cs0208006-ma-round-hierarchy/PROOF.md`
  - `targets/klauck-cs0208006-ma-round-hierarchy/verify.py`
- **Primary Sources Verified Against:**
  - H. Klauck, *Rectangle Size Bounds and Threshold Covers in Communication Complexity*, `arXiv:cs/0208006` (`tools/.arxiv_cache/eprint/cs_0208006/main.tex`, §5 lines 722–733, Appendix B lines 809–889)
  - H. Klauck, *On Arthur Merlin Games in Communication Complexity*, `arXiv:1101.0523v1` (`tools/.arxiv_cache/eprint/1101.0523/main.tex`, §2.1 lines 186–216, §5 lines 756–873)

---

## Executive Summary

Every step of the claimed exponential separation $\mathsf{MA}_2^{\mathrm{cc}} \subsetneq \mathsf{R}_3^{\mathrm{cc}} \subseteq \mathsf{MA}_3^{\mathrm{cc}}$ on Klauck's literal $3$-step Majority Pointer Jumping problem $\mathrm{Maj}\text{-}\mathrm{PJ}_3(n)$ was audited adversarially line-by-line, checked against both primary sources, stress-tested against sanity-check failure modes (100%-vs-0% promise, 1-round $\mathsf{AM}$, 2-round `A -> B -> A` on $\mathrm{Maj}\text{-}\mathrm{PJ}_2$, large proof length $a$, and $\mathsf{QMA}$), and verified mechanically with both `verify.py` and independent in-memory exact simulations.

**No blocking mathematical, logical, model-definition, or verification defects were found.** Two tiny non-blocking editorial slips (a strict `<` instead of `≤` on an empty-sum edge case at `PROOF.md` line 194, and a layer-index label slip in Section 5 Remark 2 at `PROOF.md` line 293) are documented below; neither affects any lemma, theorem, or proof chain.

---

## Detailed Point-by-Point Audit

### 1. Primary-Source Match, Model Definitions & Round Counting (`PROOF.md` §1, lines 12–51)

- **Exact quote verification:** `TARGET.md` lines 22 matches `cs_0208006/main.tex` lines 726–733 verbatim:
  > *"Clearly 1-round $AM$-protocols are also optimal, but this seems unlikely for $MA$-protocols. A candidate problem to establish this conjecture would be the majority of the outcomes of pointer jumping on $\sqrt{n}$ paths of length $k$, with the promise that $3/4\cdot \sqrt{n}$ paths lead to the same output. A randomized protocol with $k$ rounds and $O(k\log n)$ communication can solve this problem, but $MA$-protocols of complexity $o(\sqrt{n})$ using $k-1$ rounds possibly not."*
- **Round-counting convention:** Verified directly against `1101.0523/main.tex` lines 178, 215, 760–777 and `cs_0208006/main.tex` Appendix B lines 858–872:
  - In Klauck's convention, Merlin's proof does **not** count as a round between Alice and Bob; a $k$-round protocol exchanges $k$ alternating prefix-free binary messages between Alice and Bob, and the recipient of message $k$ outputs (`1101.0523` line 777: $R^{B \to A}(\mathrm{MajIx}) = O(\log n)$ is a 1-round protocol where Bob sends one message and Alice outputs).
  - Merlin broadcasting $p \in \{0,1\}^{\le a}$ to **both** Alice and Bob matches `cs_0208006` Appendix B line 859 (*"a nondeterministic guess of some length $k$ known to both players"*) and strictly dominates `1101.0523` Def. 1 (proof to Alice only).
  - Ruling out **both** 2-round orientations (`A -> B -> A` and `B -> A -> B`) covers every protocol with $\le 2$ messages regardless of starting speaker or outputting player (1-round `A -> B` is a special case of 2-round `B -> A -> B` with empty first message; 1-round `B -> A` is a special case of 2-round `A -> B -> A`).
- **Problem formulation (`Maj-PJ_3(n)`):**
  - $n = M^2$, $t = \sqrt{n} = M$ paths of length $3$ ($r \xrightarrow{f_1} v_1 \xrightarrow{f_2} v_2 \xrightarrow{f_3} v_3 \xrightarrow{x} x(v_3)$), with Alice holding $(f_1, f_3)$ and Bob holding $(f_2, x)$, input bit-length $N = 3n\lceil\log_2 n\rceil + n = \Theta(n \log n)$.
  - Having the terminal Boolean coloring $x : [n] \to \{0,1\}$ private to Bob (standard bit-version pointer jumping, matching `MajIx` for $k=1$ and equivalent to a 4-hop bipartite graph with public parity on $V_4$) is the unique convention consistent with Klauck's statement that length-$k$ paths take $k$ rounds and are hard in $k-1$ rounds (with public parity on $v_3$, Alice would already know $x(f_3(v_2))$ in 2 rounds `A -> B -> A`).
  - Promise thresholds $\ge \frac{3}{4}\sqrt{n}$ vs $\le \frac{1}{4}\sqrt{n}$ literally match Klauck's *"promise that $3/4 \cdot \sqrt{n}$ paths lead to the same output"*.
  - Error parameters: upper bound achieves error $\le 5/32 = 0.15625 < 1/4 < 1/3$ (satisfying both `cs/0208006`'s $1/4$ and `1101.0523`'s $1/3$); lower bound rules out $(2/3, 1/3)$ (stronger than ruling out $(3/4, 1/4)$).
- **Verdict on Check 1:** **PASS.**

### 2. Self-Contained Toolkit — Lemma 1 (`PROOF.md` §2, lines 54–94)

- **Part 1 (KL subadditivity on product measures):** Chain rule + Jensen on convex $p \mapsto D_{\mathrm{KL}}(p \| \mu)$ holds for **arbitrarily correlated** $P$ on $\Sigma^N$ (including boundary zeros under $0\log 0 = 0$; vacuous if $\mathrm{supp}(P) \not\subseteq \mathrm{supp}(\mu^{\otimes N})$).
- **Part 2 (Multiplicative Chernoff):** Exact derivation with $\theta = \ln(s/\mu) > 0$, $1+u \le e^u$, and $e^{-\mu} < 1$ for any real $s > \mu > 0$ (no integrality of $s$ required).
- **Part 3 (Pinsker in nats):** Exact log-sum inequality on $E = \{z : p(z) > q(z)\}$ and $\Sigma \setminus E$, followed by $\phi(a) = a\ln\frac{a}{b} + (1-a)\ln\frac{1-a}{1-b} - 2(a-b)^2$ with $\phi(b) = \phi'(b) = 0$ and $\phi''(a) = \frac{(1-2a)^2}{a(1-a)} \ge 0$. Factor of $1/2$ and base-$e$ ($\ln$, $D_{\mathrm{KL}}^{\mathrm{nats}}$) are exact.
- **Part 4 (Marton's Blow-Up Lemma):**
  - Explicit maximal coupling formula verified: $m(z) = \min(p(z), q(z))$, $\alpha = 1 - \mathrm{TV}(p, q)$, $(p(z)-m(z))(q(z)-m(z)) = 0$ so diagonal mass is strictly $m(z)$, marginals are exact, and $\Pr[X \neq Y] = \mathrm{TV}(p,q)$.
  - Sequential coupling $(X, Y)$ of $P$ and $\mu^{\otimes N}$: because $\mu^{\otimes N}$ is a product measure, $\Pr[Y_i = y_i \mid X_{<i}, Y_{<i}] = \mu(y_i)$ is independent of $(X_{<i}, Y_{<i})$, so $Y \sim \mu^{\otimes N}$ and $X \sim P$ exactly (independently verified in Python on asymmetric $\mathrm{Bern}(1/8)^{\otimes 4}$).
  - Pinsker + Jensen ($\sqrt{\cdot}$) + Cauchy–Schwarz + KL chain rule yield $\mathbb{E}[d_H(X, Y)] \le \sqrt{\frac{N}{2} D_{\mathrm{KL}}^{\mathrm{nats}}(P \| \mu^{\otimes N})}$.
  - Gluing along the common marginal $\mu^{\otimes N}$ and applying triangle inequality for $d_H$ gives $d_H(A, B) \le \sqrt{\frac{N}{2}\ln\frac{1}{\mu^{\otimes N}(A)}} + \sqrt{\frac{N}{2}\ln\frac{1}{\mu^{\otimes N}(B)}}$ for any product measure $\mu^{\otimes N}$ (and applied in Lemma 5 on $\mu_F = \mathrm{Unif}([M])^{\otimes tM}$).
- **Verdict on Check 2:** **PASS.**

### 3. Parallel Boosting, Prefix-Free Kraft Bound & Deterministic Reduction — Lemma 2 (`PROOF.md` lines 113–149)

- **Hard product distribution $\nu = \mu_U \times \mu_X \times \mu_F$:** Conditioned on any $(u, f)$, the coordinates $(r, f^{(r)}(u_r))$ lie in $t$ distinct blocks of $x \sim \mathrm{Bern}(1/8)^{\otimes tM}$, so $g(1), \dots, g(t)$ are i.i.d. $\mathrm{Bern}(1/8)$, giving $\nu(E_1) \ge (1/8)^t = 2^{-3t}$ for all $t \ge 1$ (no divisibility of $t$ by $4$ needed).
- **Parallel repetition ($R = 200t$):** Preserves exact 2-round `B -> A -> B` structure with the same proof $p$. Because each single-run message set (for fixed $p, r^{(k)}$ in Round 1, and fixed $p, r^{(k)}, m_1^{(k)}$ in Round 2) is prefix-free, their $R$-fold concatenation is prefix-free; every concatenated message has length $\le R c \le 200t \cdot \frac{\delta}{200} M = \delta t M$, so Kraft's inequality gives $|\mathcal{M}_1| \le 2^{\delta t M}$ and $|\mathcal{M}_2(m_1)| \le 2^{\delta t M}$.
- **Error bound:** $R/2 = 100t$ is an integer; on both YES (reject iff $> R/2$ reject $\implies \ge R/2$ reject) and NO (accept iff $\ge R/2$ accept), Markov on $2^{Z'}$ for $Z' \sim \mathrm{Bin}(R, 1/3)$ gives $\Pr[Z' \ge R/2] \le 2^{-R/2}(4/3)^R = (8/9)^{100t} < 2^{-16t}$ since $2^{316} < 3^{200}$ (exact integer inequality).
- **Quantifier order (adaptive Merlin):** Merlin may choose $p = p(u,x,f) \in \{0,1\}^{\le a}$ adaptively per input. Summing $\mathbb{E}_r[\mu_1(A_{p,r})]$ over all $|\{0,1\}^{\le a}| = 2^{a+1} - 1 < 2^{a+1}$ proofs bounds the sum below by $1 - 2^{-16t}$, so pigeonhole yields a single fixed $p^*$ with $\mathbb{E}_r[\mu_1(A_{p^*,r})] \ge 2^{-(a+1)}(1 - 2^{-16t})$ while soundness guarantees $\mathbb{E}_r[\mu_0(A_{p^*,r})] \le 2^{-16t}$ for the **same** $p^*$.
- **Fixing $r^*$:** For $a \le t/10$ and $t \ge 2^{420} \ge 100$, $\mathbb{E}_r[\mu_1(A_{p^*,r}) - 2^{14t}\mu_0(A_{p^*,r})] \ge 2^{-t/10-1}(1-2^{-16t}) - 2^{-2t} \ge 2^{-t/10-2}$, yielding deterministic $\Pi = \Pi_{p^*, r^*}$ with $\nu(A \cap E_1) \ge 2^{-3.1t-2} \ge 2^{-3.2t}$ and $\nu(A \cap E_0) \le 2^{-14t}$.
- **Verdict on Check 3:** **PASS.**

### 4. KL Subadditivity & Heavy-Coordinate Set $S$ — Lemma 3 (`PROOF.md` lines 152–173)

- **Independence of $C_{u,m_1,m_2}$ from $f$ beyond $m_1$:** Because $\Pi$ is a deterministic 2-round `B -> A -> B` protocol, $M_1(f)$ depends only on $f$, $M_2(u, x, m_1)$ depends only on $(u, x, m_1)$, and Bob's acceptance set $D_{m_1, m_2} \subseteq \mathcal{B}_{m_1}$ depends only on $(m_1, m_2)$.
- **SMALL mass bound:** For every fixed $(u, f)$, $x \sim \mu_X$ is independent of $(u, f)$ under $\nu$, so $\Pr_x[\text{SMALL}] = \sum_{m_2 \text{ SMALL}} \mu_X(C_{u, m_1, m_2}) < 2^{\delta t M} \cdot 2^{-2\delta t M} = 2^{-\delta t M}$ (strictly true even when the sum is empty).
- **Heavy-coordinate count:** For LARGE $(u, m_1, m_2)$, $P = \mu_X|_{C_{u, m_1, m_2}}$ may have arbitrary correlations across all $tM$ coordinates, yet Lemma 1(1) still applies because the reference measure $\mu_X = \mathrm{Bern}(1/8)^{\otimes tM}$ is a product measure:
  $$\sum_{r=1}^t \sum_{j=1}^M D_{\mathrm{KL}}\bigl(\mathrm{Bern}(q_{r,j}) \,\|\, \mathrm{Bern}(1/8)\bigr) \le D_{\mathrm{KL}}(P \| \mu_X) = \log_2 \frac{1}{\mu_X(C_{u,m_1,m_2})} \le 2\delta t M.$$
  The derivative of $q \mapsto D_{\mathrm{KL}}(\mathrm{Bern}(q)\|\mathrm{Bern}(1/8))$ is literally $\log_2\frac{7q}{1-q} \ge 0$ on $[1/8, 1]$ (exact cancellation of $\pm 1/\ln 2$), and $D_{\mathrm{KL}}(\mathrm{Bern}(3/16)\|\mathrm{Bern}(1/8)) = \frac{1}{16}\log_2\frac{27 \cdot 13^{13}}{8 \cdot 14^{13}} \approx 0.02281 > \frac{1}{50}$ (exact integer inequality $(27 \cdot 13^{13})^{25} > 2^8 (8 \cdot 14^{13})^{25}$). Thus $|S(u, m_1, m_2)| \le 100 \delta t M$.
- **Verdict on Check 4:** **PASS.**

### 5. Markov False-Positive Bound & Decoupling $\{S_u\}$ from $f$ — Lemma 4 (`PROOF.md` lines 176–210)

- **Markov bound on LARGE, LIGHT quadruples:** For any LARGE, LIGHT quadruple $(u, m_1, m_2, f)$ with $f \in D_{m_1, m_2}$:
  - Every $x \in C_{u, m_1, m_2}$ satisfies $(u, x, f) \in A$.
  - With $w = W(f(u), S(u, m_1, m_2)) < t/20$ (so $t - w > 0$), linearity of expectation (no independence needed!) yields $\mathbb{E}_P[\sum_{r=1}^t X^{(r)}_{f^{(r)}(u_r)}] < w + (t-w)\frac{3}{16} < \frac{73}{320}t$.
  - Markov's inequality on the non-negative sum gives $\Pr_P[\sum_{r=1}^t X^{(r)}_{f^{(r)}(u_r)} > t/4] < \frac{73/320}{1/4} = \frac{73}{80}$, so its complement $\{ \sum g(r) \le t/4 \} = E_0$ has conditional probability $> \frac{7}{80}$.
  - Blocks $\{u\} \times C_{u, m_1, m_2} \times \{f\}$ are pairwise disjoint because $(u, x, f)$ uniquely determines $m_1 = M_1(f)$ and $m_2 = M_2(u, x, m_1)$. Summing gives $\frac{7}{80}\nu(A \cap \text{LARGE} \cap \text{LIGHT}) \le \nu(A \cap E_0) \le 2^{-14t}$, hence $\nu(A \cap \text{LARGE} \cap \text{LIGHT}) < \frac{1}{4}\cdot 2^{-3.2t}$.
  - *(Minor non-blocking nitpick, line 194):* The proof writes strict `<` in $\frac{7}{80}\nu(A \cap \text{LARGE} \cap \text{LIGHT}) < \nu(A \cap E_0)$; if the set of accepting LARGE, LIGHT quadruples and $A \cap E_0$ are both empty, this is $0 \le 0$ rather than $0 < 0$. The resulting inequality $\nu(A \cap \text{LARGE} \cap \text{LIGHT}) \le \frac{80}{7}\cdot 2^{-14t} < \frac{1}{4}\cdot 2^{-3.2t}$ holds unconditionally regardless.
- **Decoupling audit (hostile line-by-line check, lines 197–209):**
  - Event inclusion $A \cap E_1 \subseteq (A \cap \text{LARGE} \cap \text{HEAVY}) \cup \text{SMALL} \cup (A \cap \text{LARGE} \cap \text{LIGHT})$ is exact, giving $\Pr_\nu[H(u, x, f)] \ge \nu(A \cap \text{LARGE} \cap \text{HEAVY}) \ge \frac{1}{2}\cdot 2^{-3.2t}$ (since $\delta t M \ge 1024t > 3.2t + 2$).
  - Because $\nu = \mu_U \times \mu_X \times \mu_F$ is a product measure, Fubini averaging over $x \sim \mu_X$ fixes **one single** $x^* \in \mathcal{X}$ completely independent of $(u, f)$, with $\Pr_{(u, f) \sim \mu_U \times \mu_F}[H(u, x^*, f)] \ge \frac{1}{2}\cdot 2^{-3.2t}$.
  - Substituting $x^*$ into $M_2$ defines $m_2^*(u, m_1) := M_2(u, x^*, m_1)$ and $S^*(u, m_1)$ (equal to $S(u, m_1, m_2^*(u, m_1))$ if LARGE, else $\emptyset$). Crucially, $S^*(u, m_1)$ depends **only** on $(u, m_1)$ and the globally fixed $(p^*, r^*, x^*)$ — it has **zero dependence on $f$ beyond $m_1 = M_1(f)$**.
  - Whenever $H(u, x^*, f)$ holds, the triple $(u, M_1(f), m_2^*(u, M_1(f)))$ is LARGE, so $S^*(u, M_1(f)) = S(u, M_1(f), M_2(u, x^*, M_1(f)))$ and $W(f(u), S^*(u, M_1(f))) \ge t/20$ holds verbatim.
  - Reverse Markov gives $\mu_F(\mathcal{W}) \ge \frac{1}{4}\cdot 2^{-3.2t}$; pigeonhole over the partition $\mathcal{W} = \bigsqcup_{m_1 \in \mathcal{M}_1} (\mathcal{W} \cap \mathcal{B}_{m_1})$ with $|\mathcal{M}_1| \le 2^{\delta t M}$ fixes a single $m_1^* \in \mathcal{M}_1$ with $\mathcal{B}^* := \mathcal{W} \cap \mathcal{B}_{m_1^*}$ satisfying $\mu_F(\mathcal{B}^*) \ge 2^{-3.2t - 2 - \delta t M} \ge 2^{-2\delta t M}$.
  - Defining $S_u := S^*(u, m_1^*)$ completely decouples $\{S_u : u \in \mathcal{U}\}$ from $f \in \mathcal{B}^*$: for every $f \in \mathcal{B}^*$, $M_1(f) = m_1^*$, so $S^*(u, M_1(f)) = S_u$ is the exact same family of sets for all $f \in \mathcal{B}^*$, with $|S_u| \le 100\delta t M$ and $\Pr_{u \sim \mu_U}[W(f(u), S_u) \ge t/20] \ge 2^{-3.2t - 2} \ge 2^{-3.3t}$.
  - Independently simulated end-to-end on 10 random 2-round `B -> A -> B` protocols in Python; exact identity verified.
- **Verdict on Check 5:** **PASS.**

### 6. Multiplicative Chernoff Separation & Marton Contradiction — Lemma 5 (`PROOF.md` lines 213–238)

- **Independence check in Step 1 ($\mu_F(\mathcal{L}) \ge 1/2$):** For a fixed family $\{S_u\}$ and a fixed $u \in \mathcal{U}$, under unconditional $f_0 \sim \mu_F = \mathrm{Unif}([M])^{\otimes tM}$, the $t$ evaluations $f_0^{(1)}(u_1), \dots, f_0^{(t)}(u_t)$ are genuinely i.i.d. $\mathrm{Unif}([M])$, so $Z_r = \mathbf{1}[(r, f_0^{(r)}(u_r)) \in S_u]$ are genuinely independent Bernoullis with $\sum_{r=1}^t \mathbb{E}[Z_r] = |S_u|/M \le 100\delta t$. Lemma 1(2) with $\mu = 100\delta t$, $s = t/40$, and $4000e \approx 10873.13 < 2^{14}$ gives $\Pr_{f_0}[W(f_0(u), S_u) \ge t/40] < 2^{-(410-14)t/40} = 2^{-9.9t}$. Fubini + Markov gives $\mu_F(\mathcal{F} \setminus \mathcal{L}) < 2^{-4.9t} < 1/2$, hence $\mu_F(\mathcal{L}) \ge 1/2$.
- **Independence check in Step 2 ($d_H(\mathcal{B}^*, \mathcal{L}) > 2^{-200} t M$):** For any fixed pair $(f, f_0) \in \mathcal{B}^* \times \mathcal{L}$ with $d_H(f, f_0) \le 2^{-200} t M$, under $u \sim \mathrm{Unif}([M]^t)$, the coordinates $u_1, \dots, u_t$ are independent, so $\Delta_r(u_r) = \mathbf{1}[f^{(r)}(u_r) \neq f_0^{(r)}(u_r)]$ are genuinely independent $\mathrm{Bern}(k_r/M)$ RVs (completely independent of $S_u$) with total mean $\le 2^{-200} t$. Lemma 1(2) with $\mu = 2^{-200}t$, $s = t/40$, and $40e \approx 108.73 < 2^7$ gives $\Pr_u[\Delta(u) \ge t/40] < 2^{-(200-7)t/40} = 2^{-4.825t}$. Pointwise $W(f(u), S_u) \le W(f_0(u), S_u) + \Delta(u)$ holds because both hit counts use the **same** $S_u$ for each $u$; union bound yields $\Pr_u[W(f(u), S_u) \ge t/20] \le 2^{-5t} + 2^{-4.825t} < 2^{-4t} < 2^{-3.3t}$, contradicting Lemma 4(3).
- **Marton Blow-Up Contradiction (Step 3):** Note that $\mathcal{B}^*$ is allowed to depend arbitrarily on $\{S_u\}$ because Marton's Blow-Up Lemma (Lemma 1(4)) applies to **any** two nonempty subsets $\mathcal{B}^*, \mathcal{L} \subseteq [M]^{tM}$. With $N = tM$, $\mu_F(\mathcal{B}^*) \ge 2^{-2\delta t M}$, $\mu_F(\mathcal{L}) \ge 1/2$, $\ln 2 < 1$, $\delta = 2^{-410}$, and $t = M \ge 2^{420}$:
  $$d_H(\mathcal{B}^*, \mathcal{L}) \le \sqrt{\frac{tM}{2} \cdot 2\delta t M \ln 2} + \sqrt{\frac{tM}{2}\ln 2} < 2^{-205} t M + \sqrt{tM} = (2^{-205} + M^{-1}) t M \le (2^{-205} + 2^{-420}) t M < 2^{-200} t M,$$
  contradicting Step 2.
- **Sanity-check failure-mode verification:** Confirmed why the proof properly breaks in all regimes where efficient protocols exist:
  - On 100%-vs-0% promise: Lemma 4 Markov bound fails because $E_0 = \{\sum g = 0\}$ cannot be lower-bounded from $\mathbb{E}[Y] < \frac{73}{320}t$.
  - On 1-round $\mathsf{AM}$: Lemma 2 fails because Merlin's proof depends on the public coins $r$.
  - On 2-round `A -> B -> A` for $\mathrm{Maj}\text{-}\mathrm{PJ}_2$: Alice sends $u$ in Round 1 ($t\log M \ll \delta t M$), so Bob learns $u$ before answering.
  - On $\mathsf{QMA}$: Marriott–Watrous amplification is sequential and increases rounds.
  - On $a = \Omega(t \log M)$ or $c = \Omega(M \log M)$: Lemma 2 ($a \le t/10$) and Lemma 5 ($\delta M = 2^{10}$) require both bounds, matching the trivial $O(\sqrt{n}\log n)$ upper bound up to $\log n$.
- **Verdict on Check 6:** **PASS.**

### 7. Both-Orientation Embeddings into $\mathrm{Maj}\text{-}\mathrm{PJ}_3(n)$ — Theorem 2 (`PROOF.md` §4, lines 242–287)

- **3-round upper bound (`A -> B -> A -> B`):** Exact communication $9\lceil \log_2 n\rceil$ bits; error $\max_{p \in [3/4,1]}(1-p)^2(1+2p) = 5/32 < 1/4 < 1/3$ (and symmetric on $p \in [0, 1/4]$).
- **2-round `A -> B -> A` lower bound:** Player-swapped zero-communication embedding of $\mathrm{Maj}\text{-}\mathrm{PJ}_2^{\mathrm{blk}}(M)$ (where `A'` holds $(u, x_{\mathrm{blk}})$ and plays Bob in $\mathrm{Maj}\text{-}\mathrm{PJ}_3$, while `B'` holds $f_{\mathrm{blk}}$ and plays Alice in $\mathrm{Maj}\text{-}\mathrm{PJ}_3$). Verified that $\iota_r(1) = (r-1)M+1$ are distinct across $r \in [M]$, $f_1, f_3$ depend only on $f_{\mathrm{blk}}$, $f_2, x$ depend only on $(u, x_{\mathrm{blk}})$, and $x(f_3(f_2(f_1(r)))) = x^{(r)}_{f^{(r)}(u_r)}$ identically for every $r \in [M]$. Because Merlin broadcasts $p$ to both players, swapping Alice and Bob preserves the model exactly and produces a 2-round `B' -> A' -> B'` $\mathsf{MA}$ protocol for $\mathrm{Maj}\text{-}\mathrm{PJ}_2^{\mathrm{blk}}(M)$.
- **2-round `B -> A -> B` lower bound:** Orientation-preserving zero-communication embedding ($f_1(r) = \iota_r(u_r)$, $f_2(\iota_r(j)) = \iota_r(f^{(r)}(j))$, $f_3(\iota_r(j)) = \iota_r(1)$ if $h^{(r)}_j = 1$ else $\iota_r(M)$, $x(\iota_r(j)) = \mathbf{1}[j=1]$). Since $M \ge 2^{420} \ge 2$, $\iota_r(1) \neq \iota_r(M)$, giving $x(f_3(f_2(f_1(r)))) = h^{(r)}_{f^{(r)}(u_r)}$ identically for every $r \in [M]$.
- **Cost bound:** Theorem 1(2) implies either $a > \sqrt{n}/10$ or $c > \frac{2^{-410}}{200}\sqrt{n}$; since $a, c \ge 0$, in either case $a + c > \frac{2^{-410}}{200}\sqrt{n} = \Omega(\sqrt{N / \log N})$.
- **Verdict on Check 7:** **PASS.**

### 8. Mechanical & AST Verification (`verify.py` + Independent Checks)

- Ran `.venv/bin/python -u targets/klauck-cs0208006-ma-round-hierarchy/verify.py`: exited `0`, printing `ALL VERIFICATION CHECKS PASSED`:
  - `0. AST_ZERO_FLOAT_AND_TRUEDIV_OK`
  - `1. Exact rational constants, Chernoff/KL/Markov/Pinsker/coupling checks: PASS`
  - `2. Finite exact KL subadditivity + Lemma 4 Markov check (1458 LIGHT pairs): PASS`
  - `3. Exact Marton Blow-Up Lemma verified on [2]^6 and [3]^4 (57 set pairs): PASS`
  - `4. Maj-PJ_3 both-orientation embeddings & exhaustive 3-round protocol (512 coins, exact err=5/32): PASS`
  - `5. Prefix-free parallel concatenation Kraft transcript bound verified: PASS`
- **Independent AST audit:** Confirmed `0` `ast.Div` nodes, `0` float literals, `0` `float` references, and `0` negative integer exponents across `verify.py`. Exact rational Taylor remainders in `exact_exp_upper_unit` and `exact_ln_bounds` (including negative-$m$ bracket swapping) are mathematically rigorous.
- **Independent adversarial checks (in memory, no scratch files left):**
  1. Re-ran `test_2` with **zero tolerance** (`dkl_sum_lo <= kl_total_bits_hi`, `len(S_biased) <= 50 * kl_total_bits_hi`, `term_nats >= 0`) and strict Markov (`prob_e0 > Fraction(7, 80)`): **PASS** on all 1,458 LIGHT pairs.
  2. Verified Marton's Blow-Up Lemma on **asymmetric** product spaces (`Bern(1/8)^6` and `(1/6, 1/3, 1/2)^4`, 100 set pairs) and explicitly constructed the sequential coupling of $(\mu|_A, \mu^{\otimes 4})$ on `Bern(1/8)^4`, verifying exact marginals and $\mathbb{E}[d_H(X, Y)] = 1.592879 \le 2.253936$: **PASS**.
  3. Simulated the full Lemma 3/4 decoupling pipeline on 10 adversarial random deterministic 2-round `B -> A -> B` protocols ($t=2, M=2$, 1,024 inputs each): **PASS**.
  4. Tested both Theorem 2 embeddings on non-divisible-by-4 block sizes $M \in \{2, 3, 5, 7\}$: **PASS**.
- **Verdict on Check 8:** **PASS.**

---

## Minor Non-Blocking Editorial Observations

1. **`PROOF.md` line 194:** In $\frac{7}{80}\,\nu(A \cap \text{LARGE} \cap \text{LIGHT}) < \nu(A \cap E_0) \le 2^{-14t}$, the first `<` should formally be `≤` to cover the degenerate empty-sum case $\nu(A \cap \text{LARGE} \cap \text{LIGHT}) = \nu(A \cap E_0) = 0$. The next inequality $\nu(A \cap \text{LARGE} \cap \text{LIGHT}) < \frac{1}{4}\cdot 2^{-3.2t}$ holds strictly in all cases.
2. **`PROOF.md` line 293 (Section 5, Remark 2):** In the informal frontier remark explaining why $k \ge 4$ remains open, the text writes *"in a $3$-round `B -> A -> B -> A` protocol on $\mathrm{Maj}\text{-}\mathrm{PJ}_3$, Bob holds both the Round-$1$ pointer layer $f_1$ and the final label layer $x$"*; in `Maj-PJ_3` as defined in §1.2, Bob holds $(f_2, x)$ (not $(f_1, x)$). The conceptual barrier described is unchanged, and this remark is outside all theorem statements and proofs.

---

## Final Verdict

**PASS**
