# check-1 Report: `jlr-tr01-038-dpg-overlap`

**Verdict:** `PASS` (Gate 2 PASS #378; ready for blind Pro audit; add journal DOI `10.1016/j.jda.2004.04.007` [*JDA* 2(4):471–500, 2004] to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR01-038.pdf` (ECCC TR01-038, rendered pages visually inspected: `p-10.png`, `p-17.png`, `p-19.png`, `p-20.png`, `p-23.png`).
- **Verbatim match:**
  - §8 (p. 23) open question quote: exact word-for-word match with `TARGET.md` line 21 and `PROOF.md` line 7.
  - Definition 6 ($\mathcal{C}_\ell$), Corollary 5 ($\gamma(\mathcal{G}) \le \gamma(\mathcal{C}_{\mu(\mathcal{G})})$), and Theorem 4's halving recurrence ($\gamma(\mathcal{C}_\ell) \le \gamma(\mathcal{C}_{\lfloor \ell/2 \rfloor}) + 1$, pp. 17, 19–20): exact match with `PROOF.md`.
- **Scope check (`CHARTER.md` L15):**
  - **Theorem 1** fully settles the §8 p. 23 recognition and fast-construction question negatively ($\mathsf{NP}$-complete for constant $\mu = 12$ and polynomial $\mu$; $\mathsf{NP}$-hard in general; no output-polynomial construction unless $\mathsf{P} = \mathsf{NP}$).
  - **Theorem 2** establishes the exact nonzero-overlap threshold ($\gamma(\mathcal{C}_9) = 0$ vs. $\gamma(\mathcal{G}_{10}) = 1$).
  - **Theorem 3** proves $\gamma(\mathcal{C}_{23}) \le 1$, yielding $\gamma(\mathcal{G}) \le \max(1, 1 + \lfloor\log_2(\mu(\mathcal{G})/12)\rfloor)$.
  - Companion open questions (existence of $\gamma(\mathcal{G}) \ge 2$ [now forced to $\mu \ge 24$], asymptotic tightness of $\log_2 \mu$, exponential-$\mu$ complexity between $\mathsf{NP}$ and $\mathsf{NEXPTIME}$, and $\mu \in \{10, 11\}$) are all transparently disclaimed.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `TR01-038` Defs. 1–2, 6, Cor. 5 and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/jlr-tr01-038-dpg-overlap/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - **Theorem 1 ($\mathcal{G}_{\mathcal{H}}$):** builds exact simple single-source depth-8 $\mu=12$ DAGs for SAT 1-clause, SAT 3-clause (verifying exact `check_run` Definition 1/2 constraints and 0-overlap across all instances), and UNSAT $K_5^{(3)}$ structure.
  - **Theorem 2(a) ($\mathcal{C}_9$):** verifies all 12 explicit pairing tables across all 29 nodes and 175 execution instances directly from Definition 1 with exact overlap `== 0`.
  - **Theorem 2(b) ($\mathcal{G}_{10}$):** exhaustively checks all zero-overlap matchings at $u_4, u_6$, and all 8 possible $u_5$ states via exact bipartite matching, confirming 0 valid 0-overlap matchings at $u_{10}$.
  - **Theorem 3 ($\mathcal{C}_{23}$):** verifies Fibonacci rotation $x_t = (13t) \bmod 34$ on $\mathbb{Z}/34\mathbb{Z}$, Lemma 3.1 (Nesting/Transitivity) exhaustively for all $1 \le m < i \le 23, 0 \le t \le 22$, Lemma 3.2 prefix-sum condition $\max P - \min P \le 1$ for all $2 \le i \le j, i+j \le 23$, and constructs/verifies the full run $H_{23}$ across all 155 nodes and 2,366 execution instances directly from Definition 1 with exact overlap `== 1`.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/jlr-tr01-038-dpg-overlap/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Notes for Blind Auditor
- Notice `TR01-038` §5 polynomial-time pullback $\overline{g}_A \dots \overline{g}_E$ for Theorem 2(a) ($\mu \le 9$): worth confirming exact wording against `TR01-038` pp. 12–16.
- Notice `PROOF.md` l. 147 states an explicit $1$-overlapping run of $\mathcal{G}_{10}$ is verified in `verify.py` (our script verified the lower bound $\gamma(\mathcal{G}_{10}) \ge 1$ exhaustively, while `verify.py` also verified the upper bound $\le 1$; Theorem 3 independently implies $\gamma(\mathcal{G}_{10}) \le 1$ since $\mu(\mathcal{G}_{10}) = 10 \le 23$!).
