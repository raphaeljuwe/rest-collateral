# rest-collateral

Probe manifest and specificity collateral for REST mechanistic analysis.

This is not a benchmark and introduces no new evaluation data. It slices
existing REST/REST+ items, records the slice reproducibly, and audits
whether SAE feature interventions are specific or merely perturbative.

Governing question: does intervening on the identified SAE features affect
cross-modal inconsistency specifically, without merely perturbing the model
generally? Assets that do not help answer that do not belong here.

Repos: rest-mechinterp produces evidence, rest-collateral audits and
packages it, crosscircuit evaluates claims.

## Token alignment

Text and image prompts do not share a token sequence: vision tokens replace
rendered text tokens, so position-by-position alignment between conditions
does not exist. Interventions therefore patch prompt positions pooled over
the prompt at the localized site, mlp_out18 for rest_7b and mlp_out27 for
rest_3b, rather than claiming aligned positions. Prompt token counts per
condition were not recorded in source artifacts and are marked
not_measured in pairs.jsonl. The claim supported is pooled prompt-position
causation, not token-aligned causation.

## Limitations carried from source evidence

- Feature ranking used the flip items later evaluated: split_role is
  post_hoc, selection circularity is a stated limitation, no held-out claim.
- Collateral item identities for the 32 items per benchmark were not
  recorded; denominators are known, identities are not.
- Collateral text accuracy is far below image accuracy in source records,
  indicating text-condition scoring mismatch. Image-accuracy delta is the
  usable internal measure; text accuracy and RER are not interpretable.
- SoEBENCH collateral and splice quality are NOT MEASURED, never zero.
- Matched-random control is invalid on magnitude grounds: top features are
  delta outliers with no comparable features. Labelled invalid_inconclusive.
- External collateral at n=32 per benchmark is smoke-level.
- Claim: causal but not item-specific on 7B, null on 3B, necessity null both.
- Consistent-item ablation collateral is NOT MEASURED as a distinct
  quantity. Audit found the source freeze table read aggregate benchmark
  image_acc under a consistent-item label; the +0.0000 n=32 figure is
  aggregate benchmark collateral delta. Consistent items are in the
  manifest as corpus rows; OCR was not measured for them.
- Split honesty and OCR/pairs are machine-checked gates
  (split_audit): zero flip/consistent overlap by item id and item hash,
  split_role uniformly post_hoc, flip OCR recall at least 0.9 on 158/158,
  CER recorded on 0 items (absent in source, null, never zero-filled),
  token counts uniformly not_measured. Completing CER or token counts
  requires new measurement, not relabelling.
- Split honesty and OCR/pairs are machine-checked gates
  (split_audit): zero flip/consistent overlap by item id and item hash,
  split_role uniformly post_hoc, flip OCR recall at least 0.9 on 158/158,
  CER recorded on 0 items (absent in source, null, never zero-filled),
  token counts uniformly not_measured. Completing CER or token counts
  requires new measurement, not relabelling.
