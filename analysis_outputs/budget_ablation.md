### sweep: llm_tokens (fixed simulator_calls=10)

| capability | agent_id | budget → pass rate (n, budget-exceeded) |
|---|---|---|
| generation | gaiw-vllm-32b | 10000: 0.12 (66, 58); 50000: 0.65 (66, 23); 100000: 0.65 (66, 23) |
| generation | gaiw-vllm-32b-direct | 10000: — (0); 50000: 0.02 (66, 0); 100000: — (0) |
| generation | gaiw-vllm-32b-int4 | 10000: 0.06 (66, 62); 50000: 0.11 (66, 58); 100000: 0.15 (66, 56) |
| generation | gaiw-vllm-72b | 10000: 0.39 (66, 30); 50000: 0.77 (66, 4); 100000: 0.77 (66, 4) |
| generation | gaiw-vllm-72b-direct | 10000: — (0); 50000: 0.00 (66, 0); 100000: — (0) |
| generation | gaiw-vllm-7b | 10000: 0.00 (66, 20); 50000: 0.00 (66, 16); 100000: 0.00 (66, 16) |
| generation | gaiw-vllm-7b-direct | 10000: — (0); 50000: 0.00 (66, 0); 100000: — (0) |
| generation | gaiw-vllm-qwen3.8-27b | 10000: 0.00 (66, 66); 50000: 0.36 (66, 42); 100000: 0.77 (66, 15) |
| generation | gaiw-vllm-reasoning | 10000: 0.02 (66, 65); 50000: 0.73 (66, 18); 100000: 0.95 (66, 3) |
| generation | gaiw-vllm-reasoning-direct | 10000: — (0); 50000: 0.02 (66, 0); 100000: — (0) |
| generation | null-action | 10000: 0.00 (66, 0); 50000: 0.00 (66, 0); 100000: 0.00 (66, 0) |
| reasoning | gaiw-vllm-32b | 10000: 0.20 (66, 0); 50000: 0.20 (66, 0); 100000: 0.20 (66, 0) |
| reasoning | gaiw-vllm-32b-int4 | 10000: 0.18 (66, 0); 50000: 0.18 (66, 0); 100000: 0.18 (66, 0) |
| reasoning | gaiw-vllm-72b | 10000: 0.00 (66, 0); 50000: 0.00 (66, 0); 100000: 0.00 (66, 0) |
| reasoning | gaiw-vllm-7b | 10000: 0.18 (66, 0); 50000: 0.18 (66, 0); 100000: 0.18 (66, 0) |
| reasoning | gaiw-vllm-qwen3.8-27b | 10000: 0.00 (66, 34); 50000: 0.52 (66, 0); 100000: 0.52 (66, 0) |
| reasoning | gaiw-vllm-reasoning | 10000: 0.02 (66, 1); 50000: 0.03 (66, 0); 100000: 0.03 (66, 0) |
| reasoning | null-action | 10000: 0.18 (66, 0); 50000: 0.18 (66, 0); 100000: 0.18 (66, 0) |
| repair | gaiw-vllm-32b | 10000: 0.56 (66, 29); 50000: 0.86 (66, 9); 100000: 0.86 (66, 9) |
| repair | gaiw-vllm-32b-direct | 10000: — (0); 50000: 0.08 (66, 0); 100000: — (0) |
| repair | gaiw-vllm-32b-int4 | 10000: 0.70 (66, 20); 50000: 1.00 (66, 0); 100000: 1.00 (66, 0) |
| repair | gaiw-vllm-72b | 10000: 0.79 (66, 14); 50000: 0.98 (66, 0); 100000: 0.98 (66, 0) |
| repair | gaiw-vllm-72b-direct | 10000: — (0); 50000: 0.36 (66, 0); 100000: — (0) |
| repair | gaiw-vllm-7b | 10000: 0.03 (66, 50); 50000: 0.06 (66, 38); 100000: 0.06 (66, 38) |
| repair | gaiw-vllm-7b-direct | 10000: — (0); 50000: 0.00 (66, 0); 100000: — (0) |
| repair | gaiw-vllm-qwen3.8-27b | 10000: 0.00 (66, 66); 50000: 0.97 (66, 2); 100000: 1.00 (66, 0) |
| repair | gaiw-vllm-reasoning | 10000: 0.82 (66, 12); 50000: 1.00 (66, 0); 100000: 1.00 (66, 0) |
| repair | gaiw-vllm-reasoning-direct | 10000: — (0); 50000: 0.79 (66, 0); 100000: — (0) |
| repair | null-action | 10000: 0.00 (66, 0); 50000: 0.00 (66, 0); 100000: 0.00 (66, 0) |

### sweep: simulator_calls (fixed llm_tokens=50000)

| capability | agent_id | budget → pass rate (n, budget-exceeded) |
|---|---|---|
| generation | gaiw-vllm-32b | 5: 0.21 (66, 52); 10: 0.65 (66, 23); 20: 0.77 (66, 15) |
| generation | gaiw-vllm-32b-direct | 5: — (0); 10: 0.02 (66, 0); 20: — (0) |
| generation | gaiw-vllm-32b-int4 | 5: 0.03 (66, 62); 10: 0.11 (66, 58); 20: 0.20 (66, 51) |
| generation | gaiw-vllm-72b | 5: 0.53 (66, 19); 10: 0.77 (66, 4); 20: 0.82 (66, 1) |
| generation | gaiw-vllm-72b-direct | 5: — (0); 10: 0.00 (66, 0); 20: — (0) |
| generation | gaiw-vllm-7b | 5: 0.00 (66, 20); 10: 0.00 (66, 16); 20: 0.02 (66, 14) |
| generation | gaiw-vllm-7b-direct | 5: — (0); 10: 0.00 (66, 0); 20: — (0) |
| generation | gaiw-vllm-qwen3.8-27b | 5: 0.36 (66, 42); 10: 0.36 (66, 42); 20: 0.36 (66, 42) |
| generation | gaiw-vllm-reasoning | 5: 0.73 (66, 18); 10: 0.73 (66, 18); 20: 0.73 (66, 18) |
| generation | gaiw-vllm-reasoning-direct | 5: — (0); 10: 0.02 (66, 0); 20: — (0) |
| generation | null-action | 5: 0.00 (66, 0); 10: 0.00 (66, 0); 20: 0.00 (66, 0) |
| reasoning | gaiw-vllm-32b | 5: 0.20 (66, 0); 10: 0.20 (66, 0); 20: 0.20 (66, 0) |
| reasoning | gaiw-vllm-32b-int4 | 5: 0.18 (66, 0); 10: 0.18 (66, 0); 20: 0.20 (66, 0) |
| reasoning | gaiw-vllm-72b | 5: 0.00 (66, 0); 10: 0.00 (66, 0); 20: 0.00 (66, 0) |
| reasoning | gaiw-vllm-7b | 5: 0.18 (66, 0); 10: 0.18 (66, 0); 20: 0.18 (66, 0) |
| reasoning | gaiw-vllm-qwen3.8-27b | 5: 0.50 (66, 0); 10: 0.52 (66, 0); 20: 0.52 (66, 0) |
| reasoning | gaiw-vllm-reasoning | 5: 0.03 (66, 0); 10: 0.03 (66, 0); 20: 0.03 (66, 0) |
| reasoning | null-action | 5: 0.18 (66, 0); 10: 0.18 (66, 0); 20: 0.18 (66, 0) |
| repair | gaiw-vllm-32b | 5: 0.59 (66, 27); 10: 0.86 (66, 9); 20: 0.95 (66, 3) |
| repair | gaiw-vllm-32b-direct | 5: — (0); 10: 0.08 (66, 0); 20: — (0) |
| repair | gaiw-vllm-32b-int4 | 5: 0.88 (66, 8); 10: 1.00 (66, 0); 20: 1.00 (66, 0) |
| repair | gaiw-vllm-72b | 5: 0.88 (66, 8); 10: 0.98 (66, 0); 20: 0.98 (66, 0) |
| repair | gaiw-vllm-72b-direct | 5: — (0); 10: 0.36 (66, 0); 20: — (0) |
| repair | gaiw-vllm-7b | 5: 0.06 (66, 43); 10: 0.06 (66, 38); 20: 0.09 (66, 29) |
| repair | gaiw-vllm-7b-direct | 5: — (0); 10: 0.00 (66, 0); 20: — (0) |
| repair | gaiw-vllm-qwen3.8-27b | 5: 0.97 (66, 2); 10: 0.97 (66, 2); 20: 0.97 (66, 2) |
| repair | gaiw-vllm-reasoning | 5: 0.98 (66, 1); 10: 1.00 (66, 0); 20: 1.00 (66, 0) |
| repair | gaiw-vllm-reasoning-direct | 5: — (0); 10: 0.79 (66, 0); 20: — (0) |
| repair | null-action | 5: 0.00 (66, 0); 10: 0.00 (66, 0); 20: 0.00 (66, 0) |
