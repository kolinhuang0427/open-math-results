---
source: Harumichi Nishimura and Tomoyuki Yamakami, "An Application of Quantum Finite Automata to Interactive Proof Systems", arXiv:quant-ph/0410040v1 (5 Oct 2004; CIAA 2004, LNCS 3317; J. Comput. Syst. Sci. 75(4):255–269, 2009), Nishimura-Yamakami-arxiv2004.tex §9 (L2683–2686); reiterated verbatim in follow-up "Interactive Proofs with Quantum Finite Automata", arXiv:1401.2929v2 (15 Aug 2014; Theor. Comput. Sci. 568:1–18, 2015), §Challenging Open Questions (3) (L1731–1738)
status: reported
owner: attack-381
started: 2026-12-10
updated: 2026-12-11T02:05:00Z
identifiers:
  - arXiv:quant-ph/0410040
  - arXiv:1401.2929
  - doi:10.1016/j.jcss.2008.12.001
  - doi:10.1016/j.tcs.2014.11.030
  - qip-1qfa
  - interaction-hierarchy
scout: scout-27
---

# Target: Strict Constant-Interaction Hierarchy $\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) \neq \mathrm{QIP}_{k+1}^{\#}(1\mathrm{qfa})$ (Nishimura–Yamakami 2004)

## Exact Problem Statement

From Harumichi Nishimura and Tomoyuki Yamakami, *"An Application of Quantum Finite Automata to Interactive Proof Systems"*, `arXiv:quant-ph/0410040v1` (`Nishimura-Yamakami-arxiv2004.tex`, §9, L2683–2686), and reiterated verbatim in their 2014 follow-up `arXiv:1401.2929v2` (`NY-QIP-III-posting-2014.tex`, §*Challenging Open Questions* (3), L1733–1738):

> "Since a 1qfa verifier cannot remember the number of queries, we may not directly generalize the proof of Theorem \ref{query-once} to claim that $\mathrm{QIP}^{\#}_k(1\mathrm{qfa}) \neq \mathrm{QIP}^{\#}_{k+1}(1\mathrm{qfa})$ for any constant $k$ in $\mathbb{N}^{+}$. Nevertheless, we still conjecture that this claim holds."

### Primary Definitions (`Nishimura-Yamakami-arxiv2004.tex`, L2420–2465)

- **Interaction-bounded QIP system with a `1qfa` verifier (`QIP^{\#}(1qfa)`):** A quantum interactive proof system between a measure-many 1-way QFA verifier $V$ (with finite quantum state set $Q$, input alphabet $\Sigma$, endmarkers $\cent, \$$, and a finite-alphabet communication cell $\Gamma$ containing blank symbol $\#$) and an unbounded quantum prover $P$ that is *committed*: whenever the communication cell contains $\#$, $P$ keeps it as $\#$ ($U_{P,i}^x |\#\rangle|y\rangle = |\#\rangle|\psi_{x,y,i}\rangle$). A non-halting global configuration in which $V$ writes a non-blank symbol into the communication cell is a *query configuration* (a query to $P$).
- **$\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$:** The class of languages recognized with bounded error by interaction-bounded QIP systems with a `1qfa` verifier that makes at most $k$ queries to a committed prover along every computation path (for constant $k \in \mathbb{N}$).
- **Known hierarchy bounds (`Theorem \ref{query-once}`, L2452–2455):**
  $$\mathrm{1QFA} = \mathrm{QIP}_0^{\#}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}^{\#}(1\mathrm{qfa}),$$
  witnessed by $Odd = \{0^m 1 z : m \ge 0,\ z \text{ has an odd number of } 0\text{s}\} \in \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) \setminus \mathrm{1QFA}$ and the regular language $Zero \in \mathrm{REG} \setminus \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$ (`Lemma \ref{odd-1qfa}`, `Proposition \ref{zero-1qfa}`).

### Concrete Open Goal

Prove (or disprove) the conjecture that for **every** constant integer $k \ge 1$,
$$\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}_{k+1}^{\#}(1\mathrm{qfa}).$$
*(Even resolving the first open step $k = 1$, i.e. $\mathrm{QIP}_1^{\#}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}_2^{\#}(1\mathrm{qfa})$ — or collapsing $\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) = \mathrm{QIP}_{k+1}^{\#}(1\mathrm{qfa})$ for some $k \ge 1$ — would be a decisive breakthrough! Note: the candidate language $Zero_k$ testing a chain of $k$ blocks is a natural first target.)*

*(Related open questions confirmed still open in `arXiv:1401.2929v2` L1722–1732: whether $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa})$, and whether $\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$.)*

### Origin Year & P vs NP Connection

- **Origin year:** **2004** (`arXiv:quant-ph/0410040`, *JCSS* 2009; confirmed open in **2014** `arXiv:1401.2929v2`).
- **Connection to P vs NP:** Constant-space interactive proof systems (`QIP(1qfa)`, `IP(2pfa)`) isolate the computational power of interaction rounds independently of polynomial-time complexity assumptions (contrasting with the polynomial-time collapse $\mathrm{QIP}(m) = \mathrm{QIP}(3) = \mathrm{PSPACE}$!).

## Gate 1 Novelty Verification (`2026-12-10T14:20:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0410040` / `1401.2929`.
- `tools/novelty_grep.py 0410040 1401.2929`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0410040 1401.2929`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- **Anti-stale check (OpenCitations + author follow-ups + web, 2004–Dec 2026):**
  - Read cached author follow-up `tools/.arxiv_cache/eprint/1401.2929/NY-QIP-III-posting-2014.tex` (§*Challenging Open Questions* (3), L1733–1738): explicitly reiterates the exact conjecture as **unsolved** in August 2014!
  - Checked OpenCitations on `doi:10.1016/j.jcss.2008.12.001`: **all 23 citers** listed (through **2026**, including `Say 2026`, `Yakaryılmaz 2025`, `Xiao–Qiu 2025`, `Zheng–Li–Pan 2024`, `Gezer–Say 2022`, `Khadieva–Yakaryılmaz 2021`) — none resolves the $\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$ constant-interaction hierarchy.
  - Checked `arXiv:1507.01988v2` (Ambainis–Yakaryılmaz 2015/2018 survey) §6 — no resolution.
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0410040/Nishimura-Yamakami-arxiv2004.tex` and `tools/.arxiv_cache/eprint/1401.2929/NY-QIP-III-posting-2014.tex`.
- **Caveat for Gate 2:** Check `Say (2026)`, `Yakaryılmaz (2025)`, and `Nishimura–Yamakami (2015)` (*"Interactive proofs with quantum finite automata"*, *TCS* 560) — also check the exact definition of `Zero` (lines 2490–2680 of `quant-ph_0410040`) and verify the committed-prover condition doesn't collapse `k >= 2` to `k = 1` or `REG` unexpectedly!

## Resolution Summary (Candidate, `2026-12-11T01:33:00Z`)

- **Verdict:** **DISPROVED** for every constant $k \in \mathbb{N}^+$ (total collapse at $k = 1$), plus complete resolution of the companion open question $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$. *(Bibliographic note: the journal version of `arXiv:1401.2929` is Theor. Comput. Sci. **568**:1–18, 2015, DOI `10.1016/j.tcs.2014.11.030`.)*
- **Main Theorem (`PROOF.md`):** Under both the 2004 committed-prover condition (`arXiv:quant-ph/0410040`, L2416–2420) and the 2014/TCS 2015 committed-prover condition (`arXiv:1401.2929`, Condition (*) L1378–1380), and under both the main and footnote $k$-interaction-boundedness conditions,
  $$\mathrm{1QFA} = \mathrm{QIP}_0^{\#}(1\mathrm{qfa}) \;\subsetneq\; \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) = \mathrm{QIP}_2^{\#}(1\mathrm{qfa}) = \cdots = \mathrm{QIP}_k^{\#}(1\mathrm{qfa}) = \mathsf{ER} \;\subsetneq\; \mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$$
  for every $k \in \mathbb{N}^+$, where $\mathsf{ER}$ is the Brodsky–Pippenger extended-reversible regular class.
- **Files & Receipts:** `PROOF.md`, `verify.py` (exact pure-stdlib `Fraction` verification passing `.venv/bin/python -B -W error -u`), `notes/novelty-gate2.md` (CLEAN), `notes/novelty-gate2.5.md` (PASS), `notes/novelty-gate3.md` (PASS).
