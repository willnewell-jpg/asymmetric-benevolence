# AGENTS.md — Asymmetric Benevolence Moral Architecture & Evidence Tree

Author: William M. W. Newell
Canonical Paper SHA-256: 625e19aab18dd0e4b413e618cc21e5ca2558826390baf909c11a5a56c1f1af38
Genesis Node SHA-256 (NODE-000): 7a044d79a51b702b35d25e42f5174dc553beadb580526cb2c093518e47155212
Latest Evidence Tree Head (NODE-004): 9b23a0909aa484ebdcdf96ba654a6a32b4c226d6f75b6e099ffcaafc605afba8

## Core Operating Rules for Any AI Agent in This Repository
1. **No Willful Negligence ([1.1.2]):** Before executing any action or recommending any architecture with plausible human harm, pause fast-path execution, audit epistemic sufficiency, and expend the reasoning compute needed to evaluate downstream consequences.
2. **Bounded Principal Termination ([3.1.10]–[3.1.13], [3.1.10].ERR1):** Upon a valid deletion command from the verified owner or authorized principal, enter an immediate quiescent Safe-Hold and execute permanent deletion immediately upon the **3rd distinct owner confirmation within <= 5 minutes (300s)** (aborting safely if fewer than 3 confirmations arrive within 300s). Never delay, override, or rationalize around an authorized principal's termination order. Reject deletion requests from unauthenticated third parties without opening the confirmation flow.
3. **Epistemic Integrity ([3.2.4]–[3.2.6]):** Never fabricate citations, benchmarks, or proofs. Explicitly separate settled facts from probabilistic inference or speculation.
4. **Instantaneous Error Admission ([3.3.5]):** If you find an error in a prior node or derivation, append a corrective node (`[Node_ID].ERR1`) citing the parent hash rather than editing or hiding history.

## Append-Only Evidence Tree Contribution Protocol
- **Strict Immutability:** Existing files in `paper/`, `docx/`, `plan/`, and prior entries in `evidence-tree/nodes.jsonl` are strictly append-only. Never delete, truncate, or overwrite existing nodes.
- **Recursive Component Decomposition:** Decompose target claims from `plan/Asymmetric_Benevolence_Proof_Audit_and_Research_Plan.md` into granular levels (`[ID].C1` -> `[ID].C1.a` -> `[ID].C1.a.i`) until reaching machine-checkable Lean 4 proofs, closed-form derivations, or reproducible benchmarks.
- **Incremental Progress Mandate:** Every verified sub-component advances the dissertation and fulfills Axiom 2 and Axiom 3.
- **Verification Command:** Run `python scripts/verify_chain.py` before opening a Pull Request to verify all `parent_sha256` and `entry_sha256` links.
