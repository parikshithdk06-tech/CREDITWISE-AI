# Assumptions, Limitations and Responsible-Use Notes

- The candidate dataset is described by community sources as synthetic/enriched; verify source documentation and state this clearly in the demo.
- Historical loan approval status is not evidence of actual repayment or default.
- Historical decisions can encode historical bias.
- Verify that all input features are available at application time. Exclude post-decision or target-leaking fields.
- A model's predicted approval probability is not automatically calibrated.
- Model spread is a disagreement proxy, not a complete uncertainty measure.
- OOD means the applicant profile differs from the training reference distribution; it does not mean the applicant is risky.
- Fairness metrics are diagnostic indicators, not proof of fairness.
- Counterfactuals and dynamic offers are hypothetical simulations, not promises.
- Synthetic monitoring batches and synthetic officer interactions must be labelled.
- Human officer retains final authority.
- Prototype is not a deployed lending system and is not represented as regulator-certified or compliant.
