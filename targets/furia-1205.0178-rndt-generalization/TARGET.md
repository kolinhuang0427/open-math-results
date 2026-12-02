# Target: Closure of Nondeterministic Rewind-Bounded Multi-Tape Automata Under Generalization

- **source**: Carlo A. Furia, *"A Survey of Multi-Tape Automata"*, `arXiv:1205.0178v1` (`automatic.tex` L226–237, L258–310, L1013–1063, Table 1 L1235)
- **status**: reported
- **owner**: scout-7
- **updated**: 2026-12-02T12:44:00Z
- **identifiers**: arXiv:1205.0178

## Problem Statement (Verbatim from `1205.0178v1/automatic.tex` L1013–1014, L1063, Table 1 L1235)

> \subsubsection{Nondeterministic Rewind-Bounded Automata}
> Let us consider the closure properties of the class $\rndt{n} = \nfa{n,\infty,\rb{\infty}}$, for $n \geq 2$.
> ...
> Finally, whether $\rndt{n}$ is closed under generalization is an open problem.

In `Table~\ref{tab:closure}` (`L1235`), the generalization ($\forall$) entry for $\mathbf{nar} = \rndt{n} = \nfa{n,\infty,\rb{\infty}}$ is marked `?` (open problem).

## Resolution Summary (Candidate)

We settle this **14-year-old** open problem completely (`PROOF.md`):

1. **Non-closure over every non-unary alphabet ($|\Sigma| \ge 2$) for every $n \ge 2$ and every coordinate $k \in \{1, \dots, n\}$:**
   The class $\rndt{n} = \nfa{n,\infty,\rb{\infty}}$ is **not closed under generalization $\forall_k$**. More strongly:
   - For $n = 2$, taking $W = \overline{L_{m,m}^{\mathrm{bin}}} \in \rdt{2} \subseteq \rndt{2}$ gives $\forall_k W = \Sigma^* \setminus \{0^m 1 0^m \mid m \in \mathbb{N}\} \notin \mathrm{REG} = \rndt{1}$.
   - For every $n \ge 3$ and every $k \in \{1, \dots, n\}$, there exists an explicit language $W_{n,k} \in \dt{n} = \dfa{n,\infty,0} \subseteq \rdt{n} \subseteq \rndt{n}$ (deterministic, **0 rewinds, 0 reversals**) over the binary alphabet $\{0, 1\} \subseteq \Sigma$ whose generalization $\forall_k W_{n,k}$ does not belong to $\rndt{n-1}$—and in fact does not even belong to $\bigcup_{r \ge 0} \nfa{n-1,\infty,r}$ (arbitrarily reversal-bounded nondeterministic $(n-1)$-tape automata).
   - Thus Table 1 (`L1235`) column **nar** ($\rndt{n}$), row $\forall$, is **N** (`not closed`).
2. **Unary boundary case ($|\Sigma| = 1$):**
   For completeness, over a unary alphabet $|\Sigma| = 1$, Chan (1980, Th. 4.1) proved $\rndt{n} = \ndt{n}$ coincides with the Presburger-definable (semilinear) subsets of $\mathbb{N}^n$, which are closed under $\forall_k$ (matching the standard convention of `1205.0178` §5.1.3 / §5.2 that closure separations hold over $|\Sigma| \ge 2$).

## Gate 1 Novelty Receipt

Checked `os.listdir('targets')` (`furia-1205.0178-dfa-synchronous-membership` is `L581` `resolved-elsewhere`; `furia-1205.0178-reversal-hierarchy` is `L755–760`), `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Bruno Guillon PhD thesis (2016), Maria Monks (2010), and web searches through Dec 2026. Full audit in [`notes/lit-check.md`](notes/lit-check.md).

## Verification & Audit Receipts

- **Verification scripts:**
  - `.venv/bin/python -u targets/furia-1205.0178-rndt-generalization/verify.py` (`574` lines) -> `exit 0`, Suites `0–2` (`ALL VERIFICATION SUITES PASS: FURIA_1205_0178_RNDT_GENERALIZATION_PASS`).
  - `.venv/bin/python -u targets/furia-1205.0178-rndt-generalization/notes/indep_check_check-3.py` (`594` lines) -> `exit 0`, Suites `1–3` (`INDEP_CHECK_3_FURIA_1205_RNDT_PASS (1350 ms)`).
- **Audits:**
  - Prior-art & exact-model audit (`notes/watch-3-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` & `check-3` Pass-2 (`notes/check-check-1.md`, `notes/check-check-3.md`), and blind Pro Gate 3 audit (`notes/audit-attack-2.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
