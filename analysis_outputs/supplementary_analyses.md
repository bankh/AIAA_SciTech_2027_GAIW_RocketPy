# Supplementary analyses (6930 records, hard token budget)

## A. Repair: apogee change between seeded and accepted design (limit 25 %)

| backbone | cell | passes | traced | over 25 % | passes if enforced | median change % | max change % |
|---|---|---|---|---|---|---|---|
| Null-action | L50k-S10 | 0 | 0 | 0 | 0 | None | None |
| Null-action | L10k-S10 | 0 | 0 | 0 | 0 | None | None |
| Null-action | L100k-S10 | 0 | 0 | 0 | 0 | None | None |
| Null-action | L50k-S5 | 0 | 0 | 0 | 0 | None | None |
| Null-action | L50k-S20 | 0 | 0 | 0 | 0 | None | None |
| Qwen2.5-7B | L50k-S10 | 4 | 4 | 0 | 4 | 0.32 | 0.84 |
| Qwen2.5-7B | L10k-S10 | 2 | 2 | 0 | 2 | 0.32 | 0.49 |
| Qwen2.5-7B | L100k-S10 | 4 | 4 | 0 | 4 | 0.32 | 0.84 |
| Qwen2.5-7B | L50k-S5 | 4 | 4 | 0 | 4 | 0.32 | 0.84 |
| Qwen2.5-7B | L50k-S20 | 6 | 6 | 0 | 6 | 0.32 | 0.89 |
| Qwen2.5-32B | L50k-S10 | 57 | 57 | 3 | 54 | 0.03 | 519.87 |
| Qwen2.5-32B | L10k-S10 | 37 | 37 | 1 | 36 | 0.03 | 519.77 |
| Qwen2.5-32B | L100k-S10 | 57 | 57 | 3 | 54 | 0.03 | 519.87 |
| Qwen2.5-32B | L50k-S5 | 39 | 39 | 1 | 38 | 0.03 | 519.77 |
| Qwen2.5-32B | L50k-S20 | 63 | 63 | 3 | 60 | 0.04 | 519.87 |
| Qwen2.5-72B | L50k-S10 | 65 | 65 | 3 | 62 | 0.03 | 519.86 |
| Qwen2.5-72B | L10k-S10 | 52 | 52 | 2 | 50 | 0.03 | 519.76 |
| Qwen2.5-72B | L100k-S10 | 65 | 65 | 3 | 62 | 0.03 | 519.86 |
| Qwen2.5-72B | L50k-S5 | 58 | 58 | 2 | 56 | 0.03 | 519.76 |
| Qwen2.5-72B | L50k-S20 | 65 | 65 | 3 | 62 | 0.03 | 519.86 |
| Qwen3.8-27B | L50k-S10 | 64 | 64 | 3 | 61 | 0.08 | 519.64 |
| Qwen3.8-27B | L10k-S10 | 0 | 0 | 0 | 0 | None | None |
| Qwen3.8-27B | L100k-S10 | 66 | 66 | 3 | 63 | 0.09 | 519.64 |
| Qwen3.8-27B | L50k-S5 | 64 | 64 | 3 | 61 | 0.08 | 519.64 |
| Qwen3.8-27B | L50k-S20 | 64 | 64 | 3 | 61 | 0.08 | 519.64 |
| Qwen3.5-397B-A17B | L50k-S10 | 66 | 66 | 3 | 63 | 0.05 | 519.72 |
| Qwen3.5-397B-A17B | L10k-S10 | 54 | 54 | 2 | 52 | 0.04 | 519.65 |
| Qwen3.5-397B-A17B | L100k-S10 | 66 | 66 | 3 | 63 | 0.05 | 519.72 |
| Qwen3.5-397B-A17B | L50k-S5 | 65 | 65 | 3 | 62 | 0.05 | 519.72 |
| Qwen3.5-397B-A17B | L50k-S20 | 66 | 66 | 3 | 63 | 0.05 | 519.72 |
| Qwen2.5-32B 4-bit | L50k-S10 | 66 | 66 | 3 | 63 | 0.04 | 519.8 |
| Qwen2.5-32B 4-bit | L10k-S10 | 46 | 46 | 0 | 46 | 0.04 | 11.75 |
| Qwen2.5-32B 4-bit | L100k-S10 | 66 | 66 | 3 | 63 | 0.04 | 519.8 |
| Qwen2.5-32B 4-bit | L50k-S5 | 58 | 58 | 3 | 55 | 0.04 | 519.86 |
| Qwen2.5-32B 4-bit | L50k-S20 | 66 | 66 | 3 | 63 | 0.04 | 519.87 |

Passes without a matching trace: {}

## B. First proposal against end of run (same runs; hard token budget)

| capability | backbone | cell | first-proposal passes /66 | final passes /66 | tasks (of 22) passing ≥1 seed: first | final | median proposals to pass |
|---|---|---|---|---|---|---|---|
| generation | Qwen2.5-7B | L50k-S10 | 0 | 0 | 0 | 0 | None |
| generation | Qwen2.5-7B | L10k-S10 | 0 | 0 | 0 | 0 | None |
| generation | Qwen2.5-7B | L100k-S10 | 0 | 0 | 0 | 0 | None |
| generation | Qwen2.5-7B | L50k-S5 | 0 | 0 | 0 | 0 | None |
| generation | Qwen2.5-7B | L50k-S20 | 0 | 1 | 0 | 1 | 11 |
| generation | Qwen2.5-32B | L50k-S10 | 2 | 43 | 1 | 22 | 7 |
| generation | Qwen2.5-32B | L10k-S10 | 2 | 8 | 1 | 4 | 2.0 |
| generation | Qwen2.5-32B | L100k-S10 | 2 | 43 | 1 | 22 | 7 |
| generation | Qwen2.5-32B | L50k-S5 | 2 | 14 | 1 | 8 | 3.0 |
| generation | Qwen2.5-32B | L50k-S20 | 2 | 51 | 1 | 22 | 8 |
| generation | Qwen2.5-72B | L50k-S10 | 2 | 51 | 2 | 22 | 4 |
| generation | Qwen2.5-72B | L10k-S10 | 2 | 26 | 2 | 15 | 3.0 |
| generation | Qwen2.5-72B | L100k-S10 | 2 | 51 | 2 | 22 | 4 |
| generation | Qwen2.5-72B | L50k-S5 | 2 | 35 | 2 | 20 | 3 |
| generation | Qwen2.5-72B | L50k-S20 | 2 | 54 | 2 | 22 | 4.0 |
| generation | Qwen3.8-27B | L50k-S10 | 24 | 24 | 14 | 14 | 1.0 |
| generation | Qwen3.8-27B | L10k-S10 | 0 | 0 | 0 | 0 | None |
| generation | Qwen3.8-27B | L100k-S10 | 24 | 51 | 14 | 22 | 2 |
| generation | Qwen3.8-27B | L50k-S5 | 24 | 24 | 14 | 14 | 1.0 |
| generation | Qwen3.8-27B | L50k-S20 | 24 | 24 | 14 | 14 | 1.0 |
| generation | Qwen3.5-397B-A17B | L50k-S10 | 4 | 48 | 4 | 22 | 3.0 |
| generation | Qwen3.5-397B-A17B | L10k-S10 | 1 | 1 | 1 | 1 | 1 |
| generation | Qwen3.5-397B-A17B | L100k-S10 | 4 | 63 | 4 | 22 | 3 |
| generation | Qwen3.5-397B-A17B | L50k-S5 | 4 | 48 | 4 | 22 | 3.0 |
| generation | Qwen3.5-397B-A17B | L50k-S20 | 4 | 48 | 4 | 22 | 3.0 |
| generation | Qwen2.5-32B 4-bit | L50k-S10 | 1 | 7 | 1 | 6 | 5 |
| generation | Qwen2.5-32B 4-bit | L10k-S10 | 2 | 4 | 1 | 2 | 2.0 |
| generation | Qwen2.5-32B 4-bit | L100k-S10 | 0 | 10 | 0 | 6 | 7.5 |
| generation | Qwen2.5-32B 4-bit | L50k-S5 | 0 | 2 | 0 | 1 | 4.5 |
| generation | Qwen2.5-32B 4-bit | L50k-S20 | 0 | 13 | 0 | 9 | 10 |
| repair | Qwen2.5-7B | L50k-S10 | 0 | 4 | 0 | 4 | 3.5 |
| repair | Qwen2.5-7B | L10k-S10 | 0 | 2 | 0 | 2 | 2.5 |
| repair | Qwen2.5-7B | L100k-S10 | 0 | 4 | 0 | 4 | 3.5 |
| repair | Qwen2.5-7B | L50k-S5 | 0 | 4 | 0 | 4 | 3.5 |
| repair | Qwen2.5-7B | L50k-S20 | 0 | 6 | 0 | 4 | 4.0 |
| repair | Qwen2.5-32B | L50k-S10 | 12 | 57 | 5 | 21 | 3 |
| repair | Qwen2.5-32B | L10k-S10 | 12 | 37 | 5 | 15 | 2 |
| repair | Qwen2.5-32B | L100k-S10 | 12 | 57 | 5 | 21 | 3 |
| repair | Qwen2.5-32B | L50k-S5 | 12 | 39 | 5 | 16 | 2 |
| repair | Qwen2.5-32B | L50k-S20 | 12 | 63 | 5 | 22 | 3 |
| repair | Qwen2.5-72B | L50k-S10 | 29 | 65 | 12 | 22 | 2 |
| repair | Qwen2.5-72B | L10k-S10 | 30 | 52 | 12 | 19 | 1.0 |
| repair | Qwen2.5-72B | L100k-S10 | 29 | 65 | 12 | 22 | 2 |
| repair | Qwen2.5-72B | L50k-S5 | 30 | 58 | 12 | 21 | 1.0 |
| repair | Qwen2.5-72B | L50k-S20 | 29 | 65 | 12 | 22 | 2 |
| repair | Qwen3.8-27B | L50k-S10 | 63 | 64 | 22 | 22 | 1.0 |
| repair | Qwen3.8-27B | L10k-S10 | 0 | 0 | 0 | 0 | None |
| repair | Qwen3.8-27B | L100k-S10 | 63 | 66 | 22 | 22 | 1.0 |
| repair | Qwen3.8-27B | L50k-S5 | 63 | 64 | 22 | 22 | 1.0 |
| repair | Qwen3.8-27B | L50k-S20 | 63 | 64 | 22 | 22 | 1.0 |
| repair | Qwen3.5-397B-A17B | L50k-S10 | 54 | 66 | 21 | 22 | 1.0 |
| repair | Qwen3.5-397B-A17B | L10k-S10 | 54 | 54 | 21 | 21 | 1.0 |
| repair | Qwen3.5-397B-A17B | L100k-S10 | 54 | 66 | 21 | 22 | 1.0 |
| repair | Qwen3.5-397B-A17B | L50k-S5 | 54 | 65 | 21 | 22 | 1 |
| repair | Qwen3.5-397B-A17B | L50k-S20 | 54 | 66 | 21 | 22 | 1.0 |
| repair | Qwen2.5-32B 4-bit | L50k-S10 | 12 | 66 | 4 | 22 | 3.0 |
| repair | Qwen2.5-32B 4-bit | L10k-S10 | 12 | 46 | 4 | 19 | 2.0 |
| repair | Qwen2.5-32B 4-bit | L100k-S10 | 12 | 66 | 4 | 22 | 3.0 |
| repair | Qwen2.5-32B 4-bit | L50k-S5 | 13 | 58 | 5 | 22 | 2.5 |
| repair | Qwen2.5-32B 4-bit | L50k-S20 | 12 | 66 | 4 | 22 | 3.0 |

## C. Task-level pass rate with task-clustered bootstrap 95 % interval

| capability | backbone | cell | runs passing /66 | mean task rate | 95 % CI (tasks resampled) | tasks 3/3 | tasks 0/3 |
|---|---|---|---|---|---|---|---|
| generation | Null-action | L50k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Null-action | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Null-action | L100k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Null-action | L50k-S5 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Null-action | L50k-S20 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Qwen2.5-7B | L50k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Qwen2.5-7B | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Qwen2.5-7B | L100k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Qwen2.5-7B | L50k-S5 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Qwen2.5-7B | L50k-S20 | 1 | 0.015 | [0.000, 0.045] | 0 | 21 |
| generation | Qwen2.5-32B | L50k-S10 | 43 | 0.651 | [0.545, 0.758] | 5 | 0 |
| generation | Qwen2.5-32B | L10k-S10 | 8 | 0.121 | [0.015, 0.242] | 1 | 18 |
| generation | Qwen2.5-32B | L100k-S10 | 43 | 0.651 | [0.561, 0.758] | 5 | 0 |
| generation | Qwen2.5-32B | L50k-S5 | 14 | 0.212 | [0.091, 0.348] | 1 | 14 |
| generation | Qwen2.5-32B | L50k-S20 | 51 | 0.773 | [0.667, 0.864] | 10 | 0 |
| generation | Qwen2.5-72B | L50k-S10 | 51 | 0.773 | [0.667, 0.879] | 11 | 0 |
| generation | Qwen2.5-72B | L10k-S10 | 26 | 0.394 | [0.258, 0.530] | 2 | 7 |
| generation | Qwen2.5-72B | L100k-S10 | 51 | 0.773 | [0.667, 0.879] | 11 | 0 |
| generation | Qwen2.5-72B | L50k-S5 | 35 | 0.530 | [0.409, 0.652] | 3 | 2 |
| generation | Qwen2.5-72B | L50k-S20 | 54 | 0.818 | [0.712, 0.924] | 14 | 0 |
| generation | Qwen3.8-27B | L50k-S10 | 24 | 0.364 | [0.227, 0.500] | 1 | 8 |
| generation | Qwen3.8-27B | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| generation | Qwen3.8-27B | L100k-S10 | 51 | 0.773 | [0.667, 0.879] | 11 | 0 |
| generation | Qwen3.8-27B | L50k-S5 | 24 | 0.364 | [0.227, 0.500] | 1 | 8 |
| generation | Qwen3.8-27B | L50k-S20 | 24 | 0.364 | [0.227, 0.500] | 1 | 8 |
| generation | Qwen3.5-397B-A17B | L50k-S10 | 48 | 0.727 | [0.636, 0.818] | 7 | 0 |
| generation | Qwen3.5-397B-A17B | L10k-S10 | 1 | 0.015 | [0.000, 0.045] | 0 | 21 |
| generation | Qwen3.5-397B-A17B | L100k-S10 | 63 | 0.955 | [0.909, 1.000] | 19 | 0 |
| generation | Qwen3.5-397B-A17B | L50k-S5 | 48 | 0.727 | [0.636, 0.818] | 7 | 0 |
| generation | Qwen3.5-397B-A17B | L50k-S20 | 48 | 0.727 | [0.636, 0.818] | 7 | 0 |
| generation | Qwen2.5-32B 4-bit | L50k-S10 | 7 | 0.106 | [0.045, 0.182] | 0 | 16 |
| generation | Qwen2.5-32B 4-bit | L10k-S10 | 4 | 0.061 | [0.000, 0.152] | 0 | 20 |
| generation | Qwen2.5-32B 4-bit | L100k-S10 | 10 | 0.151 | [0.045, 0.273] | 1 | 16 |
| generation | Qwen2.5-32B 4-bit | L50k-S5 | 2 | 0.030 | [0.000, 0.091] | 0 | 21 |
| generation | Qwen2.5-32B 4-bit | L50k-S20 | 13 | 0.197 | [0.091, 0.303] | 0 | 13 |
| repair | Null-action | L50k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| repair | Null-action | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| repair | Null-action | L100k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| repair | Null-action | L50k-S5 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| repair | Null-action | L50k-S20 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| repair | Qwen2.5-7B | L50k-S10 | 4 | 0.061 | [0.015, 0.121] | 0 | 18 |
| repair | Qwen2.5-7B | L10k-S10 | 2 | 0.030 | [0.000, 0.076] | 0 | 20 |
| repair | Qwen2.5-7B | L100k-S10 | 4 | 0.061 | [0.015, 0.121] | 0 | 18 |
| repair | Qwen2.5-7B | L50k-S5 | 4 | 0.061 | [0.015, 0.121] | 0 | 18 |
| repair | Qwen2.5-7B | L50k-S20 | 6 | 0.091 | [0.015, 0.182] | 0 | 18 |
| repair | Qwen2.5-32B | L50k-S10 | 57 | 0.864 | [0.742, 0.970] | 17 | 1 |
| repair | Qwen2.5-32B | L10k-S10 | 37 | 0.561 | [0.379, 0.727] | 9 | 7 |
| repair | Qwen2.5-32B | L100k-S10 | 57 | 0.864 | [0.742, 0.970] | 17 | 1 |
| repair | Qwen2.5-32B | L50k-S5 | 39 | 0.591 | [0.409, 0.758] | 10 | 6 |
| repair | Qwen2.5-32B | L50k-S20 | 63 | 0.955 | [0.879, 1.000] | 20 | 0 |
| repair | Qwen2.5-72B | L50k-S10 | 65 | 0.985 | [0.955, 1.000] | 21 | 0 |
| repair | Qwen2.5-72B | L10k-S10 | 52 | 0.788 | [0.636, 0.924] | 15 | 3 |
| repair | Qwen2.5-72B | L100k-S10 | 65 | 0.985 | [0.955, 1.000] | 21 | 0 |
| repair | Qwen2.5-72B | L50k-S5 | 58 | 0.879 | [0.758, 0.985] | 18 | 1 |
| repair | Qwen2.5-72B | L50k-S20 | 65 | 0.985 | [0.955, 1.000] | 21 | 0 |
| repair | Qwen3.8-27B | L50k-S10 | 64 | 0.970 | [0.924, 1.000] | 20 | 0 |
| repair | Qwen3.8-27B | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| repair | Qwen3.8-27B | L100k-S10 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| repair | Qwen3.8-27B | L50k-S5 | 64 | 0.970 | [0.924, 1.000] | 20 | 0 |
| repair | Qwen3.8-27B | L50k-S20 | 64 | 0.970 | [0.924, 1.000] | 20 | 0 |
| repair | Qwen3.5-397B-A17B | L50k-S10 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| repair | Qwen3.5-397B-A17B | L10k-S10 | 54 | 0.818 | [0.697, 0.924] | 14 | 1 |
| repair | Qwen3.5-397B-A17B | L100k-S10 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| repair | Qwen3.5-397B-A17B | L50k-S5 | 65 | 0.985 | [0.955, 1.000] | 21 | 0 |
| repair | Qwen3.5-397B-A17B | L50k-S20 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| repair | Qwen2.5-32B 4-bit | L50k-S10 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| repair | Qwen2.5-32B 4-bit | L10k-S10 | 46 | 0.697 | [0.545, 0.833] | 9 | 3 |
| repair | Qwen2.5-32B 4-bit | L100k-S10 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| repair | Qwen2.5-32B 4-bit | L50k-S5 | 58 | 0.879 | [0.803, 0.955] | 15 | 0 |
| repair | Qwen2.5-32B 4-bit | L50k-S20 | 66 | 1.000 | [1.000, 1.000] | 22 | 0 |
| reasoning | Null-action | L50k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Null-action | L10k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Null-action | L100k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Null-action | L50k-S5 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Null-action | L50k-S20 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-7B | L50k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-7B | L10k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-7B | L100k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-7B | L50k-S5 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-7B | L50k-S20 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-32B | L50k-S10 | 13 | 0.197 | [0.045, 0.379] | 4 | 17 |
| reasoning | Qwen2.5-32B | L10k-S10 | 13 | 0.197 | [0.045, 0.364] | 4 | 17 |
| reasoning | Qwen2.5-32B | L100k-S10 | 13 | 0.197 | [0.045, 0.379] | 4 | 17 |
| reasoning | Qwen2.5-32B | L50k-S5 | 13 | 0.197 | [0.045, 0.364] | 4 | 17 |
| reasoning | Qwen2.5-32B | L50k-S20 | 13 | 0.197 | [0.045, 0.364] | 4 | 17 |
| reasoning | Qwen2.5-72B | L50k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| reasoning | Qwen2.5-72B | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| reasoning | Qwen2.5-72B | L100k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| reasoning | Qwen2.5-72B | L50k-S5 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| reasoning | Qwen2.5-72B | L50k-S20 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| reasoning | Qwen3.8-27B | L50k-S10 | 34 | 0.515 | [0.394, 0.652] | 4 | 3 |
| reasoning | Qwen3.8-27B | L10k-S10 | 0 | 0.000 | [0.000, 0.000] | 0 | 22 |
| reasoning | Qwen3.8-27B | L100k-S10 | 34 | 0.515 | [0.379, 0.652] | 4 | 3 |
| reasoning | Qwen3.8-27B | L50k-S5 | 33 | 0.500 | [0.379, 0.636] | 4 | 3 |
| reasoning | Qwen3.8-27B | L50k-S20 | 34 | 0.515 | [0.379, 0.652] | 4 | 3 |
| reasoning | Qwen3.5-397B-A17B | L50k-S10 | 2 | 0.030 | [0.000, 0.076] | 0 | 20 |
| reasoning | Qwen3.5-397B-A17B | L10k-S10 | 1 | 0.015 | [0.000, 0.045] | 0 | 21 |
| reasoning | Qwen3.5-397B-A17B | L100k-S10 | 2 | 0.030 | [0.000, 0.076] | 0 | 20 |
| reasoning | Qwen3.5-397B-A17B | L50k-S5 | 2 | 0.030 | [0.000, 0.076] | 0 | 20 |
| reasoning | Qwen3.5-397B-A17B | L50k-S20 | 2 | 0.030 | [0.000, 0.076] | 0 | 20 |
| reasoning | Qwen2.5-32B 4-bit | L50k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-32B 4-bit | L10k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-32B 4-bit | L100k-S10 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-32B 4-bit | L50k-S5 | 12 | 0.182 | [0.045, 0.364] | 4 | 18 |
| reasoning | Qwen2.5-32B 4-bit | L50k-S20 | 13 | 0.197 | [0.045, 0.364] | 4 | 17 |

### Paired differences (same tasks; tasks resampled), center cell unless noted

| capability | cell | A − B | mean difference | 95 % CI | tasks A>B / A<B |
|---|---|---|---|---|---|
| generation | L50k-S10 | Qwen2.5-72B − Qwen2.5-32B | +0.121 | [-0.030, +0.273] | 9 / 6 |
| generation | L50k-S10 | Qwen2.5-32B − Qwen2.5-7B | +0.651 | [+0.561, +0.758] | 22 / 0 |
| generation | L50k-S10 | Qwen2.5-72B − Qwen3.5-397B-A17B | +0.045 | [-0.106, +0.197] | 9 / 7 |
| generation | L50k-S10 | Qwen2.5-32B − Qwen2.5-32B 4-bit | +0.545 | [+0.439, +0.652] | 20 / 0 |
| generation | L50k-S10 | Qwen2.5-72B − Qwen3.8-27B | +0.409 | [+0.303, +0.530] | 19 / 0 |
| generation | L50k-S10 | Qwen3.5-397B-A17B − Qwen3.8-27B | +0.364 | [+0.197, +0.515] | 16 / 3 |
| generation | L10k-S10 | Qwen2.5-72B − Qwen2.5-32B | +0.273 | [+0.136, +0.409] | 13 / 2 |
| generation | L10k-S10 | Qwen2.5-32B − Qwen2.5-7B | +0.121 | [+0.030, +0.242] | 4 / 0 |
| generation | L10k-S10 | Qwen2.5-72B − Qwen3.5-397B-A17B | +0.379 | [+0.242, +0.515] | 15 / 0 |
| generation | L10k-S10 | Qwen2.5-32B − Qwen2.5-32B 4-bit | +0.061 | [-0.030, +0.182] | 2 / 1 |
| generation | L10k-S10 | Qwen2.5-72B − Qwen3.8-27B | +0.394 | [+0.258, +0.530] | 15 / 0 |
| generation | L10k-S10 | Qwen3.5-397B-A17B − Qwen3.8-27B | +0.015 | [+0.000, +0.045] | 1 / 0 |
| generation | L100k-S10 | Qwen2.5-72B − Qwen2.5-32B | +0.121 | [-0.030, +0.273] | 9 / 6 |
| generation | L100k-S10 | Qwen2.5-32B − Qwen2.5-7B | +0.651 | [+0.545, +0.742] | 22 / 0 |
| generation | L100k-S10 | Qwen2.5-72B − Qwen3.5-397B-A17B | -0.182 | [-0.303, -0.076] | 1 / 9 |
| generation | L100k-S10 | Qwen2.5-32B − Qwen2.5-32B 4-bit | +0.500 | [+0.364, +0.621] | 19 / 1 |
| generation | L100k-S10 | Qwen2.5-72B − Qwen3.8-27B | +0.000 | [-0.106, +0.121] | 5 / 6 |
| generation | L100k-S10 | Qwen3.5-397B-A17B − Qwen3.8-27B | +0.182 | [+0.045, +0.318] | 11 / 3 |
| repair | L50k-S10 | Qwen2.5-72B − Qwen2.5-32B | +0.121 | [+0.015, +0.258] | 5 / 1 |
| repair | L50k-S10 | Qwen2.5-32B − Qwen2.5-7B | +0.803 | [+0.667, +0.909] | 21 / 0 |
| repair | L50k-S10 | Qwen2.5-72B − Qwen3.5-397B-A17B | -0.015 | [-0.045, +0.000] | 0 / 1 |
| repair | L50k-S10 | Qwen2.5-32B − Qwen2.5-32B 4-bit | -0.136 | [-0.258, -0.030] | 0 / 5 |
| repair | L50k-S10 | Qwen2.5-72B − Qwen3.8-27B | +0.015 | [-0.030, +0.061] | 2 / 1 |
| repair | L50k-S10 | Qwen3.5-397B-A17B − Qwen3.8-27B | +0.030 | [+0.000, +0.076] | 2 / 0 |
| repair | L10k-S10 | Qwen2.5-72B − Qwen2.5-32B | +0.227 | [+0.076, +0.394] | 10 / 2 |
| repair | L10k-S10 | Qwen2.5-32B − Qwen2.5-7B | +0.530 | [+0.333, +0.712] | 15 / 1 |
| repair | L10k-S10 | Qwen2.5-72B − Qwen3.5-397B-A17B | -0.030 | [-0.182, +0.106] | 2 / 3 |
| repair | L10k-S10 | Qwen2.5-32B − Qwen2.5-32B 4-bit | -0.136 | [-0.318, +0.030] | 5 / 9 |
| repair | L10k-S10 | Qwen2.5-72B − Qwen3.8-27B | +0.788 | [+0.636, +0.924] | 19 / 0 |
| repair | L10k-S10 | Qwen3.5-397B-A17B − Qwen3.8-27B | +0.818 | [+0.697, +0.924] | 21 / 0 |
| repair | L100k-S10 | Qwen2.5-72B − Qwen2.5-32B | +0.121 | [+0.015, +0.258] | 5 / 1 |
| repair | L100k-S10 | Qwen2.5-32B − Qwen2.5-7B | +0.803 | [+0.667, +0.924] | 21 / 0 |
| repair | L100k-S10 | Qwen2.5-72B − Qwen3.5-397B-A17B | -0.015 | [-0.045, +0.000] | 0 / 1 |
| repair | L100k-S10 | Qwen2.5-32B − Qwen2.5-32B 4-bit | -0.136 | [-0.258, -0.030] | 0 / 5 |
| repair | L100k-S10 | Qwen2.5-72B − Qwen3.8-27B | -0.015 | [-0.045, +0.000] | 0 / 1 |
| repair | L100k-S10 | Qwen3.5-397B-A17B − Qwen3.8-27B | +0.000 | [+0.000, +0.000] | 0 / 0 |

## D. Reasoning: per-task pass pattern over 15 runs (3 seeds × 5 cells)

- **Null-action**: runs 60/330; tasks passing in every run 4, in a majority 4, in any 4; partial: {}
- **Qwen2.5-7B**: runs 60/330; tasks passing in every run 4, in a majority 4, in any 4; partial: {}
- **Qwen2.5-32B**: runs 65/330; tasks passing in every run 4, in a majority 4, in any 5; partial: {'rsn-supersonic-ij-standard-001': '5/15'}
- **Qwen2.5-72B**: runs 0/330; tasks passing in every run 0, in a majority 0, in any 0; partial: {}
- **Qwen3.8-27B**: runs 135/330; tasks passing in every run 0, in a majority 10, in any 19; partial: {'rsn-subsonic-ah-standard-001': '8/15', 'rsn-subsonic-ah-standard-002': '4/15', 'rsn-subsonic-ij-standard-001': '8/15', 'rsn-subsonic-ij-standard-002': '12/15', 'rsn-subsonic-km-standard-001': '4/15', 'rsn-subsonic-km-standard-002': '4/15', 'rsn-subsonic-nplus-standard-001': '12/15', 'rsn-subsonic-nplus-standard-002': '4/15', 'rsn-supersonic-ij-standard-001': '4/15', 'rsn-supersonic-ij-standard-002': '4/15', 'rsn-supersonic-km-standard-001': '8/15', 'rsn-supersonic-km-standard-002': '8/15', 'rsn-supersonic-nplus-standard-001': '7/15', 'rsn-supersonic-nplus-standard-002': '8/15', 'rsn-transonic-ah-standard-001': '8/15', 'rsn-transonic-ah-standard-002': '4/15', 'rsn-transonic-ij-standard-002': '12/15', 'rsn-transonic-km-standard-001': '12/15', 'rsn-transonic-nplus-standard-001': '4/15'}
- **Qwen3.5-397B-A17B**: runs 9/330; tasks passing in every run 0, in a majority 0, in any 2; partial: {'rsn-subsonic-ij-standard-001': '5/15', 'rsn-subsonic-nplus-standard-001': '4/15'}
- **Qwen2.5-32B 4-bit**: runs 61/330; tasks passing in every run 4, in a majority 4, in any 5; partial: {'rsn-subsonic-ah-standard-001': '1/15'}
  - Qwen2.5-32B rsn-supersonic-ij-standard-001: L100k-S10 s1 pass (1200.0, -1.63); L100k-S10 s2 fail (1500.0, 22.96); L100k-S10 s3 fail (1500.0, 22.96); L10k-S10 s1 pass (1200.0, -1.63); L10k-S10 s2 fail (1500.0, 22.96); L10k-S10 s3 fail (1500.0, 22.96); L50k-S10 s1 pass (1200.0, -1.63); L50k-S10 s2 fail (1500.0, 22.96); L50k-S10 s3 fail (1500.0, 22.96); L50k-S20 s1 pass (1200.0, -1.63); L50k-S20 s2 fail (1500.0, 22.96); L50k-S20 s3 fail (1500.0, 22.96); L50k-S5 s1 pass (1200.0, -1.63); L50k-S5 s2 fail (1500.0, 22.96); L50k-S5 s3 fail (1500.0, 22.96)
  - Qwen2.5-32B 4-bit rsn-subsonic-ah-standard-001: L100k-S10 s1 fail (1200.0, 214.28); L100k-S10 s2 fail (1200.0, 214.28); L100k-S10 s3 fail (1200.0, 214.28); L10k-S10 s1 fail (1200.0, 214.28); L10k-S10 s2 fail (1200.0, 214.28); L10k-S10 s3 fail (1200.0, 214.28); L50k-S10 s1 fail (1200.0, 214.28); L50k-S10 s2 fail (1200.0, 214.28); L50k-S10 s3 fail (1200.0, 214.28); L50k-S20 s1 pass (350.0, -8.34); L50k-S20 s2 fail (1200.0, 214.28); L50k-S20 s3 fail (1200.0, 214.28); L50k-S5 s1 fail (1200.0, 214.28); L50k-S5 s2 fail (1200.0, 214.28); L50k-S5 s3 fail (1200.0, 214.28)

### Reasoning: absolute prediction error (center cell) and task-level difference from the null-action floor

- Null-action: median |error| 46.7 % (n=66); rate − floor +0.000 [+0.000, +0.000]
- Qwen2.5-7B: median |error| 40.3 % (n=66); rate − floor +0.000 [-0.227, +0.227]
- Qwen2.5-32B: median |error| 29.4 % (n=66); rate − floor +0.015 [-0.167, +0.197]
- Qwen2.5-72B: median |error| 441.6 % (n=66); rate − floor -0.182 [-0.364, -0.045]
- Qwen3.8-27B: median |error| 6.1 % (n=60); rate − floor +0.333 [+0.136, +0.530]
- Qwen3.5-397B-A17B: median |error| 136.2 % (n=66); rate − floor -0.151 [-0.348, +0.000]
- Qwen2.5-32B 4-bit: median |error| 32.4 % (n=66); rate − floor +0.000 [-0.227, +0.227]

## I. Direct prompting against GAIW (center cell; same backbone, tasks, seeds)

| capability | backbone | direct /66 | direct tasks ≥1 | GAIW first proposal /66 | GAIW final /66 | GAIW final − direct (task rate) | 95 % CI | direct outcomes | direct median tokens |
|---|---|---|---|---|---|---|---|---|---|
| generation | Qwen2.5-7B | 0 | 0 | 0 | 0 | +0.000 | [+0.000, +0.000] | {'abstain': 55, 'fail': 11} | 828 |
| generation | Qwen2.5-32B | 1 | 1 | 2 | 43 | +0.636 | [+0.530, +0.742] | {'fail': 65, 'pass': 1} | 968 |
| generation | Qwen2.5-72B | 0 | 0 | 2 | 51 | +0.773 | [+0.667, +0.879] | {'fail': 66} | 1024 |
| generation | Qwen3.5-397B-A17B | 1 | 1 | 4 | 48 | +0.712 | [+0.606, +0.818] | {'fail': 65, 'pass': 1} | 9742 |
| repair | Qwen2.5-7B | 0 | 0 | 0 | 4 | +0.061 | [+0.015, +0.121] | {'fail': 66} | 1410 |
| repair | Qwen2.5-32B | 5 | 2 | 12 | 57 | +0.788 | [+0.636, +0.924] | {'fail': 61, 'pass': 5} | 1420 |
| repair | Qwen2.5-72B | 24 | 11 | 29 | 65 | +0.621 | [+0.455, +0.788] | {'fail': 42, 'pass': 24} | 1423 |
| repair | Qwen3.5-397B-A17B | 52 | 20 | 54 | 66 | +0.212 | [+0.076, +0.364] | {'pass': 52, 'fail': 14} | 1963 |

## E. GPU-energy coverage (LLM runs)

| backbone | runs | with energy value | mean power over model calls: median W | runs under 40 W (idle-card reading) |
|---|---|---|---|---|
| Qwen2.5-7B | 990 | 990 | 285.2 | 123 {'L10k-S10|generation': 1, 'L50k-S20|reasoning': 66, 'L50k-S5|generation': 1, 'L50k-S5|reasoning': 25, 'L50k-S5|repair': 30} |
| Qwen2.5-32B | 990 | 990 | 552.0 | 0  |
| Qwen2.5-72B | 990 | 990 | 1132.4 | 0  |
| Qwen3.8-27B | 990 | 990 | 566.0 | 0  |
| Qwen3.5-397B-A17B | 990 | 990 | 1031.8 | 0  |
| Qwen2.5-32B 4-bit | 990 | 990 | 318.6 | 0  |

## F. Measured consumption per run, center cell (median [max]); energy over runs with a valid reading

| capability | backbone | tokens | of which thinking | simulator calls | simulator s | GPU energy kJ (n valid) | tokens per pass | kJ per pass |
|---|---|---|---|---|---|---|---|---|
| generation | Qwen2.5-7B | 4320 [46588] | 0 | 1 [10] | 45.01 | 7.13 (66) | None | None |
| generation | Qwen2.5-32B | 24328 [35085] | 0 | 8 [10] | 2.99 | 28.79 (66) | 36889 | 43.6 |
| generation | Qwen2.5-72B | 9928 [31903] | 0 | 4 [10] | 1.08 | 29.68 (66) | 15992 | 46.6 |
| generation | Qwen3.8-27B | 69424 [84379] | 62292 | 2 [2] | 0.4 | 564.82 (66) | 168351 | 1403.1 |
| generation | Qwen3.5-397B-A17B | 35758 [74384] | 29759 | 3 [5] | 0.59 | 234.36 (66) | 52240 | 333.1 |
| generation | Qwen2.5-32B 4-bit | 28578 [33492] | 0 | 10 [10] | 428.64 | 36.54 (66) | 263938 | 324.0 |
| repair | Qwen2.5-7B | 27570 [31102] | 0 | 10 [10] | 70.13 | 15.16 (66) | 359004 | 217.7 |
| repair | Qwen2.5-32B | 7775 [30451] | 0 | 4 [10] | 1.17 | 5.31 (66) | 14188 | 8.7 |
| repair | Qwen2.5-72B | 4559 [22516] | 0 | 3 [9] | 0.51 | 7.92 (66) | 6313 | 9.5 |
| repair | Qwen3.8-27B | 36281 [68556] | 33213 | 2 [4] | 0.37 | 299.98 (66) | 36739 | 301.6 |
| repair | Qwen3.5-397B-A17B | 6003 [43512] | 3716 | 2 [6] | 0.38 | 30.48 (66) | 10234 | 56.0 |
| repair | Qwen2.5-32B 4-bit | 7722 [23652] | 0 | 4 [9] | 1.26 | 5.12 (66) | 7805 | 5.3 |
| reasoning | Qwen2.5-7B | 930 [951] | 0 | 1 [1] | 0.36 | 1.46 (66) | 5130 | 9.0 |
| reasoning | Qwen2.5-32B | 965 [1004] | 0 | 1 [1] | 0.32 | 1.29 (66) | 4915 | 6.6 |
| reasoning | Qwen2.5-72B | 976 [1033] | 0 | 1 [1] | 0.22 | 3.41 (66) | None | None |
| reasoning | Qwen3.8-27B | 34978 [35771] | 33792 | 1 [1] | 0.19 | 305.28 (66) | 67939 | 593.0 |
| reasoning | Qwen3.5-397B-A17B | 10404 [15037] | 9254 | 1 [1] | 0.21 | 73.25 (66) | 349444 | 2454.2 |
| reasoning | Qwen2.5-32B 4-bit | 979 [992] | 0 | 1 [1] | 0.36 | 1.31 (66) | 5371 | 7.2 |

## G. Passing runs by regime, center cell


| capability | backbone | subsonic | transonic | supersonic |
|---|---|---|---|---|
| generation | Null-action | 0/24 | 0/24 | 0/18 |
| generation | Qwen2.5-7B | 0/24 | 0/24 | 0/18 |
| generation | Qwen2.5-32B | 19/24 | 14/24 | 10/18 |
| generation | Qwen2.5-72B | 22/24 | 17/24 | 12/18 |
| generation | Qwen3.8-27B | 13/24 | 5/24 | 6/18 |
| generation | Qwen3.5-397B-A17B | 20/24 | 15/24 | 13/18 |
| generation | Qwen2.5-32B 4-bit | 5/24 | 0/24 | 2/18 |
| repair | Null-action | 0/24 | 0/24 | 0/18 |
| repair | Qwen2.5-7B | 1/24 | 3/24 | 0/18 |
| repair | Qwen2.5-32B | 23/24 | 23/24 | 11/18 |
| repair | Qwen2.5-72B | 23/24 | 24/24 | 18/18 |
| repair | Qwen3.8-27B | 24/24 | 23/24 | 17/18 |
| repair | Qwen3.5-397B-A17B | 24/24 | 24/24 | 18/18 |
| repair | Qwen2.5-32B 4-bit | 24/24 | 24/24 | 18/18 |
| reasoning | Null-action | 3/24 | 3/24 | 6/18 |
| reasoning | Qwen2.5-7B | 3/24 | 6/24 | 3/18 |
| reasoning | Qwen2.5-32B | 0/24 | 6/24 | 7/18 |
| reasoning | Qwen2.5-72B | 0/24 | 0/24 | 0/18 |
| reasoning | Qwen3.8-27B | 14/24 | 10/24 | 10/18 |
| reasoning | Qwen3.5-397B-A17B | 2/24 | 0/24 | 0/18 |
| reasoning | Qwen2.5-32B 4-bit | 0/24 | 6/24 | 6/18 |

| capability | backbone | A-H | I-J | K-M | N+ |
|---|---|---|---|---|---|
| generation | Null-action | 0/12 | 0/18 | 0/18 | 0/18 |
| generation | Qwen2.5-7B | 0/12 | 0/18 | 0/18 | 0/18 |
| generation | Qwen2.5-32B | 6/12 | 12/18 | 12/18 | 13/18 |
| generation | Qwen2.5-72B | 10/12 | 15/18 | 13/18 | 13/18 |
| generation | Qwen3.8-27B | 4/12 | 8/18 | 4/18 | 8/18 |
| generation | Qwen3.5-397B-A17B | 8/12 | 12/18 | 14/18 | 14/18 |
| generation | Qwen2.5-32B 4-bit | 1/12 | 2/18 | 2/18 | 2/18 |
| repair | Null-action | 0/12 | 0/18 | 0/18 | 0/18 |
| repair | Qwen2.5-7B | 0/12 | 1/18 | 2/18 | 1/18 |
| repair | Qwen2.5-32B | 11/12 | 15/18 | 13/18 | 18/18 |
| repair | Qwen2.5-72B | 12/12 | 18/18 | 17/18 | 18/18 |
| repair | Qwen3.8-27B | 11/12 | 18/18 | 18/18 | 17/18 |
| repair | Qwen3.5-397B-A17B | 12/12 | 18/18 | 18/18 | 18/18 |
| repair | Qwen2.5-32B 4-bit | 12/12 | 18/18 | 18/18 | 18/18 |
| reasoning | Null-action | 0/12 | 6/18 | 6/18 | 0/18 |
| reasoning | Qwen2.5-7B | 0/12 | 9/18 | 0/18 | 3/18 |
| reasoning | Qwen2.5-32B | 0/12 | 7/18 | 6/18 | 0/18 |
| reasoning | Qwen2.5-72B | 0/12 | 0/18 | 0/18 | 0/18 |
| reasoning | Qwen3.8-27B | 6/12 | 10/18 | 9/18 | 9/18 |
| reasoning | Qwen3.5-397B-A17B | 0/12 | 1/18 | 0/18 | 1/18 |
| reasoning | Qwen2.5-32B 4-bit | 0/12 | 9/18 | 3/18 | 0/18 |

## H. How runs end, center cell (generation and repair)

| capability | backbone | pass | simulator budget | token budget | no change proposed | abstain | malformed | other fail | sim calls | reversed | reversed + timed out | runs with ≥1 reversed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| generation | Qwen2.5-7B | 0 | 15 | 0 | 3 | 47 | 0 | 1 | 235 | 199 | 143 | 56 |
| generation | Qwen2.5-32B | 43 | 23 | 0 | 0 | 0 | 0 | 0 | 510 | 30 | 29 | 3 |
| generation | Qwen2.5-72B | 51 | 4 | 0 | 11 | 0 | 0 | 0 | 297 | 0 | 0 | 0 |
| generation | Qwen3.8-27B | 24 | 0 | 42 | 0 | 0 | 0 | 0 | 107 | 0 | 0 | 0 |
| generation | Qwen3.5-397B-A17B | 48 | 0 | 18 | 0 | 0 | 0 | 0 | 187 | 0 | 0 | 0 |
| generation | Qwen2.5-32B 4-bit | 7 | 58 | 0 | 1 | 0 | 0 | 0 | 623 | 522 | 426 | 53 |
| repair | Qwen2.5-7B | 4 | 38 | 0 | 24 | 0 | 0 | 0 | 504 | 0 | 0 | 0 |
| repair | Qwen2.5-32B | 57 | 9 | 0 | 0 | 0 | 0 | 0 | 346 | 0 | 0 | 0 |
| repair | Qwen2.5-72B | 65 | 0 | 0 | 1 | 0 | 0 | 0 | 230 | 0 | 0 | 0 |
| repair | Qwen3.8-27B | 64 | 0 | 2 | 0 | 0 | 0 | 0 | 136 | 0 | 0 | 0 |
| repair | Qwen3.5-397B-A17B | 66 | 0 | 0 | 0 | 0 | 0 | 0 | 152 | 0 | 0 | 0 |
| repair | Qwen2.5-32B 4-bit | 66 | 0 | 0 | 0 | 0 | 0 | 0 | 263 | 0 | 0 | 0 |

## J. Diagnostics: distinct apogee predictions (seed 1, center); 7B abstention vs reversed designs; reversed designs in direct runs

- Qwen2.5-7B: 5 distinct values over 22 tasks; most frequent [(1200.0, 16), (1234.56, 3), (150.0, 1)]
- Qwen2.5-32B: 3 distinct values over 22 tasks; most frequent [(1200.0, 9), (2500.0, 9), (1500.0, 4)]
- Qwen2.5-72B: 2 distinct values over 22 tasks; most frequent [(12000.0, 16), (1200.0, 6)]
- Qwen3.8-27B: 21 distinct values over 22 tasks; most frequent [(392.0, 2), (552.0, 1), (905.0, 1)]
- Qwen3.5-397B-A17B: 21 distinct values over 22 tasks; most frequent [(1750.0, 2), (450.0, 1), (1500.0, 1)]
- Qwen2.5-32B 4-bit: 2 distinct values over 22 tasks; most frequent [(1200.0, 13), (2500.0, 9)]
- 7B abstaining generation runs: {'after reversed call that timed out': 20, 'after reversed call with flight data': 20, 'no reversed call': 7}
- gaiw-vllm-7b-direct generation (cluster node): {'runs': 66, 'calls': 11, 'reversed': 11, 'reversed_timed_out': 10, 'abstain': 55, 'fail': 11}
- gaiw-vllm-32b-direct generation (cluster node): {'runs': 66, 'calls': 66, 'reversed': 0, 'reversed_timed_out': 0, 'fail': 65, 'pass': 1}
- gaiw-vllm-72b-direct generation (cluster node): {'runs': 66, 'calls': 66, 'reversed': 0, 'reversed_timed_out': 0, 'fail': 66}
- gaiw-vllm-reasoning-direct generation (cluster node): {'runs': 66, 'calls': 66, 'reversed': 0, 'reversed_timed_out': 0, 'fail': 65, 'pass': 1}

## K. Accepted generation designs: drag coefficients set by the model (task generator draws 0.4-0.6); accepted repairs: fields changed

| backbone | cell | passes | both drag in 0.4-0.6 | any < 0.4 | any < 0.2 | any > 0.6 | drag changed between proposals | min | max |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-7B | L50k-S10 | 0 | 0 | 0 | 0 | 0 | 0 | None | None |
| Qwen2.5-7B | all | 1 | 0 | 0 | 0 | 1 | 1 | 0.6 | 0.8 |
- repair, Qwen2.5-7B: {'passes': 20, 'drag_changed': 0, 'inertia_changed': 10, 'mass_changed': 10}
| Qwen2.5-32B | L50k-S10 | 43 | 5 | 21 | 18 | 17 | 40 | 0.0006 | 1.8 |
| Qwen2.5-32B | all | 159 | 16 | 81 | 66 | 62 | 144 | 0.0006 | 1.85 |
- repair, Qwen2.5-32B: {'passes': 253, 'drag_changed': 0, 'inertia_changed': 0, 'mass_changed': 0}
| Qwen2.5-72B | L50k-S10 | 51 | 17 | 19 | 0 | 15 | 34 | 0.2 | 1.3 |
| Qwen2.5-72B | all | 217 | 74 | 89 | 3 | 54 | 144 | 0.05 | 1.3 |
- repair, Qwen2.5-72B: {'passes': 305, 'drag_changed': 0, 'inertia_changed': 3, 'mass_changed': 3}
| Qwen3.8-27B | L50k-S10 | 24 | 4 | 6 | 2 | 14 | 0 | 0.002 | 2.05 |
| Qwen3.8-27B | all | 123 | 21 | 29 | 10 | 73 | 26 | 0.002 | 2.05 |
- repair, Qwen3.8-27B: {'passes': 258, 'drag_changed': 40, 'inertia_changed': 16, 'mass_changed': 28}
| Qwen3.5-397B-A17B | L50k-S10 | 48 | 15 | 17 | 1 | 16 | 42 | 0.12 | 2.2 |
| Qwen3.5-397B-A17B | all | 208 | 61 | 78 | 5 | 69 | 183 | 0.12 | 2.2 |
- repair, Qwen3.5-397B-A17B: {'passes': 317, 'drag_changed': 0, 'inertia_changed': 12, 'mass_changed': 28}
| Qwen2.5-32B 4-bit | L50k-S10 | 7 | 0 | 5 | 3 | 2 | 4 | 0.07 | 0.9 |
| Qwen2.5-32B 4-bit | all | 36 | 0 | 23 | 18 | 13 | 28 | 0.03 | 1.8 |
- repair, Qwen2.5-32B 4-bit: {'passes': 302, 'drag_changed': 0, 'inertia_changed': 0, 'mass_changed': 0}
