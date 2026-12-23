# Verification Receipts (`release-v1`)

This directory holds signed `tensorfold-recipe-kit` verification receipts for the unified `release-v1`
engine tree (`0eea3aedaccf9455678222b5c932bb77f5c40354`) across both shipped targets:

- `gb10x1/` — 1x NVIDIA DGX Spark (`sm_121`, CUDA)
- `r9700x1/` — 1x AMD Radeon AI PRO R9700 (`gfx1201`, HIP)

Expected receipt kinds per target:

- `gate-*.json` — `recipe gate` (conformance, hashes, cache parity, nondeterminism, canary, MMLU-200, grounded, tools, long-context)
- `bench-*.json` — `recipe bench` (ABBA decode & concurrency)
- `betterbench-*.json` — `recipe betterbench` (single-stream decode, concurrency scaling, prefill depth sweep)
- `coding-acceptance-*.json` — `run_coding_acceptance.sh` (Gates A–D)
- `soak-*.json` — `recipe soak` (30-minute mixed-traffic stability)
- `roofline-*.json` — `recipe roofline-probe` (hardware DRAM/L2/tensor ceilings)

After placing signed `release-v1` JSON receipts here, regenerate the automated results tables in both READMEs and verify:

```sh
recipe results receipts/ --write README.md
recipe results receipts/ --write recipes/muse-glimmer-nvfp4/README.md
recipe results receipts/ --check README.md
recipe results receipts/ --check recipes/muse-glimmer-nvfp4/README.md
```
