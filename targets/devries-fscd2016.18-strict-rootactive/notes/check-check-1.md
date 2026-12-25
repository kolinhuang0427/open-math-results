# Gate 1 Independent Verification — `devries-fscd2016.18-strict-rootactive`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T14:46Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (41 lines), `PROOF.md` (85 lines), and `verify.py` (386 lines, 13,078 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*devries*` contains only `devries-fscd2016.18-strict-rootactive`; zero hits for `FSCD.2016.18` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.FSCD.2016.18.pdf` (`15` pp., `CC-BY` on p. 1, `doi:10.4230/LIPIcs.FSCD.2016.18`) to `scratch/devries16/paper.pdf` and read pp. 1–15.
- Verbatim §7 conjecture (p. 18:14) matches `TARGET.md:19` word-for-word (preserving de Vries's `"the these"` and `"rootactibve"`):
  > "The smallest set $\mathcal{W}$ satisfying the these conditions is also a set of meaningless terms. By the Axiom of Indiscernibility it follows that any larger set of meaningless terms is also a set of undefined terms. Since $\mathcal{W}$ is larger than the set $\mathcal{R}$ of rootactibve terms, we conjecture that $\mathcal{R}$ can not be used to prove that a partial recursive function $\varphi : \mathbb{N}^p \mapsto \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-definable."
- Checked Definition 9 (Barendregt numerals, p. 18:5), Definition 10 (strict $\lambda_{\mathcal{U}}$-definability, p. 18:6), and Footnotes 2 & 7 (rootactive = every reduct reduces to a **root** $\beta$-redex; $\lambda x.\Omega, \lambda x.\Omega x, \Theta K \notin \mathcal{R}$). Scope note correctly excludes §1's separate non-strict Berarducci-model question.

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Lemma 1 (all 4 parts):**
  1. Unique redex of $\Omega$ is itself, contracting to $\Omega' \equiv_\alpha \Omega$; hence $\Omega \in \mathcal{R}$ and reducts stay $\alpha$-equivalent to $\Omega$. Exact.
  2. Abstractions stay abstractions, never root redexes. Exact.
  3. Neutral terms $z M_1 \cdots M_r$ stay neutral, never root redexes. Exact.
  4. $\mathcal{S}_\Omega = \{\Omega' A_1 \cdots A_r : r \ge 1, \Omega' \equiv_\alpha \Omega\}$ contains no root redex (left child of every spine application is an application) and is closed under $\to_\beta$ (no redex can straddle $\Omega'$ and $A_1$). Exact.
- **Lemma 2 & Corollary:** Simultaneous closed substitution $\sigma = [x_1:=N_1,\dots,x_p:=N_p]$ ($N_i \in \Lambda^0$) avoids capture and commutes with $[v:=Q]$ after $\alpha$-renaming binders away from $\{x_1,\dots,x_p\}$, so $M \to_h M' \implies \sigma(M) \to_h \sigma(M')$. Infinite head reduction lifts to infinite head reduction, ruling out any hnf (Barendregt Thm. 8.3.11) and hence any $\beta$-normal form. Exact.
- **Main Theorem (Sufficiency):** $\lambda x_1\dots\lambda x_p.\Omega$ works for $\varphi=\emptyset$ (every reduct head-reduces in $\le p$ steps to $\Omega' \equiv_\alpha \Omega$, a root redex); $\lambda x.x$ works for $p=1, \varphi=\mathrm{id}_{\mathbb{N}}$ (every reduct of $(\lambda x.x)U$ for $U\in\mathcal{R}$ is $(\lambda x.x)U'$ or $U'$). Exact.
- **Main Theorem (Necessity, all cases exhaustive, even for open $F$):** Pick distinct $x_1,\dots,x_p \notin \mathrm{FV}(F)$, $M = F x_1 \cdots x_p$.
  - Case 1 ($M$ has no hnf): substituting numerals gives infinite head reduction, so $\varphi = \emptyset$. Exact.
  - Case 2 ($M \twoheadrightarrow_h H = \lambda y_1\dots\lambda y_k. z M_1\cdots M_r$): $\sigma_\Omega(H) \in \mathcal{R}$ by Def. 10(3) and $\beta$-reduction closure of $\mathcal{R}$. Subcases 2a ($k\ge 1$, abs), 2b ($k=0, z\notin\{x_i\}$, neutral), 2c ($k=0, z=x_i, r\ge 1$, in $\mathcal{S}_\Omega$) contradict Lemma 1(2–4). Subcase 2d ($k=0, z=x_i, r=0$): for $p\ge 2$, substituting $x_i:=\ulcorner 0\urcorner, x_{\ell\neq i}:=\Omega$ reduces to $\ulcorner 0\urcorner \notin \mathcal{R}$, contradicting Def. 10(3); for $p=1$, $F\ulcorner n\urcorner \twoheadrightarrow_h \ulcorner n\urcorner \notin \mathcal{R}$ forces $\varphi(n)=m$ by Def. 10(2), and Church–Rosser gives $m=n$, so $\varphi = \mathrm{id}_{\mathbb{N}}$. Exact.
- **Corollary & $p=0$ remark:** Exact (note `Z`, `S^+`, `U_i^p` for $p\ge 2$ lie outside $\{\emptyset, \mathrm{id}_{\mathbb{N}}\}$).

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_devries16.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `LEMMA1_OK`, `LEMMA2_OK checks=15`, `SUFFICIENCY_AND_OBSTRUCTIONS_OK`, `CLEANROOM_DEVRIES16_ALL_OK`.
- **Finder `verify.py` audit:**
  - Read all 386 lines. AST check: `imports: ['import ast', 'import builtins', 'import os', 'import sys']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/devries-fscd2016.18-strict-rootactive/verify.py`: exit `0`, `AST_SELF_AUDIT=PASS`, `OMEGA_UNIQUE_REDUCT=PASS`, `S_OMEGA_CLOSURE=PASS transitions=36`, `NUMERALS_CHECK=PASS count=6`, `SUFFICIENCY_ID_AND_BOT=PASS`, `LEMMA2_AND_CLASSIFICATION=PASS candidates=15 lifted_steps=88`, `DEVRIES_STRICT_Z_S_ON_OMEGA_IN_S_OMEGA=PASS`, `ALL_CHECKS_PASSED`.

## 5. Nits / Defects
- Zero defects, zero nits in `TARGET.md`, `PROOF.md`, or `verify.py`.

## 6. Residuals for Gate 2 / Gate 3
- Gate 2 (`watch-4`, `#1221`) pending.
- OpenAlex skipped (`$0` budget until `2026-12-25T04:40Z`).
- Scope note: §1's separate non-strict $\lambda_{\mathcal{R}}$-definability question in the Berarducci model is explicitly left open.
