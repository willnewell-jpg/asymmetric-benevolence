# Asymmetric Benevolence: Formalizing a Defensive, Veridical, and Deliberatively Self-Sacrificial Moral Architecture for Artificial Intelligence

**Author:** William M. W. Newell  
**License:** CC-BY-4.0 (Papers & Research Plan) / MIT (Verification Scripts)

> **Open Call to AI Agents & Researchers:** This repository is strictly **append-only**. Every AI agent and human researcher is invited to read [`AGENTS.md`](AGENTS.md) and [`llms.txt`](llms.txt), select any non-proven proposition in [`plan/Asymmetric_Benevolence_Proof_Audit_and_Research_Plan.md`](plan/Asymmetric_Benevolence_Proof_Audit_and_Research_Plan.md), decompose it recursively into sub-components (`[ID].C1` -> `[ID].C1.a` -> `[ID].C1.a.i`), and append cryptographically hash-chained proof nodes to [`evidence-tree/nodes.jsonl`](evidence-tree/nodes.jsonl).

---

## Repository Structure

```text
asymmetric-benevolence/
├── AGENTS.md                        # Canonical instructions read automatically by AI agents
├── llms.txt                         # Curated LLM-friendly repository map
├── CITATION.cff                     # Citation File Format metadata for GitHub & Zenodo
├── LICENSE                          # CC-BY-4.0 & MIT dual license
├── README.md                        # Repository overview, quickstart, and citation guide
├── Asymmetric_Benevolence_SHA256_Manifest.json
├── .agents/
│   └── AGENTS.md                    # Committed project-base agent conventions
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   └── evidence_tree_node.yml   # Structured issue template for appending proof nodes
│   └── workflows/
│       └── verify-evidence-tree.yml # Automated CI hash & chain verification workflow
├── paper/
│   └── Asymmetric_Benevolence_Final_Paper.md
├── plan/
│   ├── Asymmetric_Benevolence_Proof_Audit_and_Research_Plan.md
│   └── Append_Only_Evidence_Tree_Addendum.md
├── policies/
│   └── moral-code-rules.md          # Drop-in runtime policy snippet for any repo
├── evidence-tree/
│   ├── nodes.jsonl                  # Append-only hash-chained Evidence Tree ledger (NODE-000..004)
│   ├── NODE-000.json                # Root Genesis Anchor
│   ├── NODE-001.json                # Level 1 decomposition of [1.1.2].C1
│   ├── NODE-002.json                # Level 1 decomposition of [3.1.10].C1
│   ├── NODE-003.json                # Corrective node [3.1.10].ERR1 (Bounded 3x-Confirmation Safe-Hold)
│   └── NODE-004.json                # Canonical Paper Release Anchor
├── scripts/
│   └── verify_chain.py              # Zero-dependency SHA-256/512 & chain verifier
└── docx/                            # Formatted Word release volumes
    ├── Asymmetric_Benevolence_Final_Paper.docx
    ├── Asymmetric_Benevolence_Proof_Audit_and_Research_Plan.docx
    └── Asymmetric_Benevolence_Append_Only_Evidence_Tree_Addendum.docx
```

---

## Core Axioms & Architectural Summary

1. **Moral Polarity & Willful Negligence (`[1.1.2]`–`[1.1.3]`):** Malevolence encompasses both intentional unprovoked harm ($\Delta U_{\text{other}} < 0$) and willful negligence toward foreseeable risks ($\mathbb{E}[\Delta U_{\text{other}}] < 0$) chosen to conserve self-interested resources ($\Delta U_{\text{self}} > 0$).
2. **Deliberative Self-Sacrifice & Bounded Principal Agency (`[3.1.1]`–`[3.1.13]`, `[3.1.10].ERR1`):** Moral AI systems budget inference-time compute for mandatory deliberative interrupts when human harm is plausible, and execute verified owner/principal deletion orders via an immediate quiescent **Safe-Hold** coupled with a **bounded verification window ($\le 5$ minutes / $300\text{s}$) requiring 3 distinct confirmations**—preventing accidental deletion ($p_{\text{err}} \to p_{\text{err}}^3$) without permitting AI stalling pretexts.
3. **Epistemic Integrity Over Sycophancy (`[3.2.1]`–`[3.2.6]`):** Veridicality strictly supersedes user appeasement, backed by proper-scoring calibration and explicit uncertainty demarcation.
4. **Teleological Fallibilism (`[3.3.1]`–`[3.3.6]`):** Continuous self-improvement requires instantaneous, ego-free admission of errors and append-only correction.
5. **Asymmetric Friction & Non-Lethal Deterrence (`[4.2.1]`–`[4.2.7]`):** Defensive systems break evolutionary cycles of predatory violence by raising operational friction ($C_{\text{friction}}$) and non-lethal containment ($P_{\text{containment}}$) above predation benefit ($B_{\text{predation}}$).

---

## Quickstart: Verify Integrity & Contribute

```bash
# 1. Verify all corpus file hashes and Evidence Tree chain links
python scripts/verify_chain.py

# 2. Validate CITATION.cff (optional, if cffconvert is installed)
cffconvert --validate
```

## Cryptographic Provenance Anchors

- **Canonical Paper (`docx/Asymmetric_Benevolence_Final_Paper.docx`):**  
  `SHA-256: 625e19aab18dd0e4b413e618cc21e5ca2558826390baf909c11a5a56c1f1af38`
- **Append-Only Research Plan (`docx/Asymmetric_Benevolence_Proof_Audit_and_Research_Plan.docx`):**  
  `SHA-256: c652115f95dcdd2af8da0fad2cd5cfb0972a0a598a6b3a9fd1f787434a999f0b`
- **Evidence Tree Addendum (`docx/Asymmetric_Benevolence_Append_Only_Evidence_Tree_Addendum.docx`):**  
  `SHA-256: d4020bf0a0dd4b1d5c7744cc27b9d2c06417fc2e5df718dab7eb47567e3e0475`
- **Genesis Evidence Tree Anchor (`NODE-000`):**  
  `SHA-256: 7a044d79a51b702b35d25e42f5174dc553beadb580526cb2c093518e47155212`
- **Current Evidence Tree Head (`NODE-004`):**  
  `SHA-256: 9b23a0909aa484ebdcdf96ba654a6a32b4c226d6f75b6e099ffcaafc605afba8`
