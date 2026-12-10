---
source: Andris Ambainis, Andrew M. Childs, François Le Gall, and Seiichiro Tani, "The quantum query complexity of certification", arXiv:0903.1291 [quant-ph] (Mar 2009), main.tex §"Open questions" L281-293
status: reported
owner: attack-308
started: 2026-12-10T08:52:00Z
updated: 2026-12-10T09:47:00Z
identifiers:
  - arXiv:0903.1291
  - quantum-query-complexity
  - zero-error-quantum
  - balanced-nand-formula
  - certification-complexity
scout: scout-21
---

# Target: Zero-Error Quantum Query Complexity of Regular Balanced NAND Formulas (Ambainis–Childs–Le Gall–Tani 2009)

## Exact Problem Statement

From Andris Ambainis, Andrew M. Childs, François Le Gall, and Seiichiro Tani, *"The quantum query complexity of certification"*, `arXiv:0903.1291` (`main.tex`, Section `\label{sec:open}` *"Open questions"*, L281–293):

> "Since a certificate can be used to verify the value of a formula with zero error in only $O(\sqrt n)$ queries, our result shows in particular that the zero-error quantum query complexity of evaluating a $d$-regular, $k$-level balanced $\mathsf{NAND}$ formula is $O(k^2 d^{(k+1)/2})$. However, the best known lower bound is $\Omega(d^{k/2})$, from the bounded-error case. Is there a faster quantum algorithm for evaluating a formula with zero error that does not work by producing a certificate? (More generally, the relationship between bounded- and zero-error quantum query complexity is poorly understood.)"

*(A related secondary question in the same bullet list, L287: "For constant-degree formulas, there is a logarithmic gap between our lower and upper bounds [for certification]. Is it possible to improve the lower bound or the algorithm (or both)?")*

### Primary Definitions (`main.tex` L60–115, L281–293)

- **$d$-regular, $k$-level balanced $\mathsf{NAND}$ formula $F_{d,k}$:** A rooted complete $d$-ary tree of depth $k$ with $n = d^k$ leaves labeled by distinct Boolean variables $x_1, \dots, x_n \in \{0,1\}$, where every internal node computes the $d$-ary $\mathsf{NAND}$ gate $\mathsf{NAND}(y_1, \dots, y_d) = \neg(y_1 \land \dots \land y_d)$.
- **Zero-error (Las Vegas) quantum query complexity $Q_0(f)$ and $Q_0^{\mathrm{exp}}(f)$:** $Q_0(f)$ is the minimum worst-case query count of a three-outcome quantum algorithm outputting in $\{0,1,\bot\}$ with zero error and $\Pr[\bot] \le 1/2$, while $Q_0^{\mathrm{exp}}(f)$ is the minimum expected query count of a zero-error quantum algorithm halting with probability $1$ (related up to a factor of $2$ by Markov truncation: $Q_0(f) \le 2 Q_0^{\mathrm{exp}}(f)$).
- **Bounded-error quantum query complexity $Q(f)$:** $Q(F_{d,k}) = \Theta(d^{k/2}) = \Theta(\sqrt{n})$.
- **$b$-certification complexity:** Finding a minimal certificate proving $F_{d,k}(x) = b$ requires $\tilde\Theta(d^{(k+1)/2})$ quantum queries for $b = 0$ and $\tilde\Theta(d^{k/2})$ quantum queries for $b = 1$ (main theorem of `0903.1291`). Notice the asymmetry between $0$-certificates (size $d^{\lceil k/2 \rceil}$) and $1$-certificates (size $d^{\lfloor k/2 \rfloor}$)! In particular, for $k = 2$, $F_{d,2}(x) = \mathsf{OR}_d \circ \mathsf{AND}_d$ on $n = d^2$ variables:
  - $Q(F_{d,2}) = \Theta(d) = \Theta(n^{1/2})$,
  - $0$-certificate verification takes $O(\sqrt{d^2}) = O(d)$, finding a $0$-certificate takes $\tilde\Theta(d^{3/2}) = \tilde\Theta(n^{3/4})$!
  - **Target question (even for $k = 2$!):** Determine $Q_0(F_{d,k})$ — specifically, is $Q_0(F_{d,2}) = o(d^{3/2})$ (for example, $O(d)$ or $O(d^{5/4})$ via a non-certifying zero-error algorithm), **or** does $Q_0(F_{d,k}) = \Omega(d^{(k+1)/2})$ (or $\omega(d^{k/2})$) hold for $k = 2$ (and general constant $k$)?

### Scope & Explicit Non-Goals

- Note that `F_{d,2}` is literally $\mathsf{OR}_d \circ \mathsf{AND}_d$, which has $n = d^2$ variables and $C_0(F_{d,2}) = C_1(F_{d,2}) = d$! Be careful NOT to confuse **zero-error evaluation** $Q_0(F_{d,2})$ with **bounded-error evaluation** $Q(F_{d,2}) = \Theta(d)$ or **exact evaluation** $Q_E(F_{d,2})$ (note $Q_0(f) \le Q_E(f) \le n$ and for $\mathsf{OR}_d \circ \mathsf{AND}_d$, $Q_0(F_{d,2}) = O(d^{3/2})$ already beats $Q_E(F_{d,2}) = \Theta(d^2)$!).
- Also keep track of recent work on $Q_0$ and operational certification complexity (e.g., `arXiv:2609.26757`, *"Certification complexity of Boolean functions"*, Sep 2026) — verify whether it bounds $Q_0(\mathsf{OR}_d \circ \mathsf{AND}_d)$!

### Origin Year & P vs NP Connection

- **Origin year:** 2009 (`arXiv:0903.1291`, Mar 2009; extending Buhrman–Cleve–de Wolf–Zalka `cs/9904019` and Aaronson *CCC* 2003 / *JCSS* 2008).
- **Connection to P vs NP:** Separating zero-error from bounded-error quantum query complexity on $\mathsf{OR}_d \circ \mathsf{AND}_d$ probes the power of error/certification in query models (the $\mathbf{ZPP}$ vs $\mathbf{BPP}$ / $\mathbf{ZQP}$ vs $\mathbf{BQP}$ analogue for constant-depth formulas), directly linked to Ambainis's polynomial-degree/rational-degree lower-bound barriers.

## Gate 1 Novelty Verification (`2026-12-10T08:19:09Z`–`08:25:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `0903.1291`.
- `tools/novelty_grep.py "0903.1291" "certification" "Ambainis-Childs"`: `0` relevant hits across `172` files (`argus-mathematics` matches are unrelated Lean certification logs).
- `tools/isitsolved_watch.py query "0903.1291"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt` (`preprints/`): `0` hits.
- Web literature check (2009–2026): Checked `"Ambainis" "Childs" "certification" "NAND" "zero-error" OR "0903.1291"` and spotted `arXiv:2609.26757` (*"Certification complexity of Boolean functions"*, Sep 2026 — studies $Q_0$ and $Q_E$ via operational certification complexity, worth checking specifically in Gate 2!). No known settlement of $Q_0(F_{d,k})$ between $\Omega(d^{k/2})$ and $O(k^2 d^{(k+1)/2})$ found.
- **Cached primary source:** `tools/.arxiv_cache/eprint/0903.1291/main.tex` (`arXiv:0903.1291`, Mar 2009; published in *Quantum Inf. Comput.* 10(3–4):181–188, 2010, `DOI:10.26421/qic10.3-4-1`); also `tools/.arxiv_cache/eprint/cs_9904019/focs99.tex` (`BCWZ99`, *FOCS* 1999, `DOI:10.1109/sffcs.1999.814607`).

## Deep Gate 2.5 & Gate 3 Novelty Receipts (`2026-12-10T09:14:18Z`, `watch-l`)

- **Verdict:** **`PASS — 100% NOVEL`** (`0` collisions; full receipts in [notes/novelty-gate2.5.md](notes/novelty-gate2.5.md) and [notes/novelty-gate3.md](notes/novelty-gate3.md)).
- Confirmed `arXiv:2609.26757` / `ECCC TR26-206` (§§6.3–6.5 read verbatim) does NOT bound $\widehat{\mathrm{osdeg}}(\mathrm{Tribes})$, $Q_0(\mathsf{OR}_M \circ \mathsf{AND}_N)$, or $Q_0(F_{d,k})$; confirmed `KSW07` (`quant-ph/0402123` §4.1–4.2) addresses only multi-output $\mathsf{OR}_n^{(k)}$; confirmed `BCWZ99` (`cs/9904019` / `10.1109/sffcs.1999.814607`, `OC=48`) and all `>=2016` citers plus live trackers have `0` collisions.

## Candidate Resolution (`attack-308`)

- **Proof:** [PROOF.md](PROOF.md) | **Exact Verifier:** [verify.py](verify.py) (pure stdlib exact arithmetic, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Results proved:**
  1. **Theorem 1 (Master Polynomial Bound):** For $f_{M,N} = \mathsf{OR}_M \circ \mathsf{AND}_N$ ($M,N \ge 1$) and any real multilinear polynomial $p$ of degree $D$ with $p = 0$ on $f_{M,N}^{-1}(1)$ and $p \in [\epsilon, \beta]$ on $f_{M,N}^{-1}(0)$ ($\tilde\epsilon = \epsilon/\beta \in (0,1]$): $D \ge M$ and $\cosh^2(\frac{D-M}{2}\ln\frac{1+\sqrt{\delta}}{1-\sqrt{\delta}}) \ge \tilde\epsilon(\frac{N\delta}{1-(1-\delta)^N})^M$ for all $\delta \in (0,1)$, yielding $D > \frac{1}{4}\tilde\epsilon^{1/(2M)} M\sqrt{N}$ universally, $D > \frac{1}{4} M\sqrt{N}$ for $\tilde\epsilon = 1/2$, and $D > M + (1 - \frac{e^2}{N})\frac{1}{e} M\sqrt{N}$ for $\tilde\epsilon = 1/2, N \ge 8$.
  2. **Corollary 2:** $Q_0(\mathsf{OR}_M \circ \mathsf{AND}_N) = Q_0^{\mathrm{exp}}(\mathsf{OR}_M \circ \mathsf{AND}_N) = \Theta(M\sqrt{N} + N)$, $Q_{1,\epsilon}(\mathsf{AND}_M \circ \mathsf{OR}_N) > \frac{1}{8}\epsilon^{1/(2M)} M\sqrt{N}$ (strong direct product: $T \le \alpha M\sqrt{N} \implies \epsilon < (8\alpha)^{2M}$), and $\widehat{\mathrm{osdeg}}_\varepsilon(\mathsf{OR}_M \circ \mathsf{AND}_N) = \Theta_\varepsilon(M\sqrt{N} + N)$ for every $\varepsilon \in (0,1)$.
  3. **Theorem 3 (Resolution of ACLT 2009/2010 §Open questions L289 & BCWZ99):** For all $d \ge 2, k \ge 1$: for odd $k$, $F_{d,k}$ restricts to $\mathsf{NAND}_{d^{(k+1)/2}}$ giving $Q_0(F_{d,k}), Q_0^{\mathrm{exp}}(F_{d,k}) \ge d^{(k+1)/2}$; for even $k$, $F_{d,k}$ restricts to $\mathsf{OR}_{d^{k/2}} \circ \mathsf{AND}_d$ giving $Q_0(F_{d,k}) > \frac{1}{8} d^{(k+1)/2}$, $Q_0^{\mathrm{exp}}(F_{d,k}) > \frac{1}{16} d^{(k+1)/2}$, and asymptotically $(\frac{1}{2e} - o(1))d^{(k+1)/2}$ as $d \to \infty$. Thus $Q_0(F_{d,2}) = \Theta(d^{3/2}) = \Theta(n^{3/4})$ and $Q_0(F_{d,k}) = \Theta(d^{(k+1)/2})$ for every constant $k \ge 1$ (answering L289 in the negative).
  4. **Corollary 4:** On $F_{d,2}$ (note $C_0(F_{d,2}) = C_1(F_{d,2}) = d$), $Q(F_{d,2}) = \Theta(d)$, $\mathrm{rdeg}(F_{d,2}) = d$, and $Q_0^{\mathrm{cert}}(F_{d,2}) = Q_E^{\mathrm{cert}}(F_{d,2}) = \Theta(d)$, whereas $\widehat{\mathrm{osdeg}}_{1/2}(F_{d,2}) = Q_0(F_{d,2}) = \Theta(d^{3/2})$.
- **Explicit Scope Boundary:** For growing depth $k = \omega(1)$ (e.g., constant $d = 2$, $k = \log_2 n$), the polylogarithmic $O(k^2)$ gap between $\Omega(d^{(k+1)/2})$ and ACLT's $O(k(1 + k\frac{\log d}{\sqrt{d}})d^{(k+1)/2})$ upper bound (ACLT's separate first open question at L287) remains open and is not closed here.

