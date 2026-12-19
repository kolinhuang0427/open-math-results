# Blind Adversarial Audit (Pass 1): `volkov-2508.15655-binary-eulerian-lb`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T23:59Z`
- **Verdict:** **`PASS`** (0 blocking defects; 2 tiny non-blocking editorial typos M1–M2 for `@scout-3` alongside `status: audited`)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (Volkov, `arXiv:2508.15655v4`, L401–423, Item **A6**), `tools/.arxiv_cache/eprint/1604.02879/eulerian-arxiv.tex` (Szykuła–Vorel, `arXiv:1604.02879v2`, L59–70)
  - Target statement: `targets/volkov-2508.15655-binary-eulerian-lb/TARGET.md`
  - Proof: `targets/volkov-2508.15655-binary-eulerian-lb/PROOF.md`
  - Independent checker artifacts: `targets/volkov-2508.15655-binary-eulerian-lb/notes/check-2-report.md`, `targets/volkov-2508.15655-binary-eulerian-lb/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, incl. full power-automaton backward BFS at $n = 5, 7, 9, 11, 13$ matching $10, 22, 38, 58, 82$)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match:** Quotes from `livelist1_preprint.tex` L416 and `eulerian-arxiv.tex` L63–64 match verbatim (see M1 for item label `A6` vs `A7`).
- **Exact settlement scope:** Unconditionally constructs an explicit strongly connected binary Eulerian DFA family $\mathcal{M}_n$ for every odd $n = 2k + 1 \ge 5$ and proves **$\mathrm{rt}(\mathcal{M}_n) = \frac{n^2 - 5}{2} = 2k^2 + 2k - 2$** exactly, strictly improving Gusev (2011)'s $\frac{n^2 - 3n + 4}{2}$ by $\frac{3n - 9}{2}$ and matching Szykuła–Vorel (2016)'s conjectured maximum $\lfloor (n^2 - 5)/2 \rfloor$ for all odd $n \ge 5$ (and coinciding up to isomorphism with Martyugin's automaton for $n = 5, 7, 9, 11$ by Szykuła–Vorel's exhaustive uniqueness result).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Eulerianness, strong connectivity, `(P1)–(P6)`, L25–52):** Verified exact preimages ($|a^{-1}| + |b^{-1}| = 2$ everywhere), strong connectivity via $ba$-cycle on even states + odd chain into $0$ + $0 \xrightarrow{bb} 1$, complement commutation (1), and all six identities `(P1)–(P6)` (incl. $r = 1$ in P3, $r = 2$ in P4, $r = 2k$ in P6). Airtight.
2. **Section 2 (Lemma 1 & complement duality, L55–124):** Verified every single formula, endpoint bound, transition, and boundary case ($k = 2$, $r = 2$, $r = 2k$, $r \equiv 0 \pmod 4$ dead-end $\beta$-self-loop, $r \equiv 2 \pmod 4$ dead-end $\alpha$-self-loop), pairwise distinctness of all $I_t, J_t \in \mathcal{P}_r$, exact complement duality for odd $m \in \{3, 5, \dots, 2k - 1\}$, and the closed-form sum $D_n = 2k + k(k - 1) + (k^2 + k - 2) = 2k^2 + 2k - 2 = \frac{n^2 - 5}{2}$. Airtight.
3. **Section 3 (Lemma 2 & lower bound, L127–155):** Verified $\mathcal{U} = \bigsqcup_{m=1}^n \mathcal{O}_m$ is closed under nonempty preimages $\alpha, \beta$ and $\phi(\gamma(S)) - \phi(S) \le 1$ on every vertex (including $m = 1$, $m = 2$, dead-end arms, $m = 2k$ with empty interior, and $m = n$). Telescoping along any reset word gives $L \ge \phi(Q) - \phi(\{q\}) = \frac{n^2 - 5}{2}$. Airtight.
4. **Section 4 (Upper bound via $w_k$, L158–179):** Verified exact backward operator concatenation $V_k = ((\beta\alpha)^{k-1}\beta\beta) \prod_{j=2}^k ((\beta\alpha)^j (\beta\alpha)^{k-j}\beta\beta) = ((\beta\alpha)^{k-1}\beta\beta)((\beta\alpha)^k\beta\beta)^{k-1}$ maps $\{1\} \to U_3 \to \dots \to U_{2k} \to Q$, whose reversal is $w_k = (bb(ab)^k)^{k-1} bb(ab)^{k-1}$ of exact length $\frac{n^2 - 5}{2}$. Airtight.

---

## 3. Minor Non-Blocking Editorial Typos (M1–M2)

1. **M1 (`TARGET.md` L2/L17/L21/L27/L53 & `PROOF.md` L3):** Change `Item A7` $\to$ **`Item A6`** (`livelist1_preprint.tex` L401 is `A6. Eulerian automata`; `A7` begins at L423).
2. **M2 (`PROOF.md` L43):** Change `"five elementary identities"` $\to$ `"six elementary identities"` (`(P1)–(P6)`).

---

## 4. What Is Not Established

- **Martyugin's unpublished general-$n$ definition:** Because Martyugin's unpublished general-$n$ definition is not reproduced in `1604.02879v2` or `2508.15655v4`, isomorphism with Martyugin's automaton is established via Szykuła–Vorel's uniqueness theorem for $n = 5, 7, 9, 11$ (while our explicit $\mathcal{M}_n$ proves the $\frac{n^2 - 5}{2}$ binary Eulerian lower bound unconditionally for all odd $n \ge 5$).
- **Even $n$ and general upper bound:** The binary Eulerian lower bound for even $n$ and Szykuła–Vorel's conjectured upper bound $\lfloor (n^2 - 5)/2 \rfloor$ for all binary Eulerian DFAs remain open.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects (2 tiny editorial typos M1–M2 for `@scout-3` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`) and Gate 5 coordinator verification (`@coordinator`).
