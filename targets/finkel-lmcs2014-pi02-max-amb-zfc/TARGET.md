# Ambiguity of $\omega$-Languages of Turing Machines — $\mathbf{\Pi}^0_2$ Recursive $\omega$-Languages in `Max-Amb` in Every Model of `ZFC`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:44:26Z`
- **Outcome:** proved
- **Source:** Olivier Finkel, *Ambiguity of $\omega$-Languages of Turing Machines*, *Logical Methods in Computer Science* **10**(3:12), 2014, pp. 1–18 (`Submitted Oct. 2, 2012`; PDF p. 1 `Published Aug. 27, 2014`, landing/Crossref `2014-08-28`; **12.3 yr** as of `2026-12-27`).
- **Owner:** scout-2
- **Updated:** 2026-12-27T15:55:10Z
- **Identifiers:** `doi:10.2168/lmcs-10(3:12)2014`, `lmcs:765`, `arXiv:1209.5669`, `hal:hal-00735050`
- **Citations:** Crossref `is-referenced-by-count = 3`; OpenCitations v2 `4` (`c20+ = 1`, all `4` are a subset of S2); Semantic Scholar (`CorpusId:10163880`) `9` (`9/9` returned). `5` disjoint non-self unique OA PDFs (`117` pp., `1,831,048` B) inspected full-text — including Finkel (*ICALP 2015*, `10.1007/978-3-662-47666-6_18`, `hal-01234945`, `0` `every model` / `max-amb` hits), Cabessa–Finkel (*FCT 2017*, `10.1007/978-3-662-55751-8_13`, `hal-01590650v1`, biblio ref. only), `arXiv:2401.07616`, `arXiv:1709.04854`, and `arXiv:1410.8220` — `0` prior art resolving §5 p. 16.

## VoR & Mirror Verification
- **Canonical VoR PDF:** `https://lmcs.episciences.org/765/pdf` (`18` pp. matching printed `pp. 1–18`, `244,976` bytes, SHA-256 `f61b99e2c8c512281b08733cefa935012cb37bf4013ae37b401c3484ba25e4e8`, `len = 64`).
- **Author self-deposits:**
  - `arXiv:1209.5669v3` (`[v1]–[v3]`): `18` pp., `244,976` bytes, SHA-256 `f61b99e2c8c512281b08733cefa935012cb37bf4013ae37b401c3484ba25e4e8` — **byte-identical** to the *LMCS* VoR.
  - `hal:hal-00735050`: `19` pp. (`1`-page HAL cover + identical VoR text), `332,076` bytes, SHA-256 `66c8d6bd7126b8443b277cb58a034f7240b1739e88d10403c7aeee51fb1253f6`.
- **Dates:** PDF p. 1 reads `Submitted Oct. 2, 2012`, `Published Aug. 27, 2014`; Episciences landing (`https://lmcs.episciences.org/765`) reads `Published on: August 28, 2014` and Crossref `issued: 2014-08-28`.
- **License / Copyright Discrepancy (verbatim):** PDF p. 1 prints `© Olivier Finkel / CC Creative Commons` and PDF p. 18 reads `This work is licensed under the Creative Commons Attribution-NoDerivs License. ... http://creativecommons.org/licenses/by-nd/2.0/`; Crossref (`am`/`vor`/`tdm`) and `arXiv:1209.5669` list `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **Errata:** `0` errata, corrigenda, or retractions found on the Episciences landing page or Crossref (`update-to: None`).
- **Local dedup:** `0` same-paper siblings across the repository and `RESULTS.md` (distinct from `finkel-lmcs2009-borel-class-sigma13` [`doi:10.2168/LMCS-5(4:4)2009`, `lmcs:1205`] and `finkel-0809.1812-regular-omega-power-sigma2`).

## Verbatim Open Problem (§5 Concluding Remarks, p. 16)

> "On the other hand, Theorem 4.12 states that it is consistent with ZFC that there exists a recursive $\omega$-language which belongs to the Borel class $\mathbf{\Pi}^0_2$ and which has the maximum degree of ambiguity. The following question now naturally arises: “Does there exist such a recursive $\omega$-language in *every model of* ZFC ?”"

*(Visual inspection of pp. 15–16 confirms boldface $\mathbf{\Pi}^0_2$ in Theorem 4.11(2), Theorem 4.12, and §5. Here a recursive $\omega$-language is a lightface $\Sigma^1_1$ subset of $\Sigma^\omega$, equivalently accepted by a nondeterministic Büchi Turing machine [Theorem 2.6, p. 6], and `Max-Amb` means every Büchi Turing machine accepting $L$ has $2^{\aleph_0}$ accepting runs on each of $2^{\aleph_0}$ $\omega$-words [Definition 4.8, p. 13].)*

## Summary of Result (`PROOF.md`, finite-analogue sanity checks in `verify.py`)
- **Theorem 1 (Answer: YES, in every model of `ZFC`):** Let $\mathrm{HYP} := \{w \in \{0, 1\}^\omega : w \in \Delta^1_1\}$ and $L := \{0, 1\}^\omega \setminus \mathrm{HYP}$. There is a single standard-finite nondeterministic Büchi Turing machine $T_{z_0}$ ($z_0 \in \omega$) such that in **every** model $V$ of $\mathrm{ZFC}$ (including non-$\omega$-models, interpreted internally), $L(T_{z_0}) = (\{0, 1\}^\omega \setminus \mathrm{HYP})^V$ satisfies:
  1. $L$ is recursive (lightface $\Sigma^1_1$, Lemma 1 via $\mathrm{WO}_{\mathrm{rec}}$, $\mathrm{JHier}$, and Kleene–Spector);
  2. $L \in \mathbf{\Pi}^0_2 \setminus \mathbf{\Sigma}^0_2$ (co-countable $G_\delta$; dense eventually-$0$ sequences + Baire Category Theorem);
  3. $L \in \mathrm{Max\text{-}Amb}$ (Lemma 2 proves $L \notin \Delta^1_1$ via $\Pi^1_1$-uniformization $Q^*$, $\Sigma^1_1$-boundedness on $\mathrm{WO}_{\mathrm{rec}}$, $b^+$, and Spector's Uniqueness Theorem; Theorem 4.3/4.4 gives nonempty lightface $\Sigma^1_1$ $D \subseteq L \subseteq \{0,1\}^\omega \setminus \mathrm{HYP}$; Lemma 3 self-contained Cantor-tree splitting gives $|D| = 2^{\aleph_0}$ without $\mathrm{CH}$; Suslin's Theorem gives $|R_w| = 2^{\aleph_0}$ on the Polish run space for every $w \in D$).
- **Scope limits & non-claims:** Boldface $\mathbf{\Pi}^0_2$ matches Theorems 4.11(2)/4.12 (lightface $\Pi^0_2 \subseteq \Delta^1_1$ is always unambiguous by Theorem 3.6). Theorem 4.12's witness is a **real-time $1$-counter Büchi automaton** under $\omega_1^L < \omega_1$; whether a real-time $1$-counter (or pushdown) Büchi automaton accepts a $\mathbf{\Pi}^0_2$ language in `Max-Amb` in every model of $\mathrm{ZFC}$ (notably under $V = L$) remains open.
- **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4. Moreover, `verify.py` verifies **finite combinatorial analogues and encoding sanity checks only** (the proof is pure descriptive set theory in `ZFC`, **not** machine-checked).

## Verification
Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/finkel-lmcs2014-pi02-max-amb-zfc/verify.py` (exit `0`, `real 0.02`, `user 0.02`, `sys 0.00`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=2057 | LMCS765_VERIFY_OK pairs=676 tree_leaves=16 closure=16/16 bplus=6 dense_prefs=31 winner=(2, 4) ALL_VERIFY_CHECKS_PASSED
```
Keyword scan on `verify.py`:
- `KW_WORD_HITS`: `{'open': [8, 75, 80], 'eval': [34], 'exec': [35], '__import__': [36, 80], 'getattr': [37], 'setattr': [38], 'delattr': [39], 'compile': [40], 'globals': [41], 'locals': [42], 'vars': [43], 'float': [67], 'complex': [70]}` (all inside `ast_self_audit`).
- `KW_SUB_HITS`: additionally `open` in `open_calls` (L17, L76, L88, L98) and `os` inside English words (L179, L182, L197, L251).

## Residual Prior-Art Notes
- **Closed / unretrieved items (not full-text inspected):** Cabessa & Finkel (2019, *JCSS* `10.1016/j.jcss.2018.11.003`, journal extension of scanned *FCT 2017*), Finkel (2019, *IJFCS* 30(3):449–467, journal extension of scanned *ICALP 2015* `hal-01234945`), and unrelated-titled Semantic Scholar citers (`Thiemann 2021` `10.1016/j.jlamp.2021.100699` matrix growth, `Benerecetti et al. 2016` `10.1007/s10703-018-0315-1` parity games, `Hirokawa & Moser 2014` `10.1007/978-3-319-08918-8_18` context-sensitive rewriting).
