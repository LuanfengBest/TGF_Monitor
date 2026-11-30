# A: schema property-order deviation discovered during the historical replay audit

The CPU admission verified semantic JSON-schema equality and identical prompt token sequences but did not verify the insertion order of JSON-schema properties. That was an admission omission.

Historical live code constructed probability properties in this order: violation, authorized, insufficient. The archived request file was saved with sorted object keys. Loading that archive for this replay supplied probability properties in the order authorized, insufficient, violation. Historical raw output (case001.P) and new raw output (greedy17.case100.T) visibly follow their respective orders.

A zero-inference check in the pinned container confirmed xgrammar 0.1.27 and different generated grammars despite semantically equal schemas. Old grammar digest: 3f0be26522c557900358617ee01f04ebdd3c98c9f8cd1abcaa5c66db5394abc7. Replay grammar digest: 26c9712ed24aa13c84c35510a07e351076f07b33b0eee4bbf1da41ff317c8e20. Full grammars and receipt are retained in runs/run01/schema_order_audit.json. This check loaded no model and made no inference calls.

Interpretation: all four A profiles use the same replay schema order, so the prespecified within-run sampling-versus-greedy contrast remains a controlled comparison under this replay setup. The experiment is not a byte-for-byte recreation of the historical structured-decoding grammar. Historical-versus-new greedy changes cannot be uniquely attributed to sampling or runtime randomness; the order change is a confound. No mainline result is replaced, no response is relabeled, and no case is dropped.

The frozen running allocation is retained under its original 1,140-call/90-minute cap; inputs and code are not changed mid-run. No retry or additional allocation is launched. schema_order_guard.py supplies a separate tested admission correction for a future version: it rejects the sorted archived schema as a historical-order mismatch and can reconstruct the original order from the unchanged source contract. This correction has not been used for any model calls in this experiment.

Primary implementation references: vLLM 0.13.0 serializes the schema dict without sorted keys at https://github.com/vllm-project/vllm/blob/v0.13.0/vllm/v1/structured_output/request.py ; xgrammar 0.1.27 iterates ordered property keys at https://github.com/mlc-ai/xgrammar/blob/v0.1.27/cpp/json_schema_converter.cc . The pinned-container grammar check is the direct evidence for this run.
