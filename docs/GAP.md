# GAP: Muse-Glimmer-1.5-30B NVFP4 on one DGX Spark (GB10)

Status: roof model from the checkpoint's safetensors headers and the measured GB10 ceilings
(hardware roofline probe: DRAM 236.3 GB/s, BF16 86.8 TFLOPS, L2 7,155 GB/s (m), probed while builds
loaded the CPU; FP4/FP8 mma rates not probed by the kit yet); "ours" pending the NVFP4 CUDA loader. Every number here is marked measured (m) or estimate (est.).

## Cost model (from the checkpoint, rev `10be8b0a`)

| Family | Format | Bytes a decoded token | GFLOP a prefill token |
| --- | --- | --- | --- |
| FFN gate/up/down, 52 layers | NVFP4 (W4A4 capable, g16 FP8 scales) | 11.663 GB | 41.46 |
| Attention q/k/v/o + output gate, 52 layers | W4A16 NVFP4 | 2.492 GB | 8.86 |
| LM head (202,048 rows) | W4A16 NVFP4 | 0.757 GB | 2.69 (last row only in prefill) |
| Norms | BF16 | 0.003 GB | - |
| **Decode total** | | **14.914 GB** + KV | |

KV a token (BF16): 13 global layers x 2 KV heads x 128 x 2 (K,V) x 2 B = 13,312 B; the 39 sliding layers keep a
2,048-token ring (about 2 MiB a stream each). 1M tokens of global KV = 13.96 GB a stream in BF16, 3.5 GB at NVFP4.

## Roof per headline cell (est. until the probe lands)

Decode roof = bytes a token / attainable DRAM GB/s (GB10: 273 spec, ~230 attainable in steady-state streaming).
Prefill roof = GFLOP a token / tensor TFLOPS (BF16 ~110 measured elsewhere; FP4 mma.sync rate pending the probe).

| Cell | Ours | Best public | Roof | % of roof |
| --- | --- | --- | --- | --- |
| decode.code.x1 | 13.53 (73.9 ms, 85%) | 16.0 EXL3 4bpw Hyperflare; 13.3 llama.cpp Q4_K | 15.8 tok/s (63.1 ms, 236.3 GB/s m) | - |
| decode.chat.x1 | 13.65 (85%) | 16.0 EXL3 4bpw (Hyperflare) | 15.8 tok/s (63.1 ms) | - |
| decode.code.x1.spec | 64.5 (DFlash-2 NVFP4 drafter) | 76.7 code / 148.6 tool (vLLM Opt5a, NVFP4 drafter); TF #10478 44.6 | accepted/round x 15.8 (not capped by plain roof) | - |
| decode.code.x16 | 164.4 agg plain; 161.5 drafted | 852.9 agg drafted (vLLM Opt5a) | compute-bound: ~16 x 15.8 if weights read once a step | - |
| cold.8192 | 987 @4K, 1,056 @12K | 1,088 EXL3 4bpw (Hyperflare) | ~1,700 tok/s all-BF16 at 86.8 TFLOPS (m); public 2,142 beats it, so FP4 mma is the real prefill roof (rate to probe) | - |
| cold.32768 | 977 @44K | 2,142 @27K SGLang cuDNN NVFP4 | attention adds ~0.8 GFLOP/token at 32K (13 global layers) | - |
| cold.131072 | 816 @126K (154.6 s) | see FIELD.md | fits: weights 17.4 GB + 1.7 GB KV | - |

## Levers in order (big first, largest impact first)

1. NVFP4 ModelOpt loader + W4A16 GEMV on CUDA (upstream loads BF16 only: 60 GB/token, ~3.8 tok/s roof).
2. DFlash-2 drafter (Track 2): the model card ships NVFP4 W4A16 drafter heads.
3. Prefill: FFN through FP4 mma on sm_121 if it beats BF16 dequant GEMM in situ (verify in situ).
4. Global-layer KV in NVFP4 as the card specifies, for 1M context x several streams.

## Baseline receipts (2026-12-19, one GB10, plain decode, no drafter)

Engine: upstream d393119b + PR #10478 (9bde6a58), binary md5 282973d2e6ffa89d486e0feb5931bac9. Decode: the engine's
`tools/bench_openai.py`, 256 tokens, T=0, two reps. Prefill: one cold streamed request a size, max_tokens 1, wall time.
Concurrency: N parallel chat requests of 256 tokens, T=0, ignore_eos. 1M context with 16 streams is admitted (the KV
pool holds 6 streams at the full window). Tool calling: an OpenAI `tools` request returned a well-formed call.
These are ad hoc runs; kit receipts (`recipe bench`, `gate`, `soak`) replace them as they land.

## Drafted decode (2026-12-20, one GB10)

Engine: d393119b + PR #10478 + Track 2's 0002-0008 (tree b822bf1d), drafter
`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` rev 29586efd. bench_openai T=0, 256 tokens: code 64.5, chat 44.0
tok/s; chat x1/x4/x16 aggregate 38.9 / 83.7 / 161.5. Greedy and five sampled hashes equal plain decode on both
prompts. Best public single-Spark drafted: 76.7 code (vLLM Opt5a, k=15) → 84% of it; gap work in Track 2.

## Unified default (2026-12-22, one GB10, CUDA tree 30676f97)

460,800-token window, 16 streams, `i8_wht` global KV, DFlash-2, vision, 16 GiB RAM and NVMe prompt cache. nvcc 13.0.
"Before" is the BF16-dequant prompt attention on the same i8_wht cache. All rows measured.

| Cold prompt tokens | Before, tok/s | INT8 mma on the stored codes, tok/s | Method |
| --- | --- | --- | --- |
| 4,125 / 32,823 | 2,478 / 2,166 | 2,502 / 2,208 (noise) | same-host ABBA, 1 stream, no drafts |
| 65,481 | 1,848 | 2,046 (+11%) | same |
| 105,990 | 1,594 | 1,906 (+20%) | same |
| 449,777 | 744.6 | 1,123.0 (+51%) | one nsys run each; 1,129 on the served default |

At 449,777 tokens global attention went from 425.0 to 214.8 s; the two-term W4A4 GEMMs take 131 s, the other linear
GEMMs 22, norms 12, sliding attention 11, row quantization 7. W4A4 GEMMs are 56% of a 106K prompt, so they are the next lever.

- Gate 9/9 (long_context 262,144 and 460,800). Soak 30 min: 479 requests, 0 failed. Coding acceptance 4/4.
- Decode code/chat x1 73.9/39.5, x16 495.8/384.6 tok/s (kit bench). BetterBench decode 58.2.
- NVMe restore after a restart, same tokens: 105,990 in 4.4 s (51.6 cold), 449,777 in 14.8 s (398.5 cold).
- **PyTorch parity (185 prompt rows, 0 non-tie top-1 flips, max KL < 0.05) FAILS with i8_wht.** Chat rows: BF16 KV mean
  KL 1.77e-3, 0 flips, passes; i8_wht before 2.12e-3, 1 flip, max 0.021; now 2.33e-3, 1 flip, max 0.054.

---

# GAP: one AMD Radeon AI PRO R9700 (gfx1201, 32 GB, `r9700x1`)

Status: roof measured on one card at stock clocks, 0 mV, 300 W (hardware roofline probe, 2026-12-20).
Final `release-v1` unified receipts on `r9700x1` (tree `0eea3aedaccf`) are pending; the native HIP `muse_glimmer`
family (text, vision, DFlash-2, W4A8 FP8 WMMA, shared `i8_wht` global KV pool) is included in the unified patch series.

## Measured ceilings (m)

| Ceiling | Value | Method |
| --- | --- | --- |
| DRAM read | **636.4 GB/s** (kit probe 628–632) | 8 rotating 512 MiB buffers, 16 B loads, best median over 15 launch shapes |
| L2 | 7,400 GB/s | kit HIP probe |
| BF16 / FP16 WMMA | **164.3 / 164.4 TFLOPS** (rocBLAS BF16 4096³ 157) | register-resident gfx12 WMMA 16x16x16 |
| FP8 / INT8 WMMA | **303.8 TFLOPS / 310.0 TOPS** | same |
| INT4 WMMA | 622.5 TOPS | 16x16x32; e2m1 x2 spans ±12, so it does not hold NVFP4 codes |
| FP4 | none on gfx1201 | — |

The card sits at its 300 W limit (PPT0) at 2.43–2.61 GHz under WMMA load.

## Roof per headline cell

Decode = bytes a token ÷ 636.4 GB/s (14.914 GB weights + 13,312 B/token global KV + 81.8 MB sliding ring a stream).
Prefill = GFLOP a token ÷ tensor rate (50.33 linear + causal attention 2.02 / 4.76 / 15.26 at 8K / 32K / 128K).
Exact W4A16 runs on BF16/FP16 WMMA; W4A8 keeps NVFP4 weights exact (e2m1 is exact in e4m3 and in int8, and one
16-K WMMA step matches one scale group) and quantizes activations, so it passes only through the KL gate.

| Cell | Ours | Best public on R9700 | Roof | % of roof |
| --- | --- | --- | --- | --- |
| decode.code.x1 / chat.x1 | — | 27.3 llama.cpp Q4_K_M; 26.5 Plasm Q4_K | **42.7** weights only; 42.1 @8K, 41.2 @32K, 38.0 @128K | — |
| decode.*.x1.spec | — | 107.05 Plasm (256 out); 93.9 Radiance u5 BetterBench | round 27.0 ms (target + 2.29 GB NVFP4 assistant): 147 / 184 / 221 at 4 / 5 / 6 tokens a round | — |
| decode.*.x16 | — | 399.8 Plasm plain; 318.6 Radiance drafted | **628** plain (bytes 16.2 GB a step; 16-row compute 4.9 ms) | — |
| cold.8192 | — | — | **3,138** exact BF16 WMMA; 5,619 FP8 / 5,726 INT8 W4A8 | — |
| cold.32768 | — | — | 2,982 exact; 5,138 / 5,227 W4A8 | — |
| cold.65536 | — | 1,843 Radiance u5 | ~2,800 exact (interpolated) | — |
| cold.131072 | — | — | 2,505 exact; 3,868 / 3,918 W4A8 | — |

Fit: weights 17.40 GB (16.21 GiB) + NVFP4 assistant ~1.55 GiB leave ~12 GiB for KV and workspace: 128K fits easily
(1.7 GB global KV); one 1M stream needs ~13 GiB in BF16, so 1M takes FP8/NVFP4 global KV or vision weights off-card.

## Levers in order (big first)

1. HIP `muse_glimmer` family: NVFP4 W4A16 decode GEMV shaped for 636 GB/s, adopting inkling2's HIP NVFP4 path.
2. DFlash-2 with the official NVFP4 assistant (raw draft logits, taps 1/13/25/37/49): the drafted cells are the headline.
3. Prompt GEMM on BF16 WMMA (exact) then W4A8 on FP8/INT8 WMMA (KL gate) — up to 1.8x the exact prefill roof.
4. FP8 global KV for 1M context on one card.
