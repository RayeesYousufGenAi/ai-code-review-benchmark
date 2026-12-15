# Interview Preparation — `ai-code-review-benchmark`

- **Category:** Python and Coding Evaluation
- **Target Role:** Coding Expert
- **Architecture:** Regex/AST defect detection and Precision/Recall/F1 scoring.
- **Key Design Decision:** Isolating intentionally defective snippets inside test fixtures only.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`2/2` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `ai-code-review-benchmark` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
