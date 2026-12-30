# Collateral slice: how to reproduce and what may be claimed

Source: recorded artifacts from rest-mechinterp, copied into inputs/ with
sha256 provenance in inputs/PROVENANCE.md. Nothing here is re-measured.
Selection: full corpora, 341 items rest_7b (46 flip, 295 consistent),
264 items rest_3b (112 flip, 152 consistent). External collateral n=32
per benchmark, identities not recorded, smoke-level.
Split honesty: split_role uniformly post_hoc. Feature ranking used the
flip items evaluated. No held-out claim. Leakage audit: zero flip and
consistent overlap by item id and item hash, enforced in CI.
OCR gate: flip recall at least 0.9 on 158/158. CER absent in source,
null, never zero-filled. Consistent items OCR not measured.
Alignment: text and image prompts share no token sequence. Interventions
patch pooled prompt positions at mlp_out18 / mlp_out27. Token counts
not_measured. No token-aligned claim.
Metric: teacher-forced full gold-answer logprob sum delta; collateral
image-accuracy delta only, text accuracy and RER not interpretable.
Limits: matched-random invalid inconclusive; SoEBENCH and consistent-item
collateral NOT MEASURED; 3B SAE failed its gate; verdict INCONCLUSIVE,
exit code 2.
Claim hierarchy applied: permitted claim is causal but not item-specific
on 7B, null on 3B, necessity null both. Not permitted: item-specific
features, exact RER drivers, held-out generalization, new benchmark.
Reproduce: build_manifest, pairs, stats, table, verdict, audit,
split_audit; deterministic rebuild checked in CI.
