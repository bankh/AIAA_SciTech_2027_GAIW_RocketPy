# Saved generation designs re-simulated with the task's drag (no model calls)

## Accepted designs (final design of each passing run)

| backbone | cell | accepted | pass again as saved | pass with task drag | pass with task drag and inertia | tasks (of 22) with a pass under task drag and inertia |
|---|---|---|---|---|---|---|
| Qwen2.5-7B | L50k-S10 | 0 | 0 | 0 | 0 | 0 |
| Qwen2.5-7B | L10k-S10 | 0 | 0 | 0 | 0 | 0 |
| Qwen2.5-7B | L100k-S10 | 0 | 0 | 0 | 0 | 0 |
| Qwen2.5-7B | L50k-S5 | 0 | 0 | 0 | 0 | 0 |
| Qwen2.5-7B | L50k-S20 | 1 | 1 | 0 | 0 | 0 |
| Qwen2.5-32B | L50k-S10 | 43 | 43 | 2 | 2 | 2 |
| Qwen2.5-32B | L10k-S10 | 8 | 8 | 1 | 1 | 1 |
| Qwen2.5-32B | L100k-S10 | 43 | 43 | 2 | 2 | 2 |
| Qwen2.5-32B | L50k-S5 | 14 | 14 | 1 | 1 | 1 |
| Qwen2.5-32B | L50k-S20 | 51 | 51 | 2 | 2 | 2 |
| Qwen2.5-72B | L50k-S10 | 51 | 51 | 16 | 16 | 8 |
| Qwen2.5-72B | L10k-S10 | 26 | 26 | 9 | 9 | 6 |
| Qwen2.5-72B | L100k-S10 | 51 | 51 | 16 | 16 | 8 |
| Qwen2.5-72B | L50k-S5 | 35 | 35 | 11 | 11 | 8 |
| Qwen2.5-72B | L50k-S20 | 54 | 54 | 17 | 17 | 8 |
| Qwen3.8-27B | L50k-S10 | 24 | 24 | 3 | 3 | 3 |
| Qwen3.8-27B | L10k-S10 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.8-27B | L100k-S10 | 51 | 51 | 7 | 7 | 5 |
| Qwen3.8-27B | L50k-S5 | 24 | 24 | 3 | 3 | 3 |
| Qwen3.8-27B | L50k-S20 | 24 | 24 | 3 | 3 | 3 |
| Qwen3.5-397B-A17B | L50k-S10 | 48 | 48 | 12 | 12 | 8 |
| Qwen3.5-397B-A17B | L10k-S10 | 1 | 1 | 1 | 1 | 1 |
| Qwen3.5-397B-A17B | L100k-S10 | 63 | 63 | 13 | 13 | 9 |
| Qwen3.5-397B-A17B | L50k-S5 | 48 | 48 | 12 | 12 | 8 |
| Qwen3.5-397B-A17B | L50k-S20 | 48 | 48 | 12 | 12 | 8 |
| Qwen2.5-32B 4-bit | L50k-S10 | 7 | 7 | 1 | 1 | 1 |
| Qwen2.5-32B 4-bit | L10k-S10 | 4 | 4 | 2 | 2 | 1 |
| Qwen2.5-32B 4-bit | L100k-S10 | 10 | 10 | 0 | 0 | 0 |
| Qwen2.5-32B 4-bit | L50k-S5 | 2 | 2 | 0 | 0 | 0 |
| Qwen2.5-32B 4-bit | L50k-S20 | 13 | 13 | 0 | 0 | 0 |

## Center cell: runs in which at least one proposed geometry passes with the task's drag and inertia

Every simulated proposal of every center-cell generation run (reversed designs skipped: they do not fly).

| backbone | runs | passing runs as scored | runs with a proposal that passes under task drag and inertia | of which scored as fails | tasks (of 22) | proposals re-simulated | same, proposals within the token budget only | tasks (of 22) within budget |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-7B | 66 | 0 | 2 | 2 | 2 | 21 | 2 | 2 |
| Qwen2.5-32B | 66 | 43 | 5 | 2 | 5 | 465 | 5 | 5 |
| Qwen2.5-72B | 66 | 51 | 19 | 2 | 9 | 274 | 19 | 9 |
| Qwen3.8-27B | 66 | 24 | 10 | 7 | 7 | 106 | 4 | 4 |
| Qwen3.5-397B-A17B | 66 | 48 | 16 | 2 | 10 | 179 | 16 | 10 |
| Qwen2.5-32B 4-bit | 66 | 7 | 1 | 0 | 1 | 101 | 1 | 1 |

## Center cell: first proposal inside GAIW and the direct prompt, re-simulated with the task's drag and inertia

| agent | runs with a simulated proposal | passes | passes within the token budget | tasks (of 22) |
|---|---|---|---|---|
| Qwen2.5-7B | 66 | 0 | 0 | 0 |
| Qwen2.5-32B | 66 | 2 | 2 | 2 |
| Qwen2.5-72B | 66 | 6 | 6 | 3 |
| Qwen3.8-27B | 66 | 4 | 4 | 4 |
| Qwen3.5-397B-A17B | 66 | 5 | 5 | 5 |
| Qwen2.5-32B 4-bit | 66 | 1 | 1 | 1 |
| gaiw-vllm-7b-direct | 11 | 0 | | |
| gaiw-vllm-32b-direct | 66 | 6 | | |
| gaiw-vllm-72b-direct | 66 | 6 | | |
| gaiw-vllm-reasoning-direct | 66 | 5 | | |
