# Agentic Aerospace Engineering Design Case Study Using GenAI Workbench

Supporting data for the paper of the same title, AIAA SciTech 2027 Forum.

This repository holds the task cards, the prompts, the run logs, the analysis outputs, and one example script behind the results in the paper. Every pass count, budget curve, and cost figure in the paper can be traced to a file here.

## Contents

| Folder | What it holds |
| --- | --- |
| `task_cards/` | The 66 task cards of the evaluation, 22 for each capability (reasoning, generation, repair), in YAML. |
| `prompts/` | The system message, the design format given to the generator, and one rendered prompt for each role. |
| `run_logs/` | One folder per configuration with a record of every run and the full trace of every run. |
| `analysis_outputs/` | The tables computed from the run logs, in Markdown and JSON. |
| `examples/` | A standalone RocketPy script that simulates the reference design of the example task in the appendix of the paper. |

## Task cards

A file name gives the capability, the Mach band, the motor class, and the geometry class, for example `gen-subsonic-ah-standard-001.yaml`.

| Prefix | Capability | Task |
| --- | --- | --- |
| `rsn-` | Reasoning | Predict the apogee of a complete design without the simulator. |
| `gen-` | Generation | Produce an airframe that meets a specification with a fixed motor. |
| `rep-` | Repair | Modify a design whose static margin was pushed below the minimum. |

Each card states the inputs, the expected outputs, the simulator used for verification, the metrics, and the pass rule.

In the task cards, `oracle` is the verifier of the paper and `adjudication_rule` is the pass rule. In the records, the reason `adjudication rule satisfied` means that the pass rule was met.

## Prompts

| File | Role |
| --- | --- |
| `system_message.txt` | The system message that begins every model call. |
| `design_format.txt` | The description of the design block given to the generator. |
| `example_reasoning_prompt.txt` | Apogee prediction, one model call. |
| `example_planner_prompt_generation.txt`, `example_planner_prompt_repair.txt` | The planner's call. |
| `example_generator_prompt_generation.txt`, `example_generator_prompt_repair.txt` | The generator's first call. Later calls add the last three attempts with their measurements. |
| `critic_prompt_template.txt` | The critic's call, with placeholders for the measurements. |
| `example_direct_prompt_generation.txt` | The direct prompt, which is the generator's call without a plan. |

The examples are rendered for one subsonic K-M task of each capability. Text in angle brackets is a placeholder.

## Run logs

| Folder | Configuration | Runs |
| --- | --- | --- |
| `Null-action` | Fixed program that calls no language model | 990 |
| `Qwen2.5-7B` | Qwen2.5-7B-Instruct | 990 |
| `Qwen2.5-32B` | Qwen2.5-32B-Instruct | 990 |
| `Qwen2.5-72B` | Qwen2.5-72B-Instruct | 990 |
| `Qwen2.5-32B-4bit` | Qwen2.5-32B-Instruct, 4-bit export | 990 |
| `Qwen3.8-27B` | Qwen3.8-27B | 990 |
| `Qwen3.5-397B-A17B` | Qwen3.5-397B-A17B | 990 |
| `Qwen2.5-7B-direct`, `Qwen2.5-32B-direct`, `Qwen2.5-72B-direct`, `Qwen3.5-397B-A17B-direct` | Direct prompting, generation and repair, center cell | 132 each |

A full grid is 66 tasks, 3 seeds, and 5 budget cells. The six model configurations account for 5,940 runs.

### Configuration names

The records and the analysis outputs identify each configuration by the `agent_id` of its runs.

| Folder | `agent_id` | Name in the paper |
| --- | --- | --- |
| `Null-action` | `null-action` | Null-action floor |
| `Qwen2.5-7B` | `gaiw-vllm-7b` | Qwen2.5-7B |
| `Qwen2.5-32B` | `gaiw-vllm-32b` | Qwen2.5-32B |
| `Qwen2.5-72B` | `gaiw-vllm-72b` | Qwen2.5-72B |
| `Qwen2.5-32B-4bit` | `gaiw-vllm-32b-int4` | Qwen2.5-32B, 4-bit |
| `Qwen3.8-27B` | `gaiw-vllm-qwen3.8-27b` | Qwen3.8-27B |
| `Qwen3.5-397B-A17B` | `gaiw-vllm-reasoning` | Qwen3.5-397B-A17B |
| `Qwen2.5-7B-direct`, `Qwen2.5-32B-direct`, `Qwen2.5-72B-direct`, `Qwen3.5-397B-A17B-direct` | `gaiw-vllm-7b-direct`, `gaiw-vllm-32b-direct`, `gaiw-vllm-72b-direct`, `gaiw-vllm-reasoning-direct` | Direct prompt on the same backbone |

Each folder holds two files.

- `records.jsonl` has one line per run with the task, the seed, the budget cell, the outcome, the reason the run ended, the metric results, and the measured cost (tokens, simulator calls, simulator time, GPU energy).
- `traces.tar.gz` has one JSON file per run with every role's turns, every model completion, every simulator call with its arguments and result, and every verdict. The field `trace_path` in a record gives the path of its trace inside the archive.

### Budget cells

| Label | LLM-token budget | Simulator-call budget |
| --- | --- | --- |
| `L50k-S10` | 50,000 | 10 (center cell) |
| `L10k-S10` | 10,000 | 10 |
| `L100k-S10` | 100,000 | 10 |
| `L50k-S5` | 50,000 | 5 |
| `L50k-S20` | 50,000 | 20 |

### Scoring

The outcomes in `records.jsonl` apply the token budget as a hard limit. A run whose total tokens exceed the budget of its cell is a failure with the reason code `budget_exceeded`, even when the turn in progress completed the task. A model reply that holds no usable design or plan is scored as a failure of the model.

### Turn limit

The field `budget_cell.max_turns` gives the turn limit of a run. It is twice the simulator-call budget of the cell (10, 20, or 40). The generation and repair runs of Qwen2.5-7B, Qwen2.5-72B, and the 4-bit export in the `L10k-S10` and `L50k-S5` cells were made before this field was recorded. Those generation and repair runs ran under the earlier fixed limit of eight turns that Section III.E of the paper describes. No run in those cells has more than eight iterations, and the one run there that ended at the limit carries the reason `max_turns 8 exhausted`. A reasoning run is a single model call, and the reasoning runs of these three configurations carry no turn limit.

### GPU energy of Qwen2.5-7B

Every run of Qwen2.5-7B carries an energy value. As Section V.H of the paper states, 264 of these runs are excluded from the energy totals, because the power meter read an idle GPU for part of that session. They are all 198 runs of the `L50k-S5` cell and the 66 reasoning runs of the `L50k-S20` cell, including the runs whose readings look normal. Section E of `supplementary_analyses.md` counts the runs whose mean power over the model calls is under 40 W. Of the 123 runs it lists, 122 are among the 264 excluded runs, and one is a generation run of the `L10k-S10` cell (`gen-subsonic-nplus-standard-002`, seed 3). That run is counted in the energy totals; its recorded value is about 1 kJ, and it affects no table in the paper.

## Analysis outputs

| File | Content | In the paper |
| --- | --- | --- |
| `pass_counts_and_costs.md`, `.json` | Pass rates and mean costs by capability, configuration, and budget cell | Table 3 |
| `budget_ablation.md`, `.json`, `fig_budget_ablation.pdf` | Pass rate against each budget | Table 3, Fig. 2 |
| `..._turn_may_finish` versions of the two above | The same counts when a turn in progress may finish past the token budget | Counts in parentheses in Table 3 |
| `supplementary_analyses.md`, `.json` | The declared apogee limit in repair, first proposal against final outcome, direct prompting, how runs end, reversed geometry, results by Mach band, measured consumption, intervals over tasks | Section V.C, Tables 4, 6, 7, and 8 |
| `drag_audit.md`, `.json`, `drag_audit_first_proposal.json` | Accepted generation designs simulated again with the task's drag coefficients and inertia | Table 5, Section V.D |
| `budget_grid.json` | The five budget cells of the grid | Section III.E |

The heading of `supplementary_analyses.md` counts 6,930 records, which are the 5,940 model runs and the 990 null-action runs. Section I of that file also covers the 528 direct-prompt runs.

## Example

`examples/rocketpy_reference_design.py` is the script printed in the appendix of the paper. It simulates the reference design of the subsonic K-M example task (`rsn-subsonic-km-standard-001`) with RocketPy alone, with no model and no workbench, and prints the quantities that the pass rules use.

```
pip install rocketpy==1.12.1
python examples/rocketpy_reference_design.py
```

Expected output:

```
apogee above launch site     762.2 m
time to apogee               13.33 s
peak Mach number             0.349
rail-exit velocity           26.62 m/s
static margin at ignition     1.86 cal
dry mass                     36.38 kg
```

The runs of Qwen2.5-72B on this task that the appendix reports (Table 9, Fig. 3) are the seed 2 traces of `rsn-`, `gen-`, and `rep-subsonic-km-standard-001` in `run_logs/Qwen2.5-72B/traces.tar.gz`, under `traces/L50k-S10/`.

## Verifier

Every run was verified with RocketPy 1.12.1.

## Cite

Please cite the following paper if you use this data in your work.

```
@inproceedings{Bank2027GAIW,
  author    = {Sinan Bank and Daniel R. Herber},
  title     = {Agentic Aerospace Engineering Design Case Study Using GenAI Workbench},
  booktitle = {AIAA SciTech 2027 Forum},
  year      = {2027},
  publisher = {American Institute of Aeronautics and Astronautics},
}
```

## License

Copyright (c) 2026 Hasan Sinan Bank. All rights reserved.

The contents of this repository are provided for **educational purposes only**, which are teaching, study, and non-commercial academic research. Results, figures, and short excerpts derived from them may be published in academic work that cites the paper. No commercial use, redistribution, or distribution of modified versions is permitted without prior written consent from the copyright holder, apart from what GitHub's Terms of Service grant to users of a public repository. The contents are provided "as is", without warranty of any kind, and may contain errors. The full terms are in the `LICENSE` file.
