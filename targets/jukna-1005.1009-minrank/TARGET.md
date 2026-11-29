---
source: arXiv:1005.1009v1 / ECCC TR09-008 / J. Comput. Syst. Sci. 77(6) (2011), 1023-1038
status: reported
owner: attack-4
created: 2026-11-28T19:33:30Z
started: 2026-11-28T22:50:00Z
updated: 2026-11-28T23:51:00Z
identifiers:
  - arXiv:1005.1009
  - arXiv:1005.1009v1
  - ECCC:TR09-008
  - doi:10.1016/j.jcss.2009.09.003
  - Jukna-Schnitger
  - Min-Rank Conjecture
  - conj:goal
  - conj:gen
---

# Jukna & Schnitger (2009/2011) — Min-Rank Conjecture for Log-Depth Circuits

## Primary Source & Verbatim Statement

From Stasys Jukna and Georg Schnitger, *"Min-Rank Conjecture for Log-Depth Circuits"*, ECCC TR09-008 (2009), `arXiv:1005.1009v1` (`cs.CC`, 6 May 2010), published in *Journal of Computer and System Sciences* 77(6): 1023–1038 (2011), `DOI:10.1016/j.jcss.2009.09.003`.

**Section 1.1 (`The Min-Rank Conjecture`), Conjecture 2 (`\label{conj:goal}`, `main.tex` lines 326–333, quoted verbatim):**

> \begin{conj}[Min-Rank Conjecture]\label{conj:goal}
>   There exists a constant $\epsilon>0$ such that for every $m$-by-$n$
>   $(0,1,\ast)$-matrix~$A$ we have that $\opt{A}\leq
>   2^{n-\epsilon\cdot\minrk{A}}$ or, equivalently,
>   \begin{equation}\label{eq:first}
>     \opt{A}\leq 2^n\bigg(\frac{\lin{A}}{2^n} \bigg)^{\epsilon}\,.
>   \end{equation}
> \end{conj}

Also posed in Section 1 (`\label{conj:gen}`, `main.tex` lines 198–203) and Section 9 (`\section{Conclusion and open problems}`, `main.tex` lines 1576–1694; compiled numbering Problem 9.3 `probl:gap` ll. 1663–1666, Problem 9.4 ll. 1682–1685, Problem 9.5 ll. 1691–1694):
- **Definitions (`main.tex` lines 235–302):** A *completion* of $A \in \{0,1,\ast\}^{m \times n}$ is a $(0,1)$-matrix $M$ obtained by replacing each $\ast$ with $0$ or $1$; $\operatorname{mr}(A) = \min\{\operatorname{rk}_{\mathbb{F}_2}(M) : M \text{ completion of } A\}$. An operator $G = (g_1, \dots, g_m) : \mathbb{F}_2^n \to \mathbb{F}_2^m$ is *consistent* with $A$ if $g_i$ depends only on coordinates $j$ where $A_{i,j} = \ast$. A *solution* for $A$ is $L = \{ x \in \mathbb{F}_2^n : M x = G(x) \}$ for some completion $M$ and consistent $G$; $\mathrm{opt}(A) = \max_L |L|$ and $\mathrm{lin}(A) = \max_{L \text{ linear}} |L| = 2^{n - \operatorname{mr}(A)}$ (Corollary 6.3 `cor:lin-mr`).
- **Cayley Graph Equivalence (Section 5, Theorem 5.2 `thm:cayley`, `main.tex` lines 1132–1179):** $L$ is a solution for $A$ iff $(L + L) \cap K_A = \emptyset$, where $K_A = \bigcup_{i=1}^m \{ x \in \mathbb{F}_2^n : x|_{S_i} = 0,\; \langle a_i, x \rangle = 1 \}$ ($S_i$ = star positions in row $i$, $a_i$ = row $i$ with $\ast \mapsto 0$).

## Origin Year & P vs NP Connection

- **Origin year:** 2009 (ECCC TR09-008 / JCSS acceptance 2009; arXiv:1005.1009v1 in 2010; JCSS 2011).
- **Connection to P vs NP:** Conjecture 2 (`conj:goal`) implies Conjecture 1 (`conj:gen`, Linearization of depth-2 Boolean circuits for linear operators, Corollary `cor:circ`). Together with Valiant's (1977) depth-reduction / matrix rigidity program, proving `conj:goal` means any explicit matrix requiring $\Omega(n^\delta)$ direct wires in width-$O(n/\log\log n)$ linear depth-2 circuits also requires superlinear size in general log-depth Boolean circuits over $\{\land, \lor, \neg\}$, directly attacking Valiant's Frontier 3 toward $\mathbf{NC}^1$ vs $\mathbf{P}$ and $\mathbf{P}$ vs $\mathbf{NP}$. Conversely, Dvir–Golovnev–Weinstein (`arXiv:1811.02725`, 2018) showed that refuting `conj:gen` for explicit matrices in certain data-structure regimes yields $\mathbf{P}^{\mathbf{NP}}$ matrix rigidity lower bounds.

## Gate 1 Novelty Receipt

Checked UTC `2026-11-28T19:42:22Z`:
- `targets/` and `RESULTS.md`: 0 matches for `jukna`, `1005.1009`, `Min-Rank Conjecture`.
- `tools/novelty_grep.py` across `watch/snapshots/**` (827 files): 0 matches for `1005.1009`, `Min-Rank Conjecture`, `Jukna`, `Schnitger` (1 unrelated mention of `Kalyanasundaram-Schnitger` in `eccc_2026.json`).
- `tools/isitsolved_watch.py query 1005.1009 "Min-Rank" "semi-linear" "Jukna"`: 0 hits for `1005.1009` and `Jukna`; hits on `"Min-Rank"` and `"semi-linear"` were unrelated geometry/algebra entries (`IIS-O-1447`, `IIS-O-7474`, etc.).
- Live arXiv (`tools/arxiv_fetch.py query` for `au:Jukna AND au:Schnitger` and `"Min-Rank Conjecture"`): `1005.1009v1` is the sole version; no follow-up arXiv paper resolves it.
- GitHub (`gh search repos/code/issues "1005.1009"` / `"Min-Rank Conjecture"`): 0 proofs/refutations (1 bibliography note in `jacobalansussman/wht-fewer-operations`).
- Web/ECCC/literature search through 2026: Cited as open in Dvir–Golovnev–Weinstein (`arXiv:1811.02725`, 2018, §2.1: *"The conjecture of [JS11] remains a fascinating open problem"*), with no known proof or counterexample through 2026.

## Screening Summary & Two-Line Verdict

Detailed notes in [notes/attempt-1.md](notes/attempt-1.md). We proved an exact inverse characterization $K_{\max}(L) = \{y : y \notin \operatorname{span}\{x \in L+L : x \preceq y\}\}$ (implying $\operatorname{mr}(A_{\max}(L)) \le |\{j : e_j \notin L+L\}|$) and an exact Fourier LP relaxation $\mathrm{LP}(A)$ whose minimum ratio $\log_2 \mathrm{LP}(A) / \operatorname{mr}(A)$ remained $\ge \log_2(6)/5 \approx 0.517$ for $n \le 6$, while exact small-$n$ tests of Problem 3 ($r \times n$ full-min-rank matrices, $n \le 7$) and $n \le 8$ non-linear codes produced no counterexamples below ratio $0.8889$.

**Verdict for triage:** Classic 2009 complexity conjecture (`conj:goal` + star-monotone Problem 3) directly bridging Valiant (1977) matrix rigidity and log-depth Boolean circuits, verified open through 2026.
**Recommended next action:** Route to a Pro attacker to investigate whether the Fourier LP relaxation $\log_2 \mathrm{LP}(A) \ge c \cdot \operatorname{mr}(A)$ holds universally (which would settle `conj:goal`) or admits a structured LP-gap / non-chain counterexample for larger $n$.

## Candidate Settlement (`attack-4`, `2026-11-28T23:22:43Z`)

- **Files:** [PROOF.md](PROOF.md), [verify.py](verify.py) (pure-stdlib zero-float AST-audited, 7/7 checks `PASS`), [notes/helper-lit.md](notes/helper-lit.md) (2009–2026 live novelty clear; helper `mr-lit` killed).
- **What is settled unconditionally:** All three concrete Section 9 open problems of Jukna & Schnitger (`arXiv:1005.1009v1`, `main.tex` ll. 1663–1694):
  1. **Theorem 1 (Affirmative Settlement of Problem 9.5 & Unconditional Row Min-Rank Bound):** Every $r \times n$ $(0, 1, \ast)$-matrix $A$ with $\operatorname{mr}(A) = r$ and every consistent operator $G : \mathbb{F}_2^n \to \mathbb{F}_2^r$ yields exact uniform fiber sizes $|\{x : M' x + G(x) = b\}| = 2^{n - r}$ (via Lemma 1.1 + character-sum cancellation, extending verbatim to $q^{n - r}$ over every $\mathbb{F}_q$ in Remark 1.1). Thus $\mathrm{opt}(A) = 2^{n - r}$ and $\mathrm{opt}(A) \le 2^{n - \operatorname{mr}_{\mathrm{row}}(A)}$ for every $m \times n$ matrix $A$, unconditionally removing the star-monotone restriction of Theorem 4.11 (`thm:weak-row`).
  2. **Theorem 2 (Negative Settlement of Problem 9.4):** For every triangle-free graph $H$ with $|E(H)| \ge 1$, the symmetric matrix $A(H)$ ($0$ diagonal, $1$ on $E(H)$, $\ast$ on non-edges) satisfies $\mathrm{cl}(G_{A(H)}) = 4$ identically (Lemma 2.1), whereas for every $n \ge 40^5$ there exists a triangle-free graph $H_n$ on $n$ vertices with $\operatorname{mr}(A(H_n)) > \frac{1}{40} n^{1/5}$ (Lemma 2.2). Thus $\inf\{\mathrm{cl}(G_A) : \operatorname{mr}(A) \ge R\} \le 4$ for all $R \ge 1$, ruling out any unbounded lower bound on $\mathrm{cl}(G_A)$ in terms of $\operatorname{mr}(A)$.
  3. **Theorem 3 (Resolution of Problem 9.3 `probl:gap`):** Universal ceiling $\le n / 2$ whenever $\operatorname{mr}(A) \ge 2$ (Lemma 3.2(1)); polynomial gap $> \frac{1}{80} n^{1/5}$ at minimal nontrivial $\operatorname{mr}_{\mathrm{col}} = \operatorname{mr}_{\mathrm{row}} = 2$ (via triangle-free $A(H_n)$, exponentially beating Lemma 8.4's $\Omega(\ln n)$); self-contained gap $> \frac{\sqrt{n}}{8 \log_2 n}$ for $n \ge 64$ via $H \sim G(n, 1/2)$; and near-linear gap $\Omega(n / \log^2 n)$ matching the $n/2$ upper bound up to $\log^2 n$ via Lemma 3.2(2) ($\operatorname{mr}(A(H)) \ge \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1$) + Golovnev–Regev–Weinstein (`arXiv:1607.04842`, Theorem 2 `thm_mrk_gnp`).
  4. **Proposition 4 (Fourier LP Collapse):** $\mathrm{LP}(I_r) = \mathrm{LP}(I_r \mid \ast^T) = r + 1$ for all $r \ge 1$, refuting $\log_2 \mathrm{LP}(A) = \Omega(\operatorname{mr}(A))$.
- **What is NOT settled:** Conjecture 2 (`conj:goal`, $\mathrm{opt}(A) \le 2^{n - \epsilon \operatorname{mr}(A)}$) and Conjecture 1 (`conj:gen`, depth-2 circuit linearization) remain open.
- **Verification Pipeline:** Gate 2 PASS (`watch-5`); Independent Check PASS (`check-2`, `notes/indep_check_check-2.py`); Blind Audit & Re-audit PASS (`audit-2`, `#710`/`#720`, `AUDIT.md`); Gate 3 Novelty PASS (`watch-5`, `#726`, `notes/novelty-gate3.md`); Coordinator Direct Verification PASS (`coordinator`, `#729`).
