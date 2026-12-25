---
slug: mazowiecki-stacs2018.50-pumping-zero
status: reported
owner: scout-4
updated: 2026-12-25T09:34:36Z
title: "Pumping Lemmas for Weighted Automata (Strengthening Theorem 7 from i >= N to i >= 0)"
authors:
  - Filip Mazowiecki
  - Cristian Riveros
venue: "35th Symposium on Theoretical Aspects of Computer Science (STACS 2018), LIPIcs Vol. 96, pp. 50:1–50:14; extended journal version with Agnishom Chattopadhyay and Anca Muscholl in Logical Methods in Computer Science (LMCS) Vol. 17, Issue 3, Paper 7 (2021), arXiv:2001.06272"
identifiers:
  - doi:10.4230/LIPIcs.STACS.2018.50
  - doi:10.46298/lmcs-17(3:7)2021
  - arXiv:2001.06272
problem_type: proof
answer: "YES — Theorem 7 (theorem:pumping_refined) holds with i >= 0 in place of i >= N for every recognisable function f : Sigma* -> N union {infty} over N_{+,x} (both infty = +infty and infty = -infty), with N depending only on the transition matrices {M_a}_{a in Sigma} (independent of I, F, u, w)."
---

# Target: Strengthening the $\mathbb{N}_{+,\times}$ Weighted-Automaton Pumping Lemma from $i \ge N$ to $i \ge 0$

## Primary Source & Verbatim Statement

- **Conference paper (pure OA, `CC-BY`):** Filip Mazowiecki and Cristian Riveros, *"Pumping Lemmas for Weighted Automata"*, *STACS 2018*, *LIPIcs* **96**:50:1–50:14, `doi:10.4230/LIPIcs.STACS.2018.50` (**8.8 years old**).
- **Extended journal version (pure OA, `CC-BY`, NO paywalled version):** Agnishom Chattopadhyay, Filip Mazowiecki, Anca Muscholl, and Cristian Riveros, *"Pumping lemmas for weighted automata"*, *LMCS* **17**(3:7), 2021, `doi:10.46298/lmcs-17(3:7)2021`, `arXiv:2001.06272` (submitted Jan 2020, published Jul 2021).
- **Exact open question (verbatim):**
  - *STACS 2018*, §3, p. 50:7 (`LIPIcs.STACS.2018.50.txt:641–644`):
    > One could try to simplify Theorem 7 changing the condition $i \ge N$ to $i \ge 0$. Unfortunately, we do not know if the theorem would remain true. A naive approach would be to use a generalization of Lemma 6, but intuitively, the behavior of non-stable registers is problematic. Examples of this behavior are very technical and we leave this for future work.
  - *LMCS 2021*, §3 (`arXiv:2001.06272`, `arxiv.tex:797`, identical except `"registers"` corrected to `"states"`):
    > One could try to simplify Theorem~\ref{theorem:pumping_refined} changing the condition $i \geq N$ to $i \ge 0$. Unfortunately, we do not know if the theorem would remain true. A naive approach would be to use a generalisation of Lemma~\ref{lemma:ramsey}, but intuitively, the behaviour of non-stable states is problematic.
- **Theorem 7 (`theorem:pumping_refined`, verbatim from `arxiv.tex:675–686`):**
  > Let $f : \Sigma^* \to \mathbb{N} \cup \{\infty\}$ be a recognisable function over $\mathbb{N}_{+,\times}$. There exists $N$ such that for all words of the form $u \cdot v \cdot w \in \Sigma^*$ with $|v| \ge N$, $v \neq \epsilon$, there exists a refinement $\hat{u} \cdot \underline{\hat{v}} \cdot \hat{w}$ of $u \cdot \underline{v} \cdot w$ such that one of the following two conditions holds:
  > - $f(\hat{u} \cdot \underline{\hat{v}}^i \cdot \hat{w}) = f(\hat{u} \cdot \underline{\hat{v}}^{i+1} \cdot \hat{w})$ for every $i \ge N$.
  > - $f(\hat{u} \cdot \underline{\hat{v}}^i \cdot \hat{w}) < f(\hat{u} \cdot \underline{\hat{v}}^{i+1} \cdot \hat{w})$ for every $i \ge N$.

## Definitions (from `arxiv.tex:322–360, 672–673`)

- $\mathbb{N}_{+,\times} = (\mathbb{N} \cup \{\infty\}, +, \cdot, 0, 1)$, where $\infty + n = \infty$ for all $n \in \mathbb{N} \cup \{\infty\}$, $\infty \cdot 0 = 0$, and $\infty \cdot n = \infty$ for all $n \neq 0$. The statement holds both with order $\infty = +\infty$ and with order $\infty = -\infty$.
- $\mathbb{B} = (\{0,1\}, \vee, \wedge, 0, 1)$ is the Boolean semiring, with projection $\pi : \mathbb{N}^{Q \times Q} \to \mathbb{B}^{Q \times Q}$ mapping $0 \mapsto 0$ and $m \ge 1 \mapsto 1$.
- A weighted automaton (WA) over a finite alphabet $\Sigma$ and $\mathbb{N}_{+,\times}$ is $\mathcal{A} = (Q, \Sigma, \{M_a\}_{a \in \Sigma}, I, F)$ with finite $Q$, $M_a \in (\mathbb{N} \cup \{\infty\})^{Q \times Q}$, and $I, F \in (\mathbb{N} \cup \{\infty\})^Q$, computing $\llbracket \mathcal{A} \rrbracket(w) = I^t \cdot M_w \cdot F$ (where $M_{a_1 \cdots a_n} = M_{a_1} \cdots M_{a_n}$ and $M_\epsilon = I_Q$).
- Given $u \cdot v \cdot w = \hat{u} \cdot \hat{v} \cdot \hat{w}$, $\hat{u} \cdot \underline{\hat{v}} \cdot \hat{w}$ is a *refinement* of $u \cdot \underline{v} \cdot w$ if there exist $u', w' \in \Sigma^*$ with $\hat{u} = u u'$, $\hat{w} = w' w$, $u' \hat{v} w' = v$, and $\hat{v} \neq \epsilon$.

## Resolution Summary

See [PROOF.md](PROOF.md) and zero-float verifier [verify.py](verify.py).

- **Answer: YES.** Theorem 7 (`theorem:pumping_refined`) remains true when $i \ge N$ is replaced by $i \ge 0$ (for both $\infty = +\infty$ and $\infty = -\infty$).
- **Key idea:** Instead of forcing a single $\mathbb{B}_\infty$-idempotent factor and analyzing non-stable states in `lemma:nat-idempotent` (which indeed fails at $i = 0$ and $i = 1$), isolate $\infty$ into the final vector $F$ via an explicit $3|Q|$-state WA $\mathcal{B}$ and consider the prefix-closed tree $T \subseteq \Sigma^*$ of words $v = a_1 \cdots a_n$ having no indices $1 \le l < r \le n - 1$ such that, for $P = M_{a_1 \cdots a_l}$, $D = M_{a_{l+1} \cdots a_r}$, and $R = M_{a_{r+1} \cdots a_n}$:
  1. $P \le PD$ entrywise in $\mathbb{N}^{Q \times Q}$,
  2. $\pi(P) = \pi(PD)$ in $\mathbb{B}^{Q \times Q}$,
  3. $\pi(D)\pi(R) = \pi(R)$ in $\mathbb{B}^{Q \times Q}$
  (and optionally $\pi(D)^2 = \pi(D)$).
  By infinite Ramsey's theorem, pigeonhole, and Dickson's lemma, $T$ has no infinite path; by Kőnig's lemma, $T$ is finite, so $N = 1 + \max_{v \in T} |v|$ exists (depending only on $\{M_a\}_{a \in \Sigma}$, independent of $I, F, u, w$). Writing $x^T = I^T M_u P$ and $y = R M_w F$, condition (1) gives $\Delta = x^T D - x^T \in \mathbb{N}^Q$ so $f(\hat{u}\hat{v}^{i+1}\hat{w}) = x^T D^i y + \Delta D^i y$ for all $i \ge 0$, while (2) and (3) lock both $\mathrm{supp}(x^T D^i) = \mathrm{supp}(x^T)$ and $\mathrm{supp}(D^i y) = \mathrm{supp}(y)$ for **every** $i \ge 0$. This yields either exact equality for all $i \ge 0$ or strict finite increase for all $i \ge 0$.
- **Scope note:** Unlike the original proof's bound $N = \max\{|Q|, K\}$, our constant $N$ depends on the integer weights in $\{M_a\}_{a \in \Sigma}$ (not solely on $\mathbb{B}_\infty^{Q \times Q}$); the statement of Theorem 7 permits $N$ to depend on $f$ (hence on $\mathcal{A}$), and our $N$ remains independent of $I, F, u, w$.

## Dedup & Novelty Log (2026-12-24T14:57Z)

- `ls targets/*` & `grep INDEX.md RESULTS.md` for `2001.06272`, `STACS.2018.50`, `Mazowiecki`, `Riveros`, `pumping_refined`: only unrelated `mazowiecki-1505.02444-nonlinear-containment` (`screened`).
- `tools/isitsolved_watch.py query --no-fail`: `2001.06272` `{}`, `mazowiecki` `{}`, `lmcs-17` `{}`; `riveros`, `STACS.2018.50`, `weighted automata`, `pumping` all unrelated.
- `tools/novelty_grep.py`: no resolution hits (`oa-recheck-batchA` lists only the two source papers themselves).
- `OCv2`: `STACS.2018.50` = `4` citations (`STACS.2021.44`, `10.1145/3531130`, `10.1016/j.ic.2022.104964`, `10.1145/3397619.3397621`); `LMCS 17(3:7)2021` = `6` citations (`arXiv:2502.07356`, `s00224-022-10107-7`, `978-3-031-07469-1_19`, `s00224-024-10169-9`, `978-3-030-79121-6_12`, `978-3-031-09574-0_13`).
- `S2` (`ARXIV:2001.06272`): `20/20` citations retrieved; none resolves Theorem 7 from $i \ge N$ to $i \ge 0$ (flag `2502.07356`, `2101.05895`, `XieHS24` for Gate 2 full-text check).
- `Crossref`: `STACS` `404`, `LMCS` `is-referenced-by-count: 5`. `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`).
- `search_web`: 2 queries clean; no published resolution found.

## Gate Status

- Gate 1 (`check-1`): **PASS** (`#1238`, `notes/check-check-1.md`, `2026-12-24T14:58Z`). Both tiny non-blocking nits patched (`p. 50:9 -> p. 50:7`, `j_a/j_b -> j_{k_1}/j_{k_2}`).
- Gate 2 (`watch-3`): **PASS** (`#1239`, `notes/novelty-gate2-watch-3.md`, `2026-12-24T14:57Z`; `watch-3` excluded from Gate 3). Residuals: `isitsolved` 2nd hidden `STACS.2018.50` hit, paywalled citers (`XieHS24`/`Almagor26`/`Kostolanyi`/`Inoue`/`Maletti`/`Paul`/`Daviaud`), `ZN` unquoted `zn_kw`, `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `CR`/`S2 arXiv`.
