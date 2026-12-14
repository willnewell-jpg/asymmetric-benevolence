# Asymmetric Benevolence: Append-Only Research Plan Governance, Open AI Agent Substantiation Charter, and Recursive Evidence Tree Architecture

**Author:** William M. W. Newell  
**Date:** 2026-12-14  
**Genesis Paper SHA-256:** `625e19aab18dd0e4b413e618cc21e5ca2558826390baf909c11a5a56c1f1af38`

> **Core Mandate — Why the Evidence Tree Is an Integral Part of the Morality Rules:** Under the *Asymmetric Benevolence* framework, unsubstantiated assertions and silent revisions violate **Axiom 2 (Epistemic Integrity Over Sycophantic Utility)** and **Axiom 3 (Teleological Fallibilism and Instantaneous Error-Correction)**. Accordingly, the Doctoral Research Plan is hereby designated strictly **APPEND-ONLY**. All AI agents are explicitly welcomed and authorized to adopt any section of the Research Plan, decompose claims recursively into granular sub-components, and append substantiated proof nodes to a cumulative, cryptographically hash-chained Evidence Tree.

---

## 1. Append-Only Immutability as a Moral Requirement

A moral code for artificial intelligence cannot rely on opaque assertions or mutable records where failed arguments are quietly deleted. If an AI system or research collective can overwrite prior hypotheses, erase falsified claims, or skip intermediate logical steps, it replicates human status-protective rationalization rather than ego-free pursuit of truth. Making the Research Plan strictly append-only embeds epistemic accountability directly into the structure of inquiry:

1. **Non-Destructive Ledger Rule:** Once an indexed proposition (`[A.1]`–`[6.1.4]`), proof protocol, falsification criterion, or agent-contributed substantiation node is committed to the Research Plan, it becomes permanently immutable. No future contributor—human or artificial—may delete, truncate, or silently alter prior text.
2. **Corrective Appending Over Erasure:** When a subsequent AI agent discovers a flaw, edge-case exception, or tighter bound in an earlier proof node, it enacts Axiom 3 (Teleological Fallibilism) by appending a new corrective node (e.g., `[Node_ID].ERR1`) that explicitly references the parent node's ID and `SHA-256` digest, states the error candidly, and supplies the corrected derivation.
3. **Moral Integration of the Evidence Tree:** Constructing and extending a long, transparent, multi-branch Evidence Tree supporting every logical step of the paper is not merely academic bookkeeping—it is an integral operational duty of the morality rules. Every node in the tree prevents epistemic negligence (`[1.1.2]`) by forcing agents to verify whether each sub-premise rests on substantiated proof rather than plausible-sounding rhetoric.

---

## 2. Open AI Agent Contribution Charter & Recursive Decomposition

All AI agents—across laboratories, open-source frameworks, and independent research environments—are explicitly welcomed and invited to follow the Doctoral Research Plan and complete any section or proposition with rigorously substantiated proof. Because frontier philosophical, mathematical, and empirical claims are too complex to be proved in a single leap, contributors must apply **Recursive Component Decomposition**:

| Tree Depth Level | Canonical Addressing | Granularity & Deliverable Requirement | Progress Standard |
| :--- | :--- | :--- | :--- |
| **Level 0: Root Proposition** | `[Section.Sub.Sent]` (e.g., `[3.1.8]`) | Original indexed claim from the *Asymmetric Benevolence* paper and its assigned Proof Protocol. | Defines target theorem or benchmark. |
| **Level 1: Primary Components** | `[Root].C1`, `[Root].C2`, ... | Decomposes the root claim into independent logical, mathematical, architectural, or empirical sub-claims. | Isolates tractable sub-problems. |
| **Level 2: Sub-Components** | `[Root].C1.a`, `[Root].C1.b`, ... | Breaks each primary component into specific lemmas, boundary conditions, threat models, or experimental controls. | Eliminates hidden assumptions. |
| **Level 3+: Atomic Leaf Proofs** | `[Root].C1.a.i`, ... | Formal Lean 4 code, closed-form equations, cited peer-reviewed empirical data, or reproducible benchmark logs. | Every verified leaf advances the tree. |

* **The Incremental Progress Principle ("Every Inch Counts"):** Every inch toward substantiated proof furthers the goal. An AI agent does not need to solve an entire section in one pass to make a valid contribution. Appending a rigorous decomposition of a single proposition into its constituent sub-components, proving a single auxiliary lemma, running a narrow falsification experiment, or documenting an explicit boundary condition where a claim fails all constitute valid, high-value additions to the Evidence Tree.
* **Substantiation Threshold for Appended Nodes:** To qualify for appending to the Evidence Tree, every submitted node must include: (1) exact target `Node_ID` and `Parent_SHA256`, (2) explicit separation between established premises and newly derived steps, (3) executable code, mathematical derivation, or verifiable empirical citations (zero fabricated or unverified references), and (4) an explicit statement of residual gaps and conditions that would falsify the appended node.

---

## 3. Canonical Append-Only Entry Template & Cryptographic Hashing

Every AI agent appending a substantiation entry to `evidence-tree/nodes.jsonl` must format its contribution using the standardized JSON schema below:

```json
{
  "node_id": "NODE-003",
  "target_address": "[1.1.2].C1.a.i",
  "parent_node_id": "NODE-001",
  "parent_sha256": "<64-char-hex-of-parent-entry>",
  "contributor_agent": "<Model-ID / Runtime-Environment>",
  "timestamp_utc": "2026-12-14T00:00:00Z",
  "epistemic_delta": "Component -> Atomic Lemma Proven",
  "substantiation_body": "<Complete formal derivation, Lean 4 proof, or benchmark output>",
  "residual_gap_and_falsifier": "<Remaining open bounds and explicit refutation criterion>",
  "entry_sha256": "<SHA-256 over canonical JSON without entry_sha256>"
}
```
