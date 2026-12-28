# Verification Receipts (`release-v3` + Cold-Start & 210W/300W Consistency)

This directory holds sanitized verification receipt bundles for the unified TensorFold
engine series (`release-v3` full gate/soak/prefill/decode verification at commit `059f314160`,
tree `2bad793ef6de945f58e50a2d9ac04a915db95631`, plus cold-start speedup, calibration consistency,
and 300W-vs-210W power-cap receipts for patches `0160`–`0161` at commit `4417d63e1f`, tree
`4a4798f7abaf7c3dc33721b490588df9f4a873ea`) across both shipped targets:

- [`gb10x1/`](gb10x1/) — 1x NVIDIA DGX Spark (`sm_121`, CUDA)
- [`r9700x1/`](r9700x1/) — 1x AMD Radeon AI PRO R9700 (`gfx1201`, HIP)

## `tensorfold-recipe-kit` schema-1 receipts (`recipe results`)

- `gb10x1/gate-default.json` — `recipe gate` (**9/9 PASS**: conformance, hashes 12/12, cache parity, long-context 262K/460.8K, nondeterminism 16/16, canary 3/3, MMLU-200 182/200, grounded 17/17 + 0/13 fabricated, tools 8/8)
- `gb10x1/soak.json` — `recipe soak` (**STABLE**, 30 min, 4 workers: **7 probes, 616 requests, 0 errors, 0 check fails**, constant probe hashes `9304b6c5a325` / `423ee4167591`, `cache_parity` PASS, `memory_min_gib: 13.03 GiB`, `temp_max_c: 84.0 C`)
- `r9700x1/gate.json` — `recipe gate` (**9/9 PASS**: conformance, hashes 12/12, cache parity, long-context 262K/460.8K, nondeterminism 16/16, canary 3/3, MMLU-200 178/200, grounded 17/17 + 0/13 fabricated, tools 8/8)
- `r9700x1/soak.json` — `recipe soak` (**STABLE**, 30 min, 4 workers: **7 probes, 900 requests, 0 errors, 0 check fails**, constant probe hashes `26d3f3e6c652` / `a9cc31a02596`, `cache_parity` PASS, `memory_min_gib: 1.05 GiB`, `temp_max_c: 96.0 C`)

Regenerate and verify the automated results tables in both READMEs from the schema-1 kit receipts:

```sh
recipe results receipts/*/gate*.json receipts/*/soak*.json --write README.md
recipe results receipts/*/gate*.json receipts/*/soak*.json --write recipes/muse-glimmer-nvfp4/README.md
recipe results receipts/*/gate*.json receipts/*/soak*.json --check README.md
recipe results receipts/*/gate*.json receipts/*/soak*.json --check recipes/muse-glimmer-nvfp4/README.md
```

## Supplementary `release-v3` verification bundles

Each target directory also includes sanitized build, kernel contract (Gates 1–5, 0 limit problems, 0 spills),
exactness (`drafted == plain`, `x16 == solo`, two-boot hash parity, vision, structured output), NVMe cold-restart
restore, coding-workflow acceptance (`coding-acceptance.json`, Gates A–D), OpenCode/prompt-cache/vision torture
(`opencode-torture.json`, including real `opencode` CLI v1.18.31 on `gb10x1` and cold-restart NVMe restore on both),
clean cold prefill (`4K`/`32K`/`106K`/`450K–460K`), decode (`x1`/`x16` greedy + sampled), 228-item quality suite,
and summary JSON receipts:

- `gb10x1/`: `summary.json`, `build.json`, `contracts.json`, `exactness.json`, `nvme_restore.json`, `gate-default.json`, `soak.json`, `coding-acceptance.json`, `opencode-torture.json`, `prefill.json`, `decode.json`, `quality_suite.json`, `coldstart.json`
- `r9700x1/`: `summary.json`, `build-and-contracts.json`, `exactness-and-nvme.json`, `gate.json`, `soak.json`, `coding-acceptance.json`, `opencode-torture.json`, `prefill-clean.json`, `decode-clean.json`, `quality-suite.json`, `coldstart.json`, `coldstart-consistency.json`, `power-300w-vs-210w.json`

## Cold-Start, Calibration Consistency & Power-Cap Receipts (`0160`–`0161`)

- `gb10x1/coldstart.json` — DGX Spark cold (`54.73s -> 18.15s`, `3.02x`) and warm (`51.54s -> 10.88s`, `4.74x`) startup benchmark with bit-identical text/vision SHAs and post-boot prefill/decode parity.
- `r9700x1/coldstart.json` — R9700 cold (`191.54s -> 9.38s`, `20.42x`) and warm (`201.01s -> 5.36s`, `37.48x`) startup benchmark with bit-identical text/vision SHAs.
- `r9700x1/coldstart-consistency.json` — R9700 multi-trial startup consistency across `release-v3` (`0159`), cold-start opt (`0160`), and calibration consistency fix (`0161`, N=10 cold + N=3 warm each at `210W` and `300W`): `10.45s` median (CV `0.74%`, 0 inversions) at `210W` and `9.71s` median (CV `0.56%`, 0 inversions) at `300W`, all 100% bit-identical (`abfb63e8f3847b95`).
- `r9700x1/power-300w-vs-210w.json` — Full same-GPU `300W` vs `210W` power-cap benchmark across 18 workloads (cold prefill `4K`–`460K`, `x1` decode, `x16` greedy/sampled decode) with power/clock/thermal telemetry and 100% `t=0` bit-exactness across all 8 deterministic cells.
