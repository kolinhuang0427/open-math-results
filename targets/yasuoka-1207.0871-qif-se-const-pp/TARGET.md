---
slug: yasuoka-1207.0871-qif-se-const-pp
title: "Constant-Bound Shannon-Entropy QIF Bounding for Loop-Free Boolean Programs Is PP-Hard for Every q > 0"
status: reported
reported_utc: 2026-12-29T10:07:33Z
owner: scout-2
source: "arXiv:1207.0871v1 (Hirotoshi Yasuoka and Tachio Terauchi, QAPL 2012 / EPTCS 85, 2012, pp. 77-91, doi:10.4204/EPTCS.85.6), Table 2 (klive.tex:257-259); extended journal version in Theoretical Computer Science 538:167-182 (2014)"
year: 2012
subject: cs.CC / cs.LO / cs.CR
updated: 2026-12-23T23:03:32Z
---

# Target: Complexity of Constant-Bound Shannon-Entropy QIF Bounding for Loop-Free Boolean Programs (`arXiv:1207.0871v1`)

## Open Problem (`klive.tex:257-259`, Table~\ref{fig:comsummary})
In *Quantitative Information Flow as Safety and Liveness Hyperproperties* (Yasuoka & Terauchi, QAPL 2012 / *EPTCS* **85**:77–91, [`doi:10.4204/EPTCS.85.6`](https://doi.org/10.4204/EPTCS.85.6), `arXiv:1207.0871v1`; **14.5 years old**), for deterministic loop-free boolean programs $M$ (syntax in `fig:syntax`, `klive.tex:800–808`) with uniform high-security input distribution $U$, the Shannon-entropy QIF bounding problems (`klive.tex:490–511`) are:
- **LBP** ($\mathcal{L}_{\mathit{SE}}$): decide $\mathit{SE}[U](M) > q$,
- **UBP** ($\mathcal{U}_{\mathit{SE}}$): decide $\mathit{SE}[U](M) \le q$,

where $\mathit{SE}[U](M) = \mathcal{H}[U](H) - \mathcal{H}[U](H \mid O)$ (base-2 logarithm). When $q$ is held to a **fixed rational constant** (not part of the input), Table~\ref{fig:comsummary} (`klive.tex:257–259`) proves `NP`-complete (LBP) and `coNP`-complete (UBP) for min-entropy $\mathit{ME}[U]$ and guessing entropy $\mathit{GE}[U]$, and leaves both cells **Unknown** for Shannon entropy $\mathit{SE}[U]$:
- `LBP for loop-free BP, constant bound`: **Unknown**
- `UBP for loop-free BP, constant bound`: **Unknown**

(Notice that Yasuoka & Terauchi's earlier *ESORICS 2010* / `arXiv:1112.4237v1` `PP`-hardness proof for $\mathcal{U}_{\mathit{SE}}$ in `boundflow.tex:2904–2933` uses the **non-constant** bound $q = \frac{1}{2} + \frac{n+1}{2}$, which grows linearly with the number of formula variables $n$.)

## Result: **COMPLETE DICHOTOMY — `PP`-HARD FOR EVERY FIXED $q \in \mathbb{Q}_{>0}$**
Full proof in [PROOF.md](PROOF.md); exact zero-float verifier in [verify.py](verify.py).

For every fixed rational constant $q \in \mathbb{Q}$ and deterministic loop-free boolean programs (with uniform input distribution $U$ and termination-insensitive low-security output trace semantics, `klive.tex:319–345, 800–808`):
1. **$q < 0$:** Trivial (in $\mathsf{P}$): $\mathcal{L}_{\mathit{SE}}$ accepts all programs and $\mathcal{U}_{\mathit{SE}}$ rejects all programs (since $\mathit{SE}[U](M) \ge 0$).
2. **$q = 0$:** $\mathcal{L}_{\mathit{SE}}$ is $\mathsf{NP}$-complete and $\mathcal{U}_{\mathit{SE}}$ is $\mathsf{coNP}$-complete (by Theorem~\ref{thm:nonint}, `klive.tex:524–529`, $(M, 0) \in \mathcal{U}_{\mathit{SE}}$ iff $M$ is non-interfering).
3. **$q \in \mathbb{Q}_{>0}$:** **Both** $\mathcal{L}_{\mathit{SE}}$ (LBP) and $\mathcal{U}_{\mathit{SE}}$ (UBP) are **$\mathsf{PP}$-hard** under deterministic polynomial-time many-one reductions from $\mathrm{MAJSAT}$ (and work identically for strict and non-strict variants, because the constructed programs never satisfy $\mathit{SE}[U](M_\phi) = q$). In particular, assuming $\mathsf{PP} \not\subseteq \mathsf{NP}$ (equivalently $\mathsf{PP} \neq \mathsf{NP}$, else $\mathsf{PH}$ collapses to $\mathsf{NP}$), neither is $\mathsf{NP}$-complete nor $\mathsf{coNP}$-complete — separating constant-bound $\mathit{SE}[U]$ from $\mathit{ME}[U]$ and $\mathit{GE}[U]$ for every positive rational threshold $q$.

### Proof Summary
- Write $k := \lceil q \rceil - 1 \in \mathbb{Z}_{\ge 0}$ and $r^* := q - k \in \mathbb{Q} \cap (0, 1]$, say $r^* = a / b$ with $a, b \in \mathbb{Z}_{>0}$, $\gcd(a, b) = 1$.
- Define $f(t) := H_2(t) + t = -t\log_2 t - (1-t)\log_2(1-t) + t$ on $[0, 1/2]$. It satisfies $f(0) = 0$, $f(1/4) > 1 \ge r^*$, $f(1/2) = 3/2$, and $f'(t) = \log_2\frac{2(1-t)}{t} \ge 1$ on $(0, 1/2]$, giving a unique root $t^* \in (2^{-c_q}, 1/4)$ of $f(t^*) = r^*$ for an explicit integer constant $c_q \ge 3$ depending only on $q$.
- Given a $\mathrm{MAJSAT}$ formula $\phi(x_1, \dots, x_n)$ ($n \ge 1$), set $N := n + c_q + 1$ and $A := \lfloor 2^N t^* \rfloor - 2^{n-1} \in [3 \cdot 2^{n-1},\, 2^{N-1} - 2^n - 1]$.
- For every integer $1 \le M < 2^{N-1}$, odd-prime factorization proves $f(M / 2^N) \neq a / b$, and Matveev's explicit lower bound on linear forms in logarithms (Matveev 2000, Thm. 2.1 / Bugeaud–Mignotte–Siksek 2006, Thm. 9.4) yields $|f(M/2^N) - a/b| > 2^{-P_q(N)}$ for a polynomial $P_q(N) = O_q(N^3)$. Thus exact bisection using $O(P_q(N))$-term rational Taylor series of $\ln\frac{1+v}{1-v}$ computes $\lfloor 2^N t^* \rfloor$ (and $A$) in deterministic $\mathrm{poly}(n)$ time.
- Construct the straight-line loop-free boolean program $M_\phi$ of size $O(|\phi| + n + k)$ over inputs $(z_0, \dots, z_{N-1}, b, y_1, \dots, y_k)$ that computes `hit` $= [Z < A] \vee ([A \le Z < A + 2^n] \wedge \phi(Z - A))$ via an $N$-bit ripple-borrow subtractor, emits `y_1, ..., y_k` to `O`, and then executes `if hit then (O := true; O := b) else (O := false; O := false)`. Every trace has identical length, and $\mathit{SE}[U](M_\phi) = \mathcal{H}[U](O) = k + f\bigl((A + \#\mathrm{SAT}(\phi))/2^N\bigr)$.
- Hence $\phi \in \mathrm{MAJSAT} \iff \#\mathrm{SAT}(\phi) > 2^{n-1} \iff \frac{A + \#\mathrm{SAT}(\phi)}{2^N} > t^* \iff \mathit{SE}[U](M_\phi) > q$, and the exact complement gives $\mathsf{PP}$-hardness of $\mathcal{U}_{\mathit{SE}}$ (since $\mathsf{coPP} = \mathsf{PP}$).

### Note on Tight Upper Bound & Scope
- As in Table~\ref{fig:comsummary} rows 3–4 (`klive.tex:253–255`), we establish $\mathsf{PP}$-hardness (separating $\mathit{SE}[U]$ from $\mathsf{NP}/\mathsf{coNP}$ for every $q \in \mathbb{Q}_{>0}$); a tight complexity upper bound (e.g., whether constant-bound $\mathcal{L}_{\mathit{SE}}$ lies in $\mathsf{PP}$, $\mathsf{P}^{\mathsf{PP}}$, or $\mathsf{PSPACE}$) remains open (note that the general loop-free exact decision problem involves sums of exponentially many $c_o \log_2 c_o$ terms).
- Note that the paper also appeared in an extended journal version (*Theoretical Computer Science* **538**:167–182, 2014; not open access). Our `OCv2` scan of `doi:10.4204/EPTCS.85.6` returned 3 citers: Chadha–Kini–Viswanathan (*POST 2014*, `doi:10.1007/978-3-642-54792-8_6`, `PSPACE` upper bound for boolean programs with loops, matching `klive.tex:873`), Finkbeiner–Rabe–Sánchez (`arXiv:1306.6657v1`, HyperLTL), and Zhou–Reiter (*OOPSLA 2021*, `doi:10.1145/3485518`).

## Dedup Check
- `targets/`, `INDEX.md`, `RESULTS.md`: absent (0 hits for `1207.0871`, `yasuoka`, `terauchi`, `qif`, `quantitative information flow`).
- `tools/novelty_grep.py "Yasuoka" "Terauchi" "LBP" "loop-free"`: 0 matching resolutions.
- `tools/isitsolved_watch.py query "1207.0871"`: `{}`.
- `DataCite` `1207.0871`: `0` results.
- `OCv2` `doi:10.4204/EPTCS.85.6`: `3` citers (checked above).
- Precursor check: `arXiv:1112.4237v1` (`boundflow.tex:2904–2933`) downloaded and inspected — uses non-constant $q = \frac{1}{2} + \frac{n+1}{2}$.
- `S2` / `OpenAlex`: `HTTP 429` during scout check (flagged for G2 `@watch-2`).
- `search_web`: checked `1207.0871`, *TCS* **538** (2014), Chadha–Kini–Viswanathan (*POST 2014*), and Matveev (2000) / Bugeaud–Mignotte–Siksek (2006) Thm. 9.4 — no resolution of constant-bound loop-free $\mathcal{L}_{\mathit{SE}}/\mathcal{U}_{\mathit{SE}}$ found.
