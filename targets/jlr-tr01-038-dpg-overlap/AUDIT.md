# Blind Adversarial Audit: `jlr-tr01-038-dpg-overlap`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source rendered PNGs `tools/.eccc_cache/TR01-038-p-{03,10,15,16,17,20,23}.png` (`ECCC TR01-038`, May 14, 2001), `TARGET.md`, `PROOF.md`, `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`), `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 0 mathematical minor defects; 1 metadata note below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match (`TR01-038-p-10.png` & `TR01-038-p-23.png`):** `TARGET.md` ll. 19, 21 and `PROOF.md` l. 7 match `TR01-038` §4 p. 10 and §8 p. 23 word-for-word:
  > *"Our technical tool to obtain this bound is a careful analysis of the maximum overlap between different subruns that cannot be avoided. This linear upper bound may not be tight, but a precise analysis of overlap that cannot be avoided seems complicated. We have not even succeeded to design a DPG requiring overlap 2. Furthermore, how can one efficiently recognize DPGs which possess non-overlapping runs and can one find such runs fast?"*
- **Definitions & external theorems match (`TR01-038-p-{03,15,16,17,20}.png`):** PAR-output DPGs, runs, subruns $\mathcal{R}(w)$, $k$-overlapping runs, $\gamma(\mathcal{G})$, $\mathcal{C}_\ell$ (Definition 6), Corollary 5 ($\gamma(\mathcal{G}) \le \gamma(\mathcal{C}_{\mu(\mathcal{G})})$), §5 local inverse pullback transformations $\overline{g}_A \dots \overline{g}_E$, and Theorem 4's halving recurrence $\gamma(\mathcal{C}_\ell) \le \gamma(\mathcal{C}_{\lfloor \ell/2 \rfloor}) + 1$ all match verbatim.
- **Full settlement of the §8 recognition & fast-construction question (`CHARTER.md` L15):**
  - **Theorem 1** unconditionally settles the §8 p. 23 recognition and fast-construction question negatively ($\mathsf{NP}$-complete for constant multiplicity $\mu = 12$ and polynomial $\mu$; $\mathsf{NP}$-hard in general; no polynomial-time or output-polynomial-time construction unless $\mathsf{P} = \mathsf{NP}$).
  - **Theorem 2** establishes the exact nonzero-overlap multiplicity threshold ($\gamma(\mathcal{C}_9) = 0$ vs. $\gamma(\mathcal{G}_{10}) = 1$).
  - **Theorem 3** proves $\gamma(\mathcal{C}_{23}) \le 1$, improving `TR01-038` Theorem 2 to $\gamma(\mathcal{G}) \le \max(1, 1 + \lfloor\log_2(\mu(\mathcal{G})/12)\rfloor)$.
  - All open companions (existence of $\gamma(\mathcal{G}) \ge 2$ [now requiring $\mu \ge 24$], asymptotic tightness of $\log_2 \mu$, exponential-$\mu$ placement between $\mathsf{NP}$ and $\mathsf{NEXPTIME}$, and $\mu \in \{10, 11\}$) are transparently disclaimed.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Theorem 1 (`NP`-completeness of $\gamma(\mathcal{G}) = 0$, ll. 32–98): SOUND.**
  - Membership in $\mathsf{NP}$ for $\mu(\mathcal{G}) \le \mathrm{poly}(|\mathcal{G}|)$ via Lemma 1 + guessing $H_{\mathcal{G}}$ + BFS ancestor overlap check is exact.
  - Verified $\mathcal{G}_{\mathcal{H}}$: simple single-source depth-$8$ executable DAG with $15 + n + 2m$ vertices, $\mu = 12$, $|W| = 56 + 4n + 24m \le 12|V|$.
  - Soundness ($\Rightarrow$): $(b, c)$-profiles force $x(r) \in \{1, 2\}$ at every $f_r = \mathrm{PAR}(d, e)$; monochromatic $C = \{p, q, r\}$ yields at most $3 < 4$ instances in $W(i_C)$ compatible with the $4$ copies of $(1, 1)$ (or $(2, 2)$) in $W(j)$, contradiction.
  - Completeness ($\Leftarrow$): non-monochromatic $C$ ($n_1, n_2 \in \{1, 2\}$) admits an explicit bijection at $k_C$ compatible on both $W(b)$ and $W(c)$; checked that common ancestors of $(d, e)$ are $\{a, a_1, a_2, b\}$ and common ancestors of $(i_C, j)$ are $\{a, a_1, a_2, b, c\}$, with $|W(a)| = |W(a_1)| = |W(a_2)| = 1$, guaranteeing $0$-overlap across every node of $\mathcal{G}_{\mathcal{H}}$. Corollary 1 (no output-polynomial construction unless $\mathsf{P} = \mathsf{NP}$) is immediate.
- **Theorem 2 (Exact threshold $\mu = 9$ vs. $\mu = 10$, ll. 101–148): SOUND.**
  - Part (a): all 12 pairing tables for $\mathcal{C}_9$ ($29$ nodes, $|W| = 175$) independently verified directly from Definition 1 with exact overlap `0`; Corollary 5 + §5 local pullbacks yield polynomial-time construction for all $\mu(\mathcal{G}) \le 9$.
  - Part (b): verified every case of the hand proof of $\gamma(\mathcal{G}_{10}) \ge 1$ (unique $W(u_4)$ up to symmetry, unique $W(u_6)$ and $L = W(v_{4,6})$, and all 3 cases for the wildcard partner $p^* \in W(v_{2,3})$: Cases 1–2 give $6 > 5$, Case 3 gives $8 > 7$ incompatible with $(1, 1)$). Upper bound $\gamma(\mathcal{G}_{10}) \le 1$ holds both via explicit run in `verify.py` and directly from Theorem 3 ($\mu = 10 \le 23$).
- **Theorem 3 ($\gamma(\mathcal{C}_{23}) \le 1$ via circle-arc neighbor transitivity, ll. 151–189): SOUND.**
  - Verified Lemma 3.1 (nested closed arcs $[x_{L_i}, x_{R_i}] \subseteq [x_{L_m}, x_{R_m}]$ for $m < i \le t$), Lemma 3.2 (pairwise disjoint endpoint sets across $p \ge 1$ maximal contiguous cyclic intervals separated by empty arcs for every $i \ge 2$, prefix-sum excess $\le \max P - \min P \le 1$, Hall's theorem), inductive invariant $\mathcal{R}_{H_{23}}(w^{(u_k)}_t) \cap W(u_m) \subseteq S(t, m)$ (including $i = j$ and ALT nodes $v_{i,j}$), and exact halving bound $\max(1, 1 + \lfloor\log_2(\mu/12)\rfloor)$ from `TR01-038` Theorem 4.
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Metadata Note & Scope Caveats

1. **Metadata note:** Add the journal version citation ***J. Discrete Algorithms* 2(4):471–500 (2004), `DOI:10.1016/j.jda.2004.04.007`** (from Gate 2 `notes/novelty-gate2.md`) to `TARGET.md`.
2. **Scope caveats (*What is not established*):** Existence of a PAR-output DPG with $\gamma(\mathcal{G}) \ge 2$ (now forced to $\mu \ge 24$), asymptotic tightness of $\gamma(\mathcal{G}) \le \log_2 \mu(\mathcal{G})$, exact complexity of $\gamma(\mathcal{G}) = 0$ for unrestricted exponential-$\mu$ inputs (between $\mathsf{NP}$ and $\mathsf{NEXPTIME}$), and intermediate constant multiplicities $\mu \in \{10, 11\}$ remain open. Written proof and exact finite verification; not peer-reviewed and not yet Lean-formalized.
