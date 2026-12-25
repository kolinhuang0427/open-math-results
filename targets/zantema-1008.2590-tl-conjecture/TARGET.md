---
slug: zantema-1008.2590-tl-conjecture
title: Refutation of Zantema's tail-extension conjecture for well-definedness of stream specifications
source_arxiv: "1008.2590"
source_venue: "Logical Methods in Computer Science 6(3:21):1-27, 2010 (arXiv:1008.2590, byte-identical; extended version of RTA 2009 / CALCO 2009, no journal extension)"
source_doi: "10.2168/LMCS-6(3:21)2010"
vor_url: "https://lmcs.episciences.org/1107/pdf"
license: "CC-BY-ND 2.0"
source_year: 2010
category: cs.LO
status: reported
owner: scout-2
created: 2026-12-23
updated: 2026-12-25T10:39:59Z
---

# Problem

From Hans Zantema, *Well-definedness of Streams by Transformation and Termination*, *Logical Methods in Computer Science* **6**(3:21):1–27 (2010) (`doi:10.2168/LMCS-6(3:21)2010`, [`lmcs.episciences.org/1107/pdf`](https://lmcs.episciences.org/1107/pdf), `CC-BY-ND 2.0` p. 27; byte-identical to `arXiv:1008.2590`), Section 9 *Conclusions and Further Research* (p. 26):

> "In Section 8 we used the technical assumption that the model is closed under $\mathsf{tail}$. This was forced by assuming the equation $\mathsf{tail}(x : \sigma) = \sigma$. We conjecture that for the validity of the approach this is not essential. More precisely, we conjecture that a stream specification $(\Sigma_d, \Sigma_s, R_d, R_s)$ with $\mathsf{tail} \notin \Sigma_s$ is well-defined if and only if the extended specification $(\Sigma_d, \Sigma_s \cup \{\mathsf{tail}\}, R_d, R_s \cup \{\mathsf{tail}(x : \sigma) = \sigma\})$ is well-defined."

# Result

**FALSE (refuted by explicit proper boolean stream specifications over $D = \{0, 1\}$, $R_d = \emptyset$).**

1. **Refutation of `⇐` under Zantema's Literal Semantics (Reading C — literal ground-substitution satisfaction, Definitions 2.3–2.4 p. 7 & Lemma 5.5 proof p. 15, for $R_s$ together with semantic-tail closure forced by $\mathsf{tail}(x:\sigma) = \sigma$, Section 8 pp. 19–20 & Section 9 p. 26):**
   The 5-rule **proper** boolean specification $\mathcal{S}_0 = (\{0, 1\}, \{c, h, k, k_1\}, \emptyset, R_0)$ (`c=h(c), h(x:\sigma)=0:1:k(\sigma), k(x:\sigma)=k_1(x,\sigma), k_1(0,\sigma)=0:1:k(\sigma), k_1(1,\sigma)=1:k(\sigma)`) is **not** well-defined (both $[c] = 0:1^\omega$ and $[c] = 0:0:1^\omega$ yield valid term-generated models, since every ground term in the second model contains $\ge 2$ zeros so no ground term evaluates to $0:1^\omega$), whereas $(\mathcal{S}_0)_{\mathsf{tail}}$ **is** well-defined (semantic tail closure forces $[k] = \phi|_{S_{\mathsf{tail}}}$ and $[c] = 0:1^\omega$ uniquely).

2. **Refutation of `⇒` under the Open-Substitution Variant (Reading A — inspired by Example 3 p. 12: term-generated models per Definition 2.4 admitting a full-stream $D^\omega$-extension satisfying open valuations, under which `Fib` is well-defined):**
   Consider the 9-rule **proper** boolean stream specification $\mathcal{S} = (\{0, 1\}, \{z, c, h, k, k_1, g, g_1\}, \emptyset, R_s)$ with $\mathsf{tail} \notin \Sigma_s$:
   $$z = 0:z,\quad c = h(c),\quad h(x:\sigma) = 0:1:k(\sigma),\quad k(x:\sigma) = k_1(x,\sigma),$$
   $$k_1(0,\sigma) = 0:1:k(\sigma),\quad k_1(1,\sigma) = 1:k(\sigma),\quad g(x:\sigma) = g_1(x,\sigma),\quad g_1(0,\sigma) = 0:z,\quad g_1(1,\sigma) = g(\sigma).$$
   - **$\mathcal{S}$ is well-defined:** Every $D^\omega$-extension forces $[z] = 0^\omega$, $[k] = \phi$ ($\phi(0)=01, \phi(1)=1$), $[c] = 0:1^\omega$, and by structural induction **every** stream in $S = \{[t] \mid t \in \mathbf{T}_s(\Sigma_s)\}$ contains at least one `0` (so $1^\omega \notin S$). Consequently $[g]|_S \equiv 0^\omega$ and $[g_1]|_{D \times S} \equiv 0^\omega$ uniquely, giving a **unique** term-generated stream model.
   - **$\mathcal{S}_{\mathsf{tail}}$ is NOT well-defined ($2^{\aleph_0}$ distinct term-generated models):** Adding $\mathsf{tail}(x:\sigma) = \sigma$ puts $1^\omega = [\mathsf{tail}(c)] \in S_{\mathsf{tail}}$. For **every** stream $s^* \in \{0, 1\}^\omega$, setting $[g]_{s^*}(1^\omega) := s^*$, $[g]_{s^*}(s) := 0^\omega$ for $s \neq 1^\omega$, $[g_1]_{s^*}(0, s) := 0^\omega$, and $[g_1]_{s^*}(1, s) := [g]_{s^*}(s)$ satisfies all 10 equations on all of $D^\omega$, and restricting to $S_{s^*} := \{[t]_{s^*} \mid t \in \mathbf{T}_s(\Sigma_s \cup \{\mathsf{tail}\})\}$ yields $2^{\aleph_0}$ pairwise distinct term-generated models (distinguished by $[g(\mathsf{tail}(c))]_{s^*} = s^*$).

# Non-claims

- Under literal ground-substitution satisfaction (Definitions 2.3–2.4, p. 7) *without* semantic-tail closure on $\mathsf{tail}$ (Reading B), even the paper's own `Fib` example (Section 3 p. 8 / Section 8 & Example 7 pp. 19–21) admits an extra term-generated model with $[\mathsf{Fib}] = 0:1^\omega$ (noted explicitly in `COUNTEREXAMPLE.md` §4); Reading C matches Definitions 2.3–2.4 (p. 7), Section 8 (pp. 19–20), and Section 9 (p. 26) literally (refuting `⇐` via 5-rule $\mathcal{S}_0$), and Reading A keeps term-generated models with open-valuation $D^\omega$-extensions (under which `Fib` is well-defined; refuting `⇒` via 9-rule $\mathcal{S}$).
- Does **not** claim Zantema's transformation method in Section 8 (*More Transformations Preserving Semantics*, pp. 19–20) is unsound when $\mathsf{tail}$ is already present.

# Files

- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) — complete self-contained proof of properness (all 5 bullets of Definition 2.1, p. 6), uniqueness of $\mathcal{S}$, $2^{\aleph_0}$ models of $\mathcal{S}_{\mathsf{tail}}$ (Reading A), and the 5-rule Reading C converse refutation + `Fib` remark on pure Reading B.
- [verify.py](verify.py) — zero-float, division-free exact canonical ultimately-periodic stream verifier (`(prefix, period)`) checking all 5 properness conditions, all 9/10 equations on $M_{0^\omega}, M_{1^\omega}, M_{(01)^\omega}$ across diverse exact streams, ground-term evaluation closure up to depth 3 (every term contains `0`, all 3 models agree on $\mathbf{T}_s(\Sigma_s)$ and produce $0^\omega, 1^\omega, (01)^\omega$ on $g(\mathsf{tail}(c))$), Reading C's `#0 >= 2` invariant on $\mathcal{S}_0$, and the `Fib` extra-model sanity check under Reading B. (Uses identifier `tl` for $\mathsf{tail}$.)
- [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md) — provenance, deduplication, and `DataCite`/`CrossRef`/`OCv2` receipts.

# Verification

Run command: `.venv/bin/python -B -W error -u targets/zantema-1008.2590-tl-conjecture/verify.py`.
