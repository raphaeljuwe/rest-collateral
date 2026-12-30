# Input provenance

Frozen exports from jeff/rest-mechinterp. This repo audits and packages
evidence; it does not produce it. No GPU, model, or SAE code belongs here.

Source commit: e5be98772bbb9ad3bbd071a46c22f8dbda08f98d
Source commit subject: Day 2: real Qwen2.5-VL hook adapter, gated actions, audited export
Upstream dataset: laurenssam/REST (see HF_MANIFEST.json)

| File | sha256 |
|---|---|
| batch5_causal.json | 3d419366f9b12ecde419d8e99a7a161ff1a9d5f08e36a980c5e182df8e6d00f4 |
| batch6_3b_causal.json | 08c0612d4ab472264add4d7b3b9213d7ec68ffe112977f80eebd04db9816abb4 |
| ocr_7b.json | 6465fa91345a07b8dcd3dea88dc7a7439f0a483750e420a915d06cc375425dd2 |
| ocr_3b.json | a85e8d0d47518debcd126ef3e870dfedf3d83dc4885ed73e6116e3481e91272d |
| batch5_items_flip.jsonl | 8e0bacc17bf7cc34cda464a8b63ea679ee2662d1cd87ef6a66b766dd6da9bf78 |
| batch6_3b_items_flip.jsonl | 63f22454b1e00fe6fe912830f5325261ebfaaf3d5f0a0f9b8e36f3144cfb8281 |

Known defects carried in, not hidden:
- Benchmark collateral denominators not recorded in source causal JSON
- SoEBENCH collateral NOT MEASURED (source file exists, 150 items)
- splice_ev hardcoded 0.0 in source, treated as NOT MEASURED here
- Feature ranking used the flip items later evaluated: split is post-hoc
| batch7_7b_logitgap.json | c9463a756b2697387ee7ec0caedc72f0b3f744a0b61e23f90868389cfa4f5a19 |
| batch7_3b_logitgap.json | 0ad29fbf834a555a5a41e7e1ce86f431868d878bd6d311cd5e3b5fa36413025f |
| batch8_7b_tf.json | 6fec3f748110e8cd393c96aa9ff0876b85fa8306b3e073f5ae2dbacaf0f8a136 |
| batch8_3b_tf.json | 81586084d1bb49bd053f86e6a83bc3ff6a47a243f290d9c1e9f33e51af3fdfa3 |
| batch9_7b_tf_controls.json | cc8e48accf8c0689c1773548d2d2ab536b976f127795a19b39baa5677ee15088 |
| batch9_3b_tf_controls.json | 809a0febc7d2b5eaaa34022780def00d77fa53a7478c7c5c5d2fa22ef23a31cf |

Additional defects found on audit:
- ocr field is placeholder 0.0 in all per_benchmark rows: NOT MEASURED
- Collateral text accuracy far below image accuracy (arc 0.0938 vs 0.9062, 7B):
  text-condition scoring mismatch suspected; image-accuracy delta usable,
  text accuracy and RER not interpretable
- Collateral item identities for the 32 per benchmark not recorded
| batch5_items_consistent.jsonl | 5c294d624200b40642a49557b402369c18909ddf282d90819d8e9a2a4cc9cf3c |
| batch6_3b_items_consistent.jsonl | 38c2af05f859ebad72a074d220904c2ecf5849a81b0fb5a38e2d5bd114e74e2c |

Correction found on audit: source freeze_table consistent_delta reads
aggregate per-benchmark image_acc, not consistent items. Consistent-item
ablation collateral is therefore NOT MEASURED as a distinct quantity.
The +0.0000 n=32 figure is aggregate benchmark collateral delta.
