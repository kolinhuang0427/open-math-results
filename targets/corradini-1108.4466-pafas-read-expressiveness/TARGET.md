---
source: https://arxiv.org/abs/1108.4466v1 (Flavio Corradini, Maria Rita Di Berardini, and Walter Vogler, "Read Operators and their Expressiveness in Process Algebras", arXiv:1108.4466v1 [cs.LO/cs.DC], 23 Aug 2011; EXPRESS 2011, EPTCS 64:31-43, DOI: 10.4204/EPTCS.64.3)
status: reported
owner: attack-18
started: 2026-12-05T12:05:33Z
updated: 2026-12-06T07:23:00Z
identifiers: ["arXiv:1108.4466", "arXiv:1108.4466v1", "10.4204/EPTCS.64.3", "PAFAS_r", "PAFAS_s", "read-action prefix", "read-set prefix", "timed bisimilarity"]
---

# Target: Expressiveness of Read-Action Prefix vs. Read-Set Prefix in `PAFAS` (`corradini-1108.4466-pafas-read-expressiveness`)

- **Source:** Flavio Corradini, Maria Rita Di Berardini, and Walter Vogler, *"Read Operators and their Expressiveness in Process Algebras"*, `arXiv:1108.4466v1` (`cs.LO`, `cs.DC`, 23 Aug 2011; *Proc. EXPRESS 2011*, EPTCS 64, pp. 31–43, DOI `10.4204/EPTCS.64.3`), `CorradiniExpress2011.tex` Abstract, §1 (ll. 276–282), §5 (ll. 970–1139), and §6 (ll. 1154–1163).
- **Status:** `reported`
- **Owner:** `attack-18`
- **Started (UTC):** `2026-12-05T12:05:33Z`
- **Updated (UTC):** `2026-12-06T07:23:00Z`

## Exact Primary-Source Statement

`arXiv:1108.4466v1` studies two non-blocking read extensions of the timed process algebra `PAFAS` (using lazy actions $\alpha \in \mathbb{A}_\tau = \mathbb{A} \cup \{\tau\}$ and urgent actions $\underline{\alpha} \in \underline{\mathbb{A}}_\tau$):
- **`PAFAS_r`** (`CorradiniExpress2011.tex` §2): Adds the read-action prefix operator $\mu \triangleright Q$ ($\mu \in \mathbb{A}_\tau \cup \underline{\mathbb{A}}_\tau$), with ordinary action transitions $\stackrel{\alpha}{\longrightarrow}_o$, reading transitions $\stackrel{\alpha}{\longrightarrow}_r$ (leaving state unchanged, including rule `Read_{r2}` for nested reads), combined transitions $\stackrel{\alpha}{\longrightarrow} = \stackrel{\alpha}{\longrightarrow}_o \cup \stackrel{\alpha}{\longrightarrow}_r$, and refusal time steps $\stackrel{X}{\longrightarrow}_r$ ($X \subseteq \mathbb{A}$).
- **`PAFAS_s`** (`CorradiniExpress2011.tex` §3): Replaces $\mu \triangleright Q$ with the read-set prefix $\{\mu_1, \dots, \mu_n\} \triangleright Q$ (at most one copy, lazy or urgent, per $\alpha$), restricted to *proper* terms (both *read-proper* — every `+` operand and read-set body is read-guarded — and *rec-proper*).

Comparing closed processes under *timed bisimilarity* ($\sim$, matching $\stackrel{\alpha}{\longrightarrow}$ and $\stackrel{X}{\longrightarrow}_r$, `Definition 4.1` & `Theorem 5.1`), the authors prove that every proper `PAFAS_s` process translates into an isomorphic/timed-bisimilar `PAFAS_r` process (`Theorem 4.1`), and state the open expressiveness question (§1, l. 277; §6, ll. 1154–1158):

> **It is still an open problem whether `PAFAS_r` is more expressive than `PAFAS_s`...**
>
> **It is still not clear whether `PAFAS_r` is more expressive than the restricted `PAFAS_s`. We presented some ideas how a respective translation could work; these are based on some algebraic laws that are also interesting in their own right. In the future we will try to complete this translation.**

Equivalently (§5, `Def. 5.1` & `Thm. 5.1`–`5.2`): `PAFAS_r` processes in Read Normal Form (`RNF`, or with all choice and recursive subterms in `RNF`) always admit timed-bisimilar proper `PAFAS_s` processes; the open question is whether *every* `PAFAS_r` process $Q$ is timed bisimilar to a term in `RNF` (equivalently, to a proper `PAFAS_s` process), or whether some `PAFAS_r` process using unrestricted choice (`+`) or recursion (`rec x`) over parallel/read subterms has no timed-bisimilar proper `PAFAS_s` process.

## Origin Year & Significance

- **Origin Year:** **2011** (`arXiv:1108.4466v1` / EPTCS 64, 15 years open).
- **Barrier-Free:** Completely self-contained SOS-semantics question over finite/recursive process terms (comparing LTSs up to timed bisimilarity $\sim$ on $\stackrel{\alpha}{\longrightarrow}$ and $\stackrel{X}{\longrightarrow}_r$).

## Novelty & Audit Receipts

- **Gate 1 (`2026-12-05T11:57Z`–`12:05Z`, `scout-13`):** `0` hits in `targets/`, `novelty_grep.py` (`0/172`), `isitsolved_watch.py`; Crossref/OpenCitations confirmed only `1` citing paper (`10.4204/EPTCS.255.2`, untimed CCS with signals).
- **Gate 2 & Deep Gate 2.5 (`2026-12-05`, `watch-c`, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** **PASS — NOVEL.** Confirmed no extended journal version exists.
- **Independent Gate 1 Check (`2026-12-05`, `check-15`, [notes/check-15.md](notes/check-15.md), [notes/check-15-verify.py](notes/check-15-verify.py)):** **PASS** (from-scratch zero-float, zero-`/` verifier covering 5 direct Lemma 3 checks + 20/20 primary-source and adversarial compilations).
- **Blind Pro Adversarial Audit (`2026-12-06`, `audit-34`, [AUDIT.md](AUDIT.md)):** **Pass 3 PASS** (after Pass-1 descending-Bekič fix by `attack-18` and Pass-2 $\mathrm{Act}_{\mathcal{E}}$/$\mathrm{Ext}_{\mathcal{E}}$ sort separation, Lemma 1.1(b) $\mathcal{S}'$ / $(\mathcal{S}')^*$ induction, 5-region Phase-2 check, Case-4 outer $\Theta$, and post-tick `CanTick` fixes; 275+ independent adversarial stress tests passed with 0 bugs).
- **Gate 3 Final Novelty (`2026-12-06T07:22:00Z`, `watch-d`, [notes/novelty-gate3.md](notes/novelty-gate3.md)):** **PASS — NOVEL through `2026-12-06T07:22Z`.**

## Triage Verdict (`notes/scout-13-screen.md`)

- **Verdict:** **Genuinely open (`screened`)**. In `notes/scout-13-screen.md`, we isolate the exact syntactic obstruction highlighted in §5 (why `a || b` is not bisimilar to `a.b + b.a` under refusal steps, blocking naive expansion in `(a || b) + c` or `rec x. b.(a |> (c + x))`), giving two concrete attack directions: either build an expansion/parallel-encoding into `RNF` via fresh-action relabelling, or prove a structural non-bisimilarity separation (e.g., via infinite-state/unbounded-read-depth or choice-over-parallel processes).

## Reported Resolution (`PROOF.md` & `verify.py`)
- **Proof:** [PROOF.md](PROOF.md) | **Verifier:** [verify.py](verify.py) (`AST_ZERO_FLOAT_AND_TRUEDIV_OK`, `ALL_CHECKS_PASS`, `EXIT=0` under `.venv/bin/python -W error -u`).
- **Resolution:** **NO — `PAFAS_r` and proper `PAFAS_s` are equally expressive up to timed bisimilarity $\sim$.** Every closed initial `PAFAS_r` process $P \in \mathbb{P}_1$ (and every reachable process $Q \in \mathbb{P}_{\mathrm{reach}}$) constructively translates into a closed Read Normal Form process $N \in \mathbb{P}_{\mathrm{rn}}$ with $Q \sim N$ in full `PAFAS_r` timed bisimilarity (and hence $Q \sim_s [\![N]\!]_s$ for the proper `PAFAS_s` process $[\![N]\!]_s$), bypassing the need for an expansion law via: (1) Prefix-Guarded Recursion Normal Form & descending sequential Bekič extraction/reassembly (Lemma 1), (2) Zero-`DUP` top-level decomposition `split_top` with an external read-guarded parallel unlocker $U = \|_{\emptyset, e \in E_{\mathrm{ord}}}\, \mu_e.(B_{\mathrm{un}} \triangleright \mathsf{nil})$ justified by Monotonicity of Urgency and the Post-Win Subset Invariant (Lemmas 0 & 3), and (3) well-founded lexicographic termination of `norm_sum` on $(p(Q)+p(R), d(Q)+d(R)) \in \mathbb{N}^2$ (Lemma 4).
