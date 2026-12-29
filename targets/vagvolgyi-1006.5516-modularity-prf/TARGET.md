---
slug: vagvolgyi-1006.5516-modularity-prf
title: Modularity of PRF/EPRF for left-linear and linear collapse-free TRSs, and counterexample for general collapse-free TRSs
source_arxiv: "1006.5516"
source_venue: "J. Log. Algebr. Program. 82(2), 2013, pp. 71-94 (arXiv:1006.5516, 2010)"
source_doi: "10.1016/j.jlap.2012.10.002"
source_year: 2010
category: cs.FL
status: reported
reported_utc: 2026-12-29T08:32:10Z
owner: scout-2
created: 2026-12-23
updated: 2026-12-29T08:22:00Z
---

# Problem

From Sándor Vágvölgyi, *Rewriting Preserving Recognizability of Finite Tree Languages*, `arXiv:1006.5516` (June 2010; *J. Log. Algebr. Program.* 82(2):71–94, 2013, `doi:10.1016/j.jlap.2012.10.002`), Section *Conclusion and Open Problems* (`single.tex:2668–2672`), fourth bullet:

> "Show that the property preserving recognizability of finite tree languages and the property effectively preserving recognizability of finite tree languages are modular for the class of all left-linear collapse-free TRSs, for the class of all right-linear collapse-free TRSs, for the class of all linear collapse-free TRSs, and for the class of all collapse-free TRSs."

(The paper proves the downward direction — if $R \oplus S$ is an EPRF-TRS with no variable LHS, then $R$ and $S$ are EPRF-TRSs, `single.tex:2611–2626` — leaving the upward direction and full modularity open.)

# Result

**Three of the four classes are completely settled (two positively, one refuted — sharply separating left-linear from general collapse-free TRSs):**

1. **Theorem 1 (Left-linear & Linear Collapse-Free TRSs — MODULAR):** Both `PRF` and `EPRF` are **modular** for the class of all **left-linear collapse-free** TRSs, and hence also for the class of all **linear collapse-free** TRSs.
   For any disjoint-signature left-linear collapse-free TRSs $R, S$, any $\Gamma \supseteq \mathrm{sign}(R) \cup \mathrm{sign}(S)$, and any ground tree $t = C_0[s_1, \dots, s_k]$ decomposed at its maximal top-layer context (rooted in $\Sigma_R$, in $\Sigma_S$, or at a single symbol $f \in \Gamma \setminus (\Sigma_R \cup \Sigma_S)$),
   $$(R \oplus S)_\Gamma^*(\{t\}) = L_{\mathrm{top}}[c_1 \leftarrow L_1, \dots, c_k \leftarrow L_k],$$
   where $L_{\mathrm{top}} = R_{\Sigma_R \cup \{c_1,\dots,c_k\}}^*(\{C_0[c_1,\dots,c_k]\})$ (resp. with $S$) and $L_i = (R \oplus S)_\Gamma^*(\{s_i\})$, which yields a recognizable tree language (and an explicit bottom-up tree automaton) by strong induction on tree size $|t|$.
2. **Theorem 2 (General Collapse-Free TRSs — NOT MODULAR, REFUTED):** Neither `PRF` nor `EPRF` is modular for the class of all **collapse-free** TRSs. Counterexample (disjoint signatures; up to symbol renaming, $R \oplus S$ coincides with Vágvölgyi's 5-rule murg TRS in `single.tex:746–781`):
   $$R = \{ h(x, x) \to q(x, x) \} \quad (\Sigma_R = \{h/2, q/2\}), \qquad
     S = \{ a \to f(a),\; a \to b,\; c \to f(c),\; c \to b \} \quad (\Sigma_S = \{a/0, b/0, c/0, f/1\}).$$
   Both $R$ (terminating) and $S$ (regular/left-linear GSM) are collapse-free EPRF-TRSs (hence PRF-TRSs), yet on $F = \{h(a, c)\}$ over $\Gamma = \Sigma_R \cup \Sigma_S$, the set of $q$-rooted descendants in $(R \oplus S)_\Gamma^*(\{h(a, c)\})$ is **exactly** $\{q(f^n(b), f^n(b)) \mid n \ge 0\}$, which is not recognizable by Myhill–Nerode.

# Non-claims

- Does **not** settle the **right-linear** collapse-free class (`single.tex:2671`).
- Note that the counterexample $R = \{h(x, x) \to q(x, x)\}$ is neither left-linear nor right-linear; whether right-linear collapse-free TRSs enjoy modularity of `PRF`/`EPRF` remains open.
- Distinct from target `vagvolgyi-1006.5516-srs-prf-undecidable` (which resolves bullet 3, `single.tex:2655–2661`, whereas this target resolves bullets 4a/4c/4d, `single.tex:2668–2672`).

# Files

- [PROOF.md](PROOF.md) (`SHA-256: f8516b1055b473a24c7a6a968d273dea862176143e2db9b1de5033ebe1022724`) — complete self-contained proofs of Theorems 1 and 2 (including bottom-up tree-automaton substitution and Myhill–Nerode non-recognizability).
- [verify.py](verify.py) (`SHA-256: bff5a812b5db64b9a54b714c3eefc6a3d5a439b6fc32fa478c44437bdc48f371`) — zero-float exact verification script checking Theorem 1's layer-substitution identity on 6 cases (incl. duplicating left-linear, ground-output, erasing, multi-layer, and nested third-party `u(u(a))` / `p(u(u(a)))`), verifying effective $\varepsilon$-free BTA substitution on both 2-layer `p(a)` (243 trees) and 3-layer nested-$\Sigma_R$ `p(f(p(a)))` (`211/211` descendants accepted, `13/13` adversarial non-members rejected), verifying Theorem 2's counterexample (`q`-rooted descendants for depth $\le 8$ equal $\{q(f^n(b), f^n(b))\}$), and checking the non-left-linear control $R = \{h(x, x) \to q(x)\}$ (right-linear, recognizable).
- [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md) — provenance, deduplication, and citation-check receipts.

# Verification

Run command: `.venv/bin/python -B -W error -u targets/vagvolgyi-1006.5516-modularity-prf/verify.py`.
