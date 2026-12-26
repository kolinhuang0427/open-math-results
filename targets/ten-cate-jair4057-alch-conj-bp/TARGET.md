---
slug: ten-cate-jair4057-alch-conj-bp
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T19:00:35Z
source: "Balder ten Cate, Enrico Franconi, and Inanc Seylan, Beth Definability in Expressive Description Logics, Journal of Artificial Intelligence Research 48 (2013), 347-414, Section 5 (p. 394)"
doi: "10.1613/jair.4057"
vor_url: "https://jair.org/index.php/jair/article/view/10842"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10842/25877"
vor_pdf_sha256: "4ac670ed1a856ec49361b2a231efeaf2ca1181001c02749ea9d0d2b5935ab9f4"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2013 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.4057", "jair:10842/25877"]
tags: ["description-logics", "beth-definability", "model-theory", "role-conjunction", "alch", "diamond-oa"]
---

# Target: Beth Definability for $\mathcal{ALCH}$ with Role Conjunction (ten Cate, Franconi, & Seylan, *JAIR* 2013)

- **Source:** Balder ten Cate, Enrico Franconi, and İnanç Seylan, *Beth Definability in Expressive Description Logics*, *Journal of Artificial Intelligence Research* **48** (2013), 347–414 (submitted 05/13; published 11/13; age `13.1` years as of Dec 2026), Section 5 (p. 394 / PDF p. 48) and Definition 4.7 (p. 380 / PDF p. 34).
- **PDF checked (publisher VoR):** `610,014` bytes, `68` pages, SHA-256 `4ac670ed1a856ec49361b2a231efeaf2ca1181001c02749ea9d0d2b5935ab9f4`, zero errata on publisher page.

## Verbatim Problem Statement

**Open question** (Section 5, p. 394 / PDF p. 48):
> "In a similar way, one can try to identify an extension of $\mathcal{ALCH}$ that has BP. In the proof of Theorem 4.18, our argument for the failure of BP in the considered logics was that they can not express role conjunction. It remains open if $\mathcal{ALCH}$ extended with the role conjunction constructor has BP."

Here BP is the projective Beth definability property (Definition 4.7, p. 380): for every concept $C$, TBox $T$, and signature $\Sigma \subseteq \mathrm{sig}(C, T)$, if $C$ is implicitly definable from $\Sigma$ under $T$ (i.e., $C^{\mathcal{I}} = C^{\mathcal{J}}$ for all models $\mathcal{I}, \mathcal{J} \models T$ with $\Delta^{\mathcal{I}} = \Delta^{\mathcal{J}}$ agreeing on $\Sigma$), then there exists a concept $D$ with $\mathrm{sig}(D) \subseteq \Sigma$ such that $T \models C \equiv D$.

## Result (`YES` — $\mathcal{ALCH}(\cap)$ Has the Beth Definability Property)

We prove in `PROOF.md` that $\mathcal{ALCH}(\cap)$—extending $\mathcal{ALCH}$ with the role conjunction constructor $R_1 \sqcap R_2$ interpreted as $(R_1 \sqcap R_2)^{\mathcal{I}} = R_1^{\mathcal{I}} \cap R_2^{\mathcal{I}}$—**has the projective Beth definability property (BP)**. The proof holds **both** when role inclusion axioms (RIAs) are restricted to atomic role names ($P_1 \sqsubseteq P_2$) **and** when RIAs allow arbitrary role conjunctions ($R_1 \sqsubseteq R_2$).

Given an implicit definition of $C$ from $\Sigma$ under $T$ with no explicit $\mathcal{ALCH}(\cap)(\Sigma)$-definition, compactness produces a separating pair $(\mathcal{I}_0, s_0) \models T_1$ and $(\mathcal{J}_0, w_0) \models T_2$ (where $T_2 = \varphi(T_1)$ is a fresh copy of $T_1$ fixing $\Sigma$ pointwise) sharing the same $\Sigma$-concept type $\mathrm{tp}_\Sigma$. A countable disjoint-union closure of $\omega$-saturated elementary extensions produces $(\mathcal{I}_\infty, \mathcal{J}_\infty)$ on which the $\Sigma$-type-matching relation $Z$ is total and satisfies forth/back for all finite nonempty $\Sigma$-role conjunctions. Unraveling $(s_0, w_0)$ into a rooted tree model $\mathcal{M}$ over $Z$—labeling each left child edge with $Q_1(s, s') \cup \mathrm{cl}_{T_2}^{\Sigma_2}(Q_1(s, s') \cap \Sigma)$ and symmetrically for right children—yields a model $\mathcal{M} \models T_1 \cup T_2$ (using $\Sigma$-renaming invariance for RIAs and the Truth Lemma for CIAs) separating $C_1$ from $C_2$ at the root, contradicting implicit definability.

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/ten-cate-jair4057-alch-conj-bp/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=6663
THM418_REPAIR_OK checked=16400 models=1168
DISJOINT_UNION_OK checks=132
TREE_AMALGAM_OK cases=6 nodes=32 truth_lemma_checks=2928 max_depth=3 depth2_tl_checks=12150 naive_ria_violation=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target resolves the Section 5 (p. 394) open question of ten Cate, Franconi, and Seylan (*JAIR* **48**, 2013) affirmatively: $\mathcal{ALCH}(\cap)$ has BP, both for atomic RIAs $P_1 \sqsubseteq P_2$ and for general conjunctive RIAs $R_1 \sqsubseteq R_2$.
- It does **not** settle: Beth definability in the finite (BPF) or the finite model property (FMP) for $\mathcal{ALCH}(\cap)$; BP for extensions with transitive roles ($\mathcal{S}$), inverse roles ($\mathcal{I}$), functionality/number restrictions ($\mathcal{F}, \mathcal{Q}$), or nominals ($\mathcal{O}$); effective computation or size bounds for explicit definitions; Craig interpolation for arbitrary distinct TBox pairs $\langle T_1, T_2 \rangle$; or the other Section 5 open questions ($\mathcal{ALCFI}$ BPF / FO lower bound).
- The proof uses standard first-order model theory (compactness and existence of $\omega$-saturated elementary extensions in finite signatures; Chang & Keisler, *Model Theory*, Corollary 5.1.5 / Theorem 5.1.14).
- `verify.py` provides finitary pure-integer checks (Theorem 4.18's repair across all $16{,}400$ interpretations of domain sizes $1$ and $2$ including self-loops, disjoint-union invariance, finite-depth tree amalgamation across $6$ cases including a cyclic depth-$3$ tree, the Truth Lemma on role depth $\le 1$ across all $6$ cases and on nested depth-$2$ concepts on the cyclic depth-$3$ tree, and necessity of $\mathrm{cl}_{T_2}^{\Sigma_2}(\Gamma)$); the universal theorem over arbitrary infinite interpretations is established by `PROOF.md`.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
