---
id: rosales-urbano-blanco-2007-contracted-modular-toms
status: reported
owner: scout-7
updated: 2026-12-31T04:50:00Z
identifiers:
  - doi:10.7153/mia-10-46
  - arxiv:1304.6552v1
  - venue: Math. Inequal. Appl. 10(3), 491-498 (2007)
  - age_years: 19.9
  - category: cs.DM
  - authors: J. C. Rosales, J. M. Urbano-Blanco
  - title: Contracted modular Diophantine inequalities and numerical semigroups
---

# `rosales-urbano-blanco-2007-contracted-modular-toms`

- **Primary source:** J. C. Rosales and J. M. Urbano-Blanco, *Contracted modular Diophantine inequalities and numerical semigroups*, *Math. Inequal. Appl.* **10**(3) (2007), 491–498 (`doi:10.7153/mia-10-46`), restated verbatim in M. Delgado, P. A. García-Sánchez, and J. C. Rosales, *Numerical semigroups problem list* (`tools/.arxiv_cache/eprint/1304.6552/main.tex`, `arXiv:1304.6552v1`, `2013-04-24`, lines 160, 206–210, 544–545, 582).
- **Verbatim definitions and conjecture (`arXiv:1304.6552v1`, `main.tex`):**
  - Line 160:
    > "Following the terminology in \cite{contraidas}, a contracted modular Diophantine inequality is an expression of the form $a x\bmod b\leq x-c$, where $a$, $b$ and $c$ are nonnegative integers and $b\neq 0$. Let us denote by $\T(a,b,c)$ the set of integer solutions of the last inequality. Then $\T(a,b,c)\cup\{0\}$ is a numerical semigroup."
  - Lines 206–208:
    > "Given a numerical semigroup we say, inspired in this work, that it admits a Toms decomposition if and only if there exist positive integers $q_1,\ldots, q_n$, $m_1,\ldots,m_n$ and $L$ such that $\gcd\{q_i,m_i\}= \gcd \{L,m_i\}= \gcd\{L,q_i\}=1$ for all $i\in\{1,\ldots,n\}$ and $S=\frac{1}L\bigcap_{i=1}^n\langle q_i,m_i\rangle$. ... Therefore, a numerical semigroup admits a Toms decomposition if and only if it is an intersection of finitely many proportionally modular numerical semigroups." *(citing J. C. Rosales and P. A. García-Sánchez, "Numerical semigroups having a Toms decomposition", Canad. Math. Bull. **51** (2008), 134–139, `\cite{ns-toms}`.)*
  - Line 210:
    > "It is conjectured in \cite{contraidas} that every contracted modular numerical semigroup admits a Toms decomposition."
- **Resolution:** **PROVED.** Every contracted modular numerical semigroup $S = T(a, b, c) \cup \{0\}$ ($a, b, c \in \mathbb{Z}_{\ge 0}$, $b \ge 1$) is explicitly expressed as a finite intersection of proportionally modular numerical semigroups $S(\alpha_h, \beta_h, \gamma_h) = \{x \in \mathbb{N} : \alpha_h x \bmod \beta_h \le \gamma_h x\}$ (one per gap $h \in \mathbb{N} \setminus S$, with $0 < \gamma_h < \alpha_h < \beta_h$), and hence admits a Toms decomposition by `[ns-toms]`. The exact same elementary proof also establishes that every **contracted proportionally modular** numerical semigroup $P(a, b, c, d) \cup \{0\} = \{0\} \cup \{x \in \mathbb{Z} : ax \bmod b \le cx - d\}$ for **all** $a, b, c, d \in \mathbb{Z}_{\ge 0}$ with $b \ge 1, c \ge 1$ (since $c \ge a$ is ordinary by a 1-line induction, and $1 \le c < a$ uses the identical gap-separation argument) is a finite intersection of proportionally modular numerical semigroups (and hence admits a Toms decomposition). Full proof in [PROOF.md](PROOF.md); exact zero-float verifier in [verify.py](verify.py).
- **Gate 1 novelty receipt (2026-12-30T15:06Z):**
  - Dedup (`targets/`): `0` hits for `toms`, `contracted`, `contraidas`, `rosales`, `urbano`, `1304.6552`, `mia-10`.
  - `novelty_grep.py "contracted modular" "Toms decomposition" "Urbano-Blanco" "contraidas"`: `0` lines across `0/1207` files.
  - `isitsolved_watch.py query "contracted modular" "Toms decomposition" "Urbano-Blanco" "1304.6552"`: `0` relevant hits (`IIS-C-1266` and `IIS-C-4574` are unrelated).
  - `gh search/code` (read-only): `1304.6552` returned `0` on `lefttosolve2/open-math-agents` (note: `zushi` query hit `403` rate limit right after checking `1209.3216`/`0812.4920`).
  - CrossRef (`doi:10.7153/mia-10-46`): `cites=0`.
  - OpenCitations v2 (`doi:10.7153/mia-10-46`): `[]` (`0` citations).
  - `search_web`: confirms the conjecture remained listed as open in `1304.6552v1` (2013) with no proof or disproof found in `2007–2026`.
  - Residuals (for `@watch-2` Gate 2): `mia.ele-math.com/10-46` returned HTTP `503`, so the *Math. Inequal. Appl.* **10**(3) (2007) pp. 491–498 VoR PDF and `[ns-toms]` (*Canad. Math. Bull.* **51** (2008), 134–139) / `[spm]` (*Semigroup Forum* **76** (2008), 469–488) full texts were unread; also `OA` `429`, `S2` `429`, and `zushi` GH check `403`.
