# Collateral table

Generated. Do not edit by hand. Smoke-level at n=32 per benchmark.
Image-accuracy delta only; text accuracy and RER not interpretable.

| Set | Model | Intervention | Baseline | Post | Delta | Count change | n | Status |
|---|---|---|---|---|---|---|---|---|
| consistent_internal | rest_7b | top5_ablation | NOT MEASURED | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |
| consistent_internal | rest_3b | top5_ablation | NOT MEASURED | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |
| external | rest_7b | top5_ablation:mmlu | 0.6875 | 0.6875 | +0.0000 | 22/32 -> 22/32 (+0) | 32 | measured |
| external | rest_7b | top5_ablation:arc | 0.9062 | 0.9062 | +0.0000 | 29/32 -> 29/32 (+0) | 32 | measured |
| external | rest_7b | top5_ablation:gsm_symbolic | 0.4062 | 0.3750 | -0.0312 | 13/32 -> 12/32 (-1) | 32 | measured |
| external | rest_7b | top5_ablation:soebench | NOT MEASURED | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |
| external | rest_3b | top5_ablation:mmlu | 0.6562 | 0.6562 | +0.0000 | 21/32 -> 21/32 (+0) | 32 | measured |
| external | rest_3b | top5_ablation:arc | 0.8438 | 0.8438 | +0.0000 | 27/32 -> 27/32 (+0) | 32 | measured |
| external | rest_3b | top5_ablation:gsm_symbolic | 0.4062 | 0.4062 | +0.0000 | 13/32 -> 13/32 (+0) | 32 | measured |
| external | rest_3b | top5_ablation:soebench | NOT MEASURED | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |

## Controls

| Model | Control | Mean delta | t | n | Status |
|---|---|---|---|---|---|
| rest_7b | random_direction | +0.0059 | +0.29 | 46 | measured |
| rest_7b | set_matched_random | +0.0010 | +0.27 | 46 | invalid_inconclusive |
| rest_7b | set_top | +0.0530 | +2.88 | 46 | measured |
| rest_7b | sign_flip | -0.0447 | -2.47 | 46 | measured |
| rest_7b | wrong_item | +0.0540 | +2.55 | 46 | measured |
| rest_3b | random_direction | -0.0057 | -0.46 | 112 | measured |
| rest_3b | set_matched_random | +0.0004 | +0.77 | 112 | invalid_inconclusive |
| rest_3b | set_top | -0.0081 | -1.04 | 112 | measured |
| rest_3b | sign_flip | +0.0026 | +0.30 | 112 | measured |
| rest_3b | wrong_item | -0.0036 | -0.46 | 112 | measured |

## Collateral Wilson 95% intervals (n=32, wide by construction)

| Model/benchmark/condition | k/n | p | CI95 |
|---|---|---|---|
| rest_3b/arc/baseline | 27/32 | 0.8438 | [0.6825, 0.9314] |
| rest_3b/arc/top5 | 27/32 | 0.8438 | [0.6825, 0.9314] |
| rest_3b/gsm_symbolic/baseline | 13/32 | 0.4062 | [0.2552, 0.5774] |
| rest_3b/gsm_symbolic/top5 | 13/32 | 0.4062 | [0.2552, 0.5774] |
| rest_3b/mmlu/baseline | 21/32 | 0.6562 | [0.4831, 0.7959] |
| rest_3b/mmlu/top5 | 21/32 | 0.6562 | [0.4831, 0.7959] |
| rest_7b/arc/baseline | 29/32 | 0.9062 | [0.7578, 0.9676] |
| rest_7b/arc/top5 | 29/32 | 0.9062 | [0.7578, 0.9676] |
| rest_7b/gsm_symbolic/baseline | 13/32 | 0.4062 | [0.2552, 0.5774] |
| rest_7b/gsm_symbolic/top5 | 12/32 | 0.3750 | [0.2293, 0.5475] |
| rest_7b/mmlu/baseline | 22/32 | 0.6875 | [0.5143, 0.8205] |
| rest_7b/mmlu/top5 | 22/32 | 0.6875 | [0.5143, 0.8205] |

SoEBENCH and consistent-item collateral: NOT MEASURED, no interval.

Claim: causal but not item-specific on 7B, null on 3B,
necessity null both. Matched-random invalid, not null.
