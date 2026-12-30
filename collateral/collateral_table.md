# Collateral table

Generated. Do not edit by hand. Smoke-level at n=32 per benchmark.
Image-accuracy delta only; text accuracy and RER not interpretable.

| Model | Benchmark | Baseline | Top5 | Delta | n | Status |
|---|---|---|---|---|---|---|
| rest_7b | arc | 0.9062 | 0.9062 | +0.0000 | 32 | measured |
| rest_7b | gsm_symbolic | 0.4062 | 0.3750 | -0.0312 | 32 | measured |
| rest_7b | mmlu | 0.6875 | 0.6875 | +0.0000 | 32 | measured |
| rest_7b | soebench | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |
| rest_3b | arc | 0.8438 | 0.8438 | +0.0000 | 32 | measured |
| rest_3b | gsm_symbolic | 0.4062 | 0.4062 | +0.0000 | 32 | measured |
| rest_3b | mmlu | 0.6562 | 0.6562 | +0.0000 | 32 | measured |
| rest_3b | soebench | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |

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

Claim: causal but not item-specific on 7B, null on 3B,
necessity null both. Matched-random invalid, not null.
