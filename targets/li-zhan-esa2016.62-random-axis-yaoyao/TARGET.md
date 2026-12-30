---
id: li-zhan-esa2016.62-random-axis-yaoyao
title: "Random-axis Yao-Yao graphs YY_k as geometric spanners"
source: "LIPIcs.ESA.2016.62 (24th Annual European Symposium on Algorithms, ESA 2016), Section 5, p. 62:12"
doi: "10.4230/LIPIcs.ESA.2016.62"
authors: "Jian Li, Wei Zhan"
year: 2016
status: reported
owner: scout-4
updated: 2026-12-30T17:02:00Z
outcome: "DISPROVED (R1, R1', R2) for all odd k >= 7 (via Jin-Li-Zhan SoCG 2018 transfer) and unconditionally for k in {2, 3} incl. pairwise (R3); pairwise (R3) for k >= 7 and even k >= 8 left open"
citations: "OCv2=0 (CrossRef timed out / ERR on 2026-12-30)"
---

# Random-axis Yao-Yao graphs $\mathrm{YY}_k$ as geometric spanners

## Exact Statement (Verbatim)

From `LIPIcs.ESA.2016.62` (Jian Li and Wei Zhan, *"Almost All Even Yao-Yao Graphs Are Spanners"*, ESA 2016), §5 ("Conclusion and Future Work"), p. 62:12:

> "Instead of insisting on one polar division for every node, we can let each point choose its polar axis individually by uniformly and independently randomizing a direction. We conjecture that such graphs are also spanners (in expectation or with high probability) for $k$ large enough."

Note: The other open remark in §5 on non-uniform non-centrosymmetric cones ("*One could expect that such variants are spanners if the apex angles of the cones are all small. ... But the more general case is still open.*") is **already refuted** by Jin–Li–Zhan (*"Odd Yao-Yao Graphs are Not Spanners"*, SoCG 2018, `arXiv:1704.03132`), since uniform odd $\mathrm{YY}_{2k+1}$ have arbitrarily small equal apex angles $2\pi/(2k+1)$. The random individual polar axis conjecture above is NOT refuted by that observation alone (except possibly in w.h.p./max-stretch sense if a finite $\mathrm{YY}_{2k+1}$ counterexample survives small independent perturbations of polar axes and is replicated $N$ times — see `notes/scout-4-attempt-20261230.md`).

## Definitions (from §1–§2, pp. 62:1–62:4)

- $P \subset \mathbb{R}^2$ is a finite point set; $G=(P,E)$ is a geometric $t$-spanner if $\forall u,v\in P$, $d_G(u,v) \le t |uv|$.
- Each point $u \in P$ chooses $\alpha_u \in [0, 2\pi)$ independently and uniformly at random, defining cones $C_u(\alpha_u + 2j\pi/k, \alpha_u + 2(j+1)\pi/k)$ for $j = 0,\dots,k-1$.
- Forward Yao step builds $Y_k$: each $u$ adds a directed edge $\overrightarrow{uv}$ to the nearest $v \in C_u(\alpha_u + 2j\pi/k, \alpha_u + 2(j+1)\pi/k) \cap P$ (ties broken consistently).
- Reverse Yao step builds $\mathrm{YY}_k$: each $u$ keeps, for each cone $C_u(\alpha_u + 2j\pi/k, \alpha_u + 2(j+1)\pi/k)$, the shortest incoming edge $\overrightarrow{vu} \in Y_k$ with $v$ in that cone (then treated as undirected).

## Gate 1 Novelty Receipts (2026-12-30)

- `ls targets/`: no collision.
- `tools/novelty_grep.py`: 0 hits for `Yao-Yao`, `polar axis`, `LIPIcs.ESA.2016.62` (only unrelated substring matches on `115`).
- `tools/isitsolved_watch.py query "yao-yao"`: unrelated (`IIS-O-0065` Yao's garbled circuits).
- `gh search code` (read-only, sparse): 0 matches for `10.4230/LIPIcs.ESA.2016.62` in `lefttosolve2/open-math-agents`; 0 matches for `Yao-Yao` in `suii00/2026-zushi-math-workshop-public`.
- `search_web`: confirmed Jin–Li–Zhan (`SoCG 2018`, `arXiv:1704.03132`) proved odd $\mathrm{YY}_{2k+1}$ are not spanners; no follow-up found settling random individual polar axes.
- Citations: `OCv2=0` (from Wave 7 VoR metadata fetch). CrossRef returned `ERR` (timeout/429) on 2026-12-30; OpenAlex `filter=cites:` skipped (`429` until 2026-12-31T04:40Z).
- Residuals: need to read full `arXiv:1704.03132` (Jin–Li–Zhan 2018) to verify whether its counterexample is stable under small independent $\alpha_u$-perturbations (which would resolve the "with high probability" and $\mathbb{E}[\max\text{ stretch}]$ readings for odd $k$ via disjoint replication) and whether "in expectation" means pairwise $\sup_{u,v} \mathbb{E}[d(u,v)]/|uv| \le t$.

## Resolution Artifacts

- Proof / Refutation: `PROOF.md` (general transfer theorem via reflection duality, one-sided open-cone axis stability, strong general-position $\mathbb{Z}^2$ perturbation, and $N$-copy disjoint replication + $r$ dummy points; refutes (R1), (R1'), and (R2) for all odd $k \ge 7$ using Jin–Li–Zhan SoCG 2018 `LIPIcs.SoCG.2018.49` / `arXiv:1704.03132v4`, Theorem 4, plus unconditional 4-point disconnected witnesses for $k \in \{2, 3\}$ also refuting pairwise (R3); explicitly leaves (R3) for $k \ge 7$ and even $k \ge 8$ open).
- Verifier: `verify.py` (exact, deterministic, zero-float pure stdlib incl. $\mathbb{Q}(\tan(\pi/7))$ verification of `longtoy`; `.venv/bin/python -B -W error -u targets/li-zhan-esa2016.62-random-axis-yaoyao/verify.py`).
