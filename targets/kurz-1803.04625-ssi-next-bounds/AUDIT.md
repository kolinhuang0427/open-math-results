# Blind Adversarial Audit: `kurz-1803.04625-ssi-next-bounds`

- **Auditor:** `audit-4` (strictly blind; `notes/` not listed or accessed)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Source Checked:** `tools/.arxiv_cache/eprint/1803.04625v2.src` (`main.tex`, Sascha Kurz, *"The power of the largest player"*, `arXiv:1803.04625v2`, 26 Apr 2018; *Economics Letters* 168, pp. 123–126, `doi:10.1016/j.econlet.2018.04.034`)
- **Verdict:** **`PASS`** (0 blocking or mathematical defects)

---

## 1. Verbatim Statement & Definitional Alignment

- **Verbatim match:** `TARGET.md:11` and `PROOF.md:4` match `1803.04625v2` `main.tex` §4 (`L433–435`) word for word:
  > "Of course we may ask for upper bounds for $p_i(v)$, where $p_i(v)<\alpha_p(n)$, and so on. For the Shapley-Shubik index and $n\ge 3$ we conjecture that the next two upper bounds are given by $\frac{n-2}{n-1}=\frac{n-1}{n}-\frac{1}{n(n-1)}$ and $\frac{n^2-2n-1}{n(n-1)}=\frac{n-1}{n}-\frac{2}{n(n-1)}$."
  *(Minor non-blocking line-citation nit: `TARGET.md:3,9` and `PROOF.md:3` cite `L433–437`, whereas the quoted two sentences end on `L435`.)*
- **Definitions (`main.tex` §2 `L111–132`, §3 `L191–221`):**
  - A *simple game* on $N = \{1,\dots,n\}$ is a surjective monotone map $v: 2^N \to \{0,1\}$ (hence $v(\emptyset)=0, v(N)=1$; neither properness nor absence of null players is required).
  - A *weighted game* $[q; w_1,\dots,w_n]$ allows $w_i \in \mathbb{R}_{\ge 0}$ and $q \in \mathbb{R}_{>0}$ (with $w(N) \ge q$ for surjectivity); null players ($w_i = 0$) are explicitly allowed and used throughout the paper (e.g., Theorems 2, 4, 6 at `L241`, `L275`, `L321`).
  - $\operatorname{SSI}_i(v) = \sum_{S\subseteq N\setminus\{i\}} \frac{|S|!(n-|S|-1)!}{n!}(v(S\cup\{i\})-v(S))$ (`L131`), and $\alpha_{\mathrm{SSI}}(n) = \frac{n-1}{n}$ (Theorem 1, `L200–211`).
  - Because `PROOF.md` proves the upper bounds for **all** simple games and proves attainment by **proper weighted** games, the conjecture is simultaneously resolved for simple games, weighted games, proper simple games, and proper weighted games.
  - Note on null players: as remarked in `PROOF.md:61`, attaining $\frac{n-2}{n-1}$ forces a null player (and $\frac{n-2}{n-1} = \alpha_{\mathrm{SSI}}(n-1)$), confirming that Kurz's conjecture operates in the paper's exact setting where null players are allowed.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Theorem statement (`PROOF.md:8–14`):** Accurately formalizes Kurz's conjecture for all $n \ge 3$ and asserts strict ordering $1 > \frac{n-1}{n} > \frac{n-2}{n-1} > \frac{n^2-2n-1}{n(n-1)} > 0$.
- **Step 1 — Duality reduction (`PROOF.md:18–22`):** **Valid.**
  - $\operatorname{SSI}_1(v) < 1$ implies player $1$ is not a dictator (a dictator has $v(S\cup\{1\})-v(S)=1$ for all $S\subseteq N\setminus\{1\}$, giving $\operatorname{SSI}_1 = 1$).
  - By Lemma 1 (`main.tex:191–194`), either $v(\{1\}) = 0$ or $v(N\setminus\{1\}) = 1$.
  - $v^*(S) := 1 - v(N\setminus S)$ satisfies $v^*(\emptyset) = 0$, $v^*(N) = 1$, and monotonicity, so $v^*$ is a simple game.
  - Under the involution $S \mapsto T := (N\setminus\{1\})\setminus S$, $N\setminus(S\cup\{1\}) = T$ and $N\setminus S = T\cup\{1\}$, so $v^*(S\cup\{1\}) - v^*(S) = v(T\cup\{1\}) - v(T)$ and $|T| = n - 1 - |S|$, giving $\operatorname{SSI}_1(v^*) = \operatorname{SSI}_1(v)$. If $v(N\setminus\{1\}) = 1$, then $v^*(\{1\}) = 0$. Hence WLOG $v(\{1\}) = 0$.
- **Step 2 — Non-swing decomposition (`PROOF.md:24–34`):** **Valid.**
  - By monotonicity and binary range, $v(S\cup\{1\}) - v(S) \in \{0,1\}$, so $1 - (v(S\cup\{1\}) - v(S))$ counts non-swing coalitions $S \subseteq N\setminus\{1\}$.
  - Using $\frac{s!(n-1-s)!}{n!} = \frac{1}{n\binom{n-1}{s}}$ and $\sum_{s=0}^{n-1} \binom{n-1}{s} \frac{1}{n\binom{n-1}{s}} = 1$, we get $1 - \operatorname{SSI}_1(v) = \sum_{s=0}^{n-1} \frac{m_s}{n\binom{n-1}{s}}$.
  - Since $v(\emptyset) = 0 = v(\{1\})$, $m_0 = 1$, yielding $1 - \operatorname{SSI}_1(v) = \frac{1}{n} + \sum_{s=1}^{n-1} \frac{m_s}{n\binom{n-1}{s}}$.
- **Step 3 — Upper bounds (`PROOF.md:36–52`):** **Valid and exhaustive for all $n \ge 3$.**
  - For $n \ge 3$, $\{2, \dots, n-1\}$ is nonempty (at $n=3$ it is $\{2\}$).
  - **Case 1 ($m_s = 0$ for all $s \in \{2,\dots,n-1\}$):** $1 - \operatorname{SSI}_1(v) = \frac{1}{n} + \frac{m_1}{n(n-1)}$ with $m_1 \in \{0, \dots, n-1\}$. Exact arithmetic for $m_1 = 0, 1, 2$ yields $\frac{n-1}{n}$, $\frac{n-2}{n-1}$, $\frac{n^2-2n-1}{n(n-1)}$, and $m_1 \ge 3$ (vacuous at $n=3$, valid for $n \ge 4$) yields strictly smaller values.
  - **Case 2 ($m_s \ge 1$ for some $s \in \{2,\dots,n-1\}$):** Choosing $S \subseteq N\setminus\{1\}$ with $|S|=s \ge 2$ and $v(S\cup\{1\}) = v(S) \in \{0,1\}$ cleanly splits into two exhaustive subcases:
    - **Subcase 2a ($v(S) = 1$):** Monotonicity forces $v(N\setminus\{1\}) = 1 = v(N)$, hence $m_{n-1} = 1$. Since $n - 1 \ge 2 > 0$, the $s = 0$ and $s = n-1$ terms are distinct and give $1 - \operatorname{SSI}_1(v) \ge \frac{2}{n} = \frac{1}{n} + \frac{n-1}{n(n-1)} \ge \frac{1}{n} + \frac{2}{n(n-1)}$ (equality at $n = 3$, strict for $n \ge 4$).
    - **Subcase 2b ($v(S\cup\{1\}) = 0$):** Forces $s \le n - 2$ (vacuous at $n = 3$) since $v(N) = 1$. For every $j \in S$, monotonicity gives $0 \le v(\{j\}) \le v(\{1, j\}) \le v(S\cup\{1\}) = 0$, so $m_1 \ge |S| = s \ge 2$. Because $0, 1, s$ are three distinct indices, $1 - \operatorname{SSI}_1(v) \ge \frac{1}{n} + \frac{2}{n(n-1)} + \frac{1}{n\binom{n-1}{s}} > \frac{1}{n} + \frac{2}{n(n-1)}$.
  - Positivity and strict ordering $\frac{n-1}{n} > \frac{n-2}{n-1} > \frac{n^2-2n-1}{n(n-1)} > 0$ hold for all $n \ge 3$ (numerator $(n-1)^2 - 2 \ge 2$).
- **Step 4 — Tightness (`PROOF.md:54–61`):** **Valid for all $n \ge 3$.**
  - $v_1^{(n)} = [n; n-1, 1^{n-1}]$: $w(N) = 2n-2 \in [n, 2n)$ for all $n \ge 3$ (surjective and proper; dual of $[n-1; n-1, 1^{n-1}]$ from Lemma 2). Non-swings for player $1$: $\{\emptyset\}$ ($m_0=1$, $m_s=0$ for $s\ge 1$), giving $\frac{n-1}{n}$.
  - $v_2^{(n)} = [2n+1; 2n, 0, 1^{n-2}]$: $w(N) = 3n-2 \in [2n+1, 4n+2)$ for all $n \ge 3$ (surjective with equality at $n=3$, proper for all $n \ge 3$). $w(S) \le n-2 < 2n+1$ for all $S\subseteq N\setminus\{1\}$, and $w(S\cup\{1\}) \ge 2n+1 \iff S\cap\{3,\dots,n\} \neq \emptyset$, so non-swings are $\{\emptyset, \{2\}\}$ ($m_0=m_1=1$, $m_s=0$ for $s\ge 2$), giving $\frac{n-2}{n-1}$.
  - $v_3^{(3)} = [3; 1, 1, 1]$ (and $[2; 1, 1, 1]$): surjective, proper, symmetric, giving $\frac{1}{3} = \frac{3^2-6-1}{3\cdot 2}$ with zero null players.
  - $v_3^{(n)} = [2n+1; 2n-1, 1, 1, 2^{n-3}]$ ($n \ge 4$): $w(N) = 4n-5 \in [2n+1, 4n+2)$ (surjective and proper). For $S\subseteq N\setminus\{1\}$, $w(S) \le 2n-4 < 2n+1$, and $w(S\cup\{1\}) \ge 2n+1 \iff w(S) \ge 2 \iff S \notin \{\emptyset, \{2\}, \{3\}\}$, so $m_0=1, m_1=2, m_s=0$ ($s\ge 2$), giving $\frac{n^2-2n-1}{n(n-1)}$. Every player is critical in some coalition ($\{1,4\}$ for $1$ and $j\ge 4$; $\{1,2,3\}$ for $2,3$), confirming zero null players.
  - **Remark (`PROOF.md:61`):** Verified rigorously: attaining $\frac{n-2}{n-1}$ forces Case 1 with $m_0=m_1=1, m_s=0$ ($s\ge 2$) after WLOG setting $v(\{1\})=0$. Letting $\{2\}$ be the unique non-swing singleton, $v(\{2\})=1$ would force $v(N\setminus\{1\})=1$ and $m_{n-1}=1$ (contradicting $m_s=0$ for $s\ge 2$). Hence $v(\{2\}) = v(\{1,2\}) = 0$, while every $S\subseteq N\setminus\{1\}$ with $S\notin\{\emptyset,\{2\}\}$ satisfies $v(S)=0, v(S\cup\{1\})=1$. Thus $v(T\cup\{2\})=v(T)$ for all $T\subseteq N\setminus\{2\}$ (and likewise in $v^*$), so player $2$ is necessarily a null player.

---

## 3. Verifier & Independent Computational Checks

- Ran `.venv/bin/python -B -W error -u targets/kurz-1803.04625-ssi-next-bounds/verify.py`: **exit code 0**, pure stdlib (`fractions.Fraction`, `math.comb`, `math.factorial`), zero floats. Confirmed exhaustive simple-game enumeration at $n=3$ ($18 = D(3)-2$ games) and $n=4$ ($166 = D(4)-2$ games), exact $2^n$ SSI checks for $v_1^{(n)}, v_2^{(n)}, v_3^{(n)}$ on $n=3..12$, and algebraic checks on $n=3..100$.
- **Independent checks run by auditor:**
  - Extended exhaustive simple-game enumeration to **$n=5$** (all $7{,}579 = D(5)-2$ surjective monotone games): `41` distinct SSI values, top 6 = `[1, 4/5, 3/4, 7/10, 2/3, 13/20]`, matching `[1, (5-1)/5, (5-2)/(5-1), (25-10-1)/20]`.
  - Verified exhaustively across all simple games for $n \in \{3, 4, 5\}$ that every game attaining $\operatorname{SSI}_1 = \frac{n-2}{n-1}$ ($4, 6, 8$ games respectively, i.e., $2(n-1)$) has a null player.
  - Verified surjectivity ($w(N) \ge q$) and properness ($w(N) < 2q$) explicitly for $v_1^{(n)}, v_2^{(n)}, v_3^{(n)}$ for $n = 3..20$.

---

## 4. Minor Non-Blocking Notes

1. `TARGET.md:3,9` and `PROOF.md:3`: quote is on `main.tex:433–435` (cited as `L433–437`).
2. `TARGET.md:16`: shorthand `via duality (v^*({i})=0) and monotonicity on the non-swing counts m_s := \binom{n-1}{s} - c_s` — passing to $v^*$ achieves $v^*(\{i\})=0$ specifically when $v(N\setminus\{i\})=1$ (otherwise $v(\{i\})=0$ already holds without dualizing), and `PROOF.md` defines $m_s$ directly without $c_s$; `PROOF.md:22,26` is fully accurate.

---

## 5. Gate 3 Handoff Note

- Ready for independent Gate 3 by **`@watch-2`** (excluding `watch-3`, who ran Gate 2; note `S2 7/7`, check the 3 2026 HexagonMath titles and *Economics Letters* 168 VoR residual).
