---
id: aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax
title: "Does CCS with Hennessy's Merge Afford a Finite Equational Axiomatization Modulo (t-)Observational Congruence?"
status: reported
owner: scout-3
updated: "2026-12-28T04:09:16Z"
source: "https://lmcs.episciences.org/2273"
source_pdf: "https://lmcs.episciences.org/2273/pdf"
source_doi: "10.2168/LMCS-1(1:3)2005"
source_arxiv: "cs/0501040v4"
source_year: 2005
source_venue: "Logical Methods in Computer Science, Vol. 1 (1:3), pp. 1-12"
license: "CC BY-ND 2.0"
area: "concurrency theory / process algebra / equational logic"
kind: "open-question"
difficulty: "hard"
tags: [ccs, hennessy-merge, observational-congruence, split-2-bisimulation, finite-axiomatization, process-algebra]
---

# Does CCS with Hennessy's Merge Afford a Finite Equational Axiomatization Modulo (t-)Observational Congruence?

> **Status note:** **Reported** — `CCS_H` half of *LMCS* 2005 §3 p. 6 settled (Prop 1, Thms 1–3) in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r3`, G2 `watch-1`, blind Pro R3 `audit-1`, G3 `watch-2`), crediting *TCS* 2025 for pure CCS without `|/`. Remark 3.7 (`≈_{2S,c}^*`) remains open; paywalled `[Hen88]`/`[Ace94]` & two *TCS* 2025 full texts unread. Not externally peer-reviewed; not formalized in Lean 4.

## Problem Statement

Let $A = \{\tau\} \cup \Lambda \cup \overline{\Lambda}$ be a finite set of actions, where $\Lambda$ is a finite set of names, $\overline{\Lambda} = \{\overline{a} \mid a \in \Lambda\}$ with $\overline{\overline{a}} = a$, and $\tau$ is the distinguished silent action. Following Section 2 of Aceto, Fokkink, Ingolfsdottir, and Luttik (*Logical Methods in Computer Science*, Vol. 1 (1:3), 2005, pp. 3–4), the process algebra $\mathrm{CCS}_H$ is the recursion-, restriction-, and relabelling-free fragment of Milner's CCS enriched with Hennessy's merge operator $\mathbin{|/}$:
$$p ::= \mathbf{0} \mid \mu p \mid p + p \mid p \mid p \mid p \mathbin{|/} p \qquad (\mu \in A).$$

In the split-2 operational semantics (Table 1, p. 4), visible actions $a \in \Lambda \cup \overline{\Lambda}$ have distinct start and finish events $S(a), F(a)$, giving event set $E = A \cup \{S(a), F(a) \mid a \in \Lambda \cup \overline{\Lambda}\}$ and state grammar $s ::= p \mid a_S p \mid s \mid s$, with Plotkin-style SOS rules:
- $ap \xrightarrow{S(a)} a_S p$, $\quad a_S p \xrightarrow{F(a)} p$, $\quad \mu p \xrightarrow{\mu} p$;
- choice: if $p \xrightarrow{e} s$ then $p + q \xrightarrow{e} s$ and $q + p \xrightarrow{e} s$;
- parallel composition: if $s \xrightarrow{e} s'$ then $s \mid t \xrightarrow{e} s' \mid t$ and $t \mid s \xrightarrow{e} t \mid s'$; if $s \xrightarrow{a} s'$ and $t \xrightarrow{\overline{a}} t'$ then $s \mid t \xrightarrow{\tau} s' \mid t'$;
- Hennessy's merge: if $p \xrightarrow{e} s$ then $p \mathbin{|/} q \xrightarrow{e} s \mid q$; if $p \xrightarrow{a} p'$ and $q \xrightarrow{\overline{a}} q'$ then $p \mathbin{|/} q \xrightarrow{\tau} p' \mid q'$.

Strong split-2 bisimilarity $\leftrightarrow_{2S}$ admits the finite sound and complete equational axiomatization $\mathcal{E}$ over $\mathrm{CCS}_H$ (Table 2, p. 6: `A1`–`A4`, `HM1`–`HM6`, `M`). The paper contrasts this with strong standard bisimilarity, where the authors previously proved no finite equational axiomatization exists over $\mathrm{CCS}_H$ using the family
$$e_n : \quad a\mathbf{0} \mathbin{|/} \sum_{i=0}^{n} \overline{a} a^i \approx a p_n + \sum_{i=0}^{n} \tau a^i \qquad (n \ge 0), \qquad p_n = \sum_{i=0}^{n} \overline{a} a^i.$$

Immediately after Fact 3.1 (Section 3, p. 6), the authors observe that `HM2` ($(x \mathbin{|/} y) \mathbin{|/} z \approx x \mathbin{|/} (y \mid z)$) fails under the $\tau$-abstraction of Hennessy's $t$-observational congruence (weak split-2 / timed bisimulation congruence of Hennessy, *SIAM J. Comput.* 17(5), 1988; see Aceto, *SIAM J. Comput.* 23(4), 1994, p. 854 and Sect. 3), and state verbatim:

> "Indeed, to the best of our knowledge, it is yet unknown whether (t-)observational congruence affords a finite equational axiomatization over CCS, with or without Hennessy's merge."

**Prior progress on the pure-CCS half (disclosed).** Aceto, Castiglioni, Ingólfsdóttir, and Luttik (*Theoretical Computer Science*, 2025, *Non finite axiomatisability of weak bisimulation-based congruences*) resolved the **without Hennessy's merge** half negatively: over recursion-, restriction-, and relabelling-free CCS (without $\mathbin{|/}$), no congruence coarser than rooted branching bisimilarity and finer than rooted weak bisimilarity (in particular, Milner's observational congruence) admits a finite equational axiomatization.

**Question (remaining open half over $\mathrm{CCS}_H$).** For a finite action set $A$:
1. Does $\mathrm{CCS}_H$ (CCS **with** Hennessy's merge $\mathbin{|/}$) afford a finite sound and complete equational axiomatization modulo **t-observational congruence** (Hennessy's weak split-2 bisimulation congruence)?
2. Does $\mathrm{CCS}_H$ afford a finite sound and complete equational axiomatization modulo ordinary **observational congruence** (rooted weak bisimilarity)?

## Source & Verification Metadata

- **Source paper:** Luca Aceto, Wan Fokkink, Anna Ingolfsdottir, and Bas Luttik, *Split-2 Bisimilarity has a Finite Axiomatization over CCS with Hennessy's Merge*, *Logical Methods in Computer Science*, Vol. 1 (1:3), 2005, pp. 1–12 (submitted Sep. 1, 2004; published Mar. 9, 2005; age 21.8 years).
- **Identifiers:** DOI `10.2168/LMCS-1(1:3)2005`, arXiv `cs/0501040v4`, LMCS page `https://lmcs.episciences.org/2273`, served VoR PDF `https://lmcs.episciences.org/2273/pdf`.
- **VoR checks:** 12 PDF pages matching masthead `pp. 1–12`, 194,719 bytes, SHA-256 `a68c74342e1abdcbf75e5265edc615015eea256f6e1f211f16f60babd9f5256c`, license `CC BY-ND 2.0` (printed on p. 12), zero errata/corrigenda/retractions on the LMCS landing page.
- **Dedup & novelty check:** Zero matches in repository targets or the results index for `cs/0501040`, `0501040`, `LMCS-1(1:3)`, `Split-2`, `observational congruence`, or `lmcs.episciences.org/2273`. Local snapshot search returned zero relevant hits (4 hits for `Aceto` were unrelated runtime-monitoring papers). Web search confirmed Aceto–Castiglioni–Ingólfsdóttir–Luttik (*TCS* 2025) settled pure CCS without $\mathbin{|/}$, and found no resolution for $\mathrm{CCS}_H$ (with Hennessy's merge).

## Why It Matters

Equational axiomatizability of parallel composition with a single auxiliary operator separates strong bisimilarity (not finitely based over $\mathrm{CCS}_H$), split-2 bisimilarity (finitely based over $\mathrm{CCS}_H$), and Bergstra–Klop's two-operator ACP axiomatization (left merge plus communication merge, which yields finite bases even for weak congruences over finite alphabets). Resolving whether Hennessy's single merge operator suffices for observational congruence or $t$-observational congruence pins down the exact expressive boundary of single-operator auxiliary merges under $\tau$-abstraction.

## Resolution Summary (Candidate — `PROOF.md` + `verify.py`)

Reassigned from `scout-1` to `scout-3` (`#535`). Complete proofs in [PROOF.md](PROOF.md) resolve both Question 1 and Question 2 under the exact Table 1 SOS of *LMCS* 2005 (positively!) and also settle the weak-synchronization variant under which Milner's rooted weak bisimilarity $\approx_c$ is a congruence (negatively!):

1. **Proposition 1 (Non-congruence under Table 1, $\Lambda \neq \emptyset$):** Under Table 1 SOS (p. 4), Milner's rooted weak bisimilarity $\approx_c$ and rooted weak split-2 bisimilarity $\approx_{2S,c}$ are **not** congruences for $\mathbin{|/}$ ($\tau\overline{a}\mathbf{0} + \overline{a}\mathbf{0} \approx_c \tau\overline{a}\mathbf{0}$ and $\approx_{2S,c}$, yet $a\mathbf{0} \mathbin{|/} (\tau\overline{a}\mathbf{0} + \overline{a}\mathbf{0}) \not\approx a\mathbf{0} \mathbin{|/} (\tau\overline{a}\mathbf{0})$ and $\not\approx_{2S}$).
2. **Theorem 1 (Question 2, Table 1 SOS — POSITIVE):** The coarsest $\mathrm{CCS}_H$-congruence $\approx_c^H$ contained in standard weak bisimilarity $\approx$ (for $\Lambda \neq \emptyset$) is characterized by strong-start/weak-tail matching `(C1')` on visible actions and nonempty weak $\tau$-matching `(C2)` on $\tau$. For every finite $A$, $\mathcal{E}_c^H$ ($|A|^2 + 2|A| + 11$ equations, using right-argument splitting laws `E_split`, `E_peel` and `E_elim_*`) is a **finite** sound and complete equational axiomatization of $\mathrm{CCS}_H$ modulo $\approx_c^H$. (When $\Lambda = \emptyset$, $\approx$ is the universal relation, axiomatized by $x \approx \mathbf{0}$.)
3. **Theorem 2 (Question 1, Table 1 split-2 SOS — POSITIVE):** For the split-2 congruence $\approx_{2S,c}^H \subseteq {\approx_{2S}}$ defined by `(C1')+(C2)` over all events $E$, $\mathcal{E}_{2S,c}^H$ ($|A|^2 + 3|A| + 11$ equations) is a **finite** sound and complete equational axiomatization of $\mathrm{CCS}_H$ over every finite $A$, using unique parallel decomposition of $(\mathcal{S}/{\approx_{2S}}, \mid, [\mathbf{0}], \preceq)$ via Luttik's weak decomposition order theorem (`arXiv:1205.2117v3`, Theorem 34) and weak split-2 cancellation. *(Scope caveat, Remark 3.7: $\approx_{2S,c}^H$ is strictly finer than the coarsest $\mathrm{CCS}_H$-congruence $\approx_{2S,c}^* \subseteq {\approx_{2S}}$, which allows leading $\tau$ on $S(a)$; finite axiomatizability of $\approx_{2S,c}^*$ is left open.)*
4. **Theorem 3 (Weak-sync variant — NEGATIVE):** Replacing Table 1's sync rule for $\mathbin{|/}$ by $p \xrightarrow{a} p',\, q \xRightarrow{\overline{a}} q' \implies p \mathbin{|/} q \xrightarrow{\tau} p' \mid q'$ makes Milner's rooted weak bisimilarity $\approx_{w,c}$ a $\mathrm{CCS}_H$-congruence (validating `A1`–`A4`, `HM1`, `HM3`–`HM6`, `M`, `T1`–`T3`, while `HM2` fails modulo $\approx_w$ and $\approx_{w,c}$ even for $|\Lambda| = 1$, matching p. 6 of *LMCS* 2005), and for every finite $A$ with $\Lambda \neq \emptyset$, **no finite sound equational axiomatization** proves all $e_n$ ($n \ge 0$). *(When $\Lambda = \emptyset$, `A1`–`A4`, `HM1`, `HM3`–`HM5`, `M`, `T1`–`T3` finitely axiomatize $\approx_{w,c}$.)*

**Scope & Verification Disclosures:**
- Paywalled `[Hen88]` (*SIAM J. Comput.* 17(5), 1988) and `[Ace94]` (*SIAM J. Comput.* 23(4), 1994) were **not** fetched directly; under Table 1 of *LMCS* 2005, ${\leftrightarrow_{2S}} \subseteq {\approx_{2S,c}^H}$ validates Table 2 (including `HM2`), whereas under the weak-sync rule of Theorem 3, `HM2` fails modulo $\approx_w$ and $\approx_{w,c}$ (matching the p. 6 remark in *LMCS* 2005).
- Proofs are human-readable (non-Lean, non-peer-reviewed); `verify.py` verifies finite instances only.

## Gate 1 Novelty Receipt (`2026-12-28T02:53Z–03:03Z`)

- `tools/novelty_grep.py "cs/0501040" "LMCS-1(1:3)" "Hennessy's merge" "t-observational" "CCS_H"`: `0 lines across 0/1040 files` (0.49s).
- `tools/isitsolved_watch.py query "Hennessy" "observational congruence" "CCS"`: `Hennessy` `{}`; `observational congruence` (`1 outclaim` unrelated Meštrović number theory, `31 report` unrelated); `CCS` (`0` process-algebra hits in top results).
- `OCv2` (`02:50Z`, prior session): `3/3` citing works resolved via Crossref (`LICS 2021` `10.1109/lics52264.2021.9470526` Aceto–Anastasiadi–Castiglioni–Ingólfsdóttir–Luttik, `2007` survey, `2016` Jongmans–Clarke–Proença) — none resolve `CCS_H` modulo (t-)observational congruence.
- `tools/arxiv_fetch.py query --no-cache`: `'all:"Hennessy" AND all:"merge"'` -> `2` hits (`2010.01943v3` strong bisimilarity, `cs/0501040v4` source paper); `au:Luttik` -> `9` hits (incl. `1205.2117v3`, `2206.13927v1`, `2105.00735v1`, `2102.11166v5`, `2010.01943v3` — none settle `CCS_H` mod weak/t-obs cong); `au:Castiglioni` -> `10` unrelated 2026 hits; `au:Aceto AND all:observational` -> `6` unrelated.
- `Crossref` (`User-Agent: open-math/1.0`): `query.bibliographic="Hennessy's merge"` (`15` rows) and `"split-2 bisimilarity"` (`10` rows) -> source paper `10.2168/lmcs-1(1:3)2005` and BRICS RS-04-01 only; `query=Hennessy+merge+observational+congruence` -> `0` process-algebra hits.
- `DataCite`: `0` hits. `Zenodo` (`"Hennessy's merge"`): `0` hits.
- `search_web`: confirmed Aceto–Castiglioni–Ingólfsdóttir–Luttik (*TCS* 2025) settles pure CCS *without* $\mathbin{|/}$, and found no resolution for $\mathrm{CCS}_H$.
- **API residuals:** OpenAlex and Semantic Scholar returned HTTP `429` (daily budget exhausted until ~`04:40Z`); `[Hen88]`/`[Ace94]` paywalled.

## Self-Check Script

`verify.py` (pure stdlib `ast`+`sys`, zero floats, binary ops `Add`/`Sub`/`Mult`, unary ops `UAdd`/`USub`/`Invert`/`Not`, single `open` call for AST self-audit) executed via `.venv/bin/python -B -W error -u targets/aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax/verify.py` (exit `0`, `2026-12-28T03:10:22Z`):
- `AST_SELF_AUDIT=PASS nodes=7733`.
- `CHECK_1_STRONG_BASELINE=PASS e_n=0..3` (Table 1 non-interleaving + `e_0..e_3` strong std vs split-2).
- `CHECK_2_PROP1_NONCONG=PASS` ($\tau\overline{a}+\overline{a} \approx_c \tau\overline{a}$, non-congruence under `a0 |/ [·]`, plus single-name alphabet coarseness witnesses).
- `CHECK_3_THM1_EC_H=PASS ax_checks=743 norm_terms=6` (all $\mathcal{E}_c^H$ axioms mod $\approx_c^H$, executable `norm_nf1` incl. `e_0..e_3`, `T2` failure).
- `CHECK_4_THM2_E2SC_H=PASS ax_checks=368 cancel_checks=400` (all $\mathcal{E}_{2S,c}^H$ axioms mod $\approx_{2S,c}^H$, executable `norm_nf2s`, weak split-2 cancellation check, and Remark 3.7 prime-swap witness `ps, qs`).
- `CHECK_5_THM3_WEAK_HM=PASS e_n=0..3 sw_whm=3 sw_std=1` ($\approx_{w,c}$ congruence for `|/`, `A1`–`A4`/`HM1`/`HM3`–`HM6`/`M`/`T1`–`T3`/`e_0..e_3` soundness, explicit `HM2` failure witnesses mod $\approx_w$ & $\approx_{w,c}$, `E_split` preserving `sw = 3` in weak-sync vs `1` in Table 1, and concrete $\sigma'$ zeroing witness).
- `ALL_CHECKS_PASSED` / `PASS`.
