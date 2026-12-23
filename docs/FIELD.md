# Muse Glimmer 1.5 30B serving · public results through 2026-12-19

| Dec 2026 · one DGX Spark GB10 unless marked | Engine, target, context or test | Prefill tok/s @ input | Plain x1 | DFlash-2 x1 tok/s · acceptance where reported | Concurrent aggregate tok/s |
|---|---|---:|---:|---|---|
| 19 [Opt5a][v] M A | vLLM nightly bbeefbde + patches, NVFP4, FP8 KV, 1M cap | — | — | NV assistant k15, median code 76.7 / prose 54.5 / reasoning 80.4, reported accept lengths 4.92 / 4.48 / 6.71 | code / prose 852.9 / 368.9 x16, 1128.1 / 515.3 x32, 1273.4 / 762.9 x64 |
| 19 [same stack][v] M A | suite.py T=1, three-run medians | — | — | NV, code 84.4 (38.2%), prose 47.0 (19.1%), SQL 99.9 (44.9%), tool call 148.6 (62.2%) | — |
| 19 [comparison][s] M MIT | SGLang dev-cu13-muse-glimmer-15 + tool fix, NVFP4, BF16 KV, weighted T=0 xhigh, Marlin / CUTLASS / cuDNN | 1119 / 1628 / 2142 @27K | — | NV block 16, 40.1 / 39.8 / 39.5, cuDNN code 51.8, tool 61.2 | 131 / 128 / 134 x4 |
| 19 [comparison][s] M MIT | same cuDNN, block 8 | 2051 @27K | — | NV 36.7 | 138 x4 |
| 19 [comparison][s] M MIT | llama.cpp INT4, plain / 15 / 7 drafts | 1101 / 1080 / 1080 @27K | 12.8 | 34 / 36.9, code 40 / 45.8 | 55 / 88 / 102 x4 |
| 18 [TensorFold #10469](https://github.com/ashhart/TensorFold/issues/10469) C MIT engine | llama.cpp master, official Q4_K | ~1000 @2K | 13.3 | GGUF 55–99, greedy bytes matched plain on 3/4 prompts | — |
| 19 [BF16 run][bf] M MIT | vLLM 0.35.0, 131072 cap | — | 4.3 | BF16 17.3 greedy, 17–22 sampled | — |
| 19 [TensorFold #10478][tf] M A | 9bde6a58, BF16, Fibonacci 128 out | — | 4.49 | BF16 11.55, same hash | — |
| 19 [#10478][tf] M A | NVFP4 W4A16, 256 out greedy code / chat | — | — | BF16 44.6 / 32.5, 184 / 162 accepted. Separate OpenAI test 44.44 / 32.44 at 3.765 / 2.753 tokens per chunk | 117.2 / 102.8 x4 |
| 19 [#10478][tf] M A | NVFP4, cold cache test 2571 in / 64 out | TTFT 2.343 s | — | BF16 64.30 | — |
| 19 [#10514](https://github.com/ashhart/TensorFold/pull/10514) M A | **4 Sparks** TP4 NVFP4, same 256 out | — | — | BF16 68.1 / 60.3, 166 / 152 accepted | 113.2 / 111.6 x4, 137.4 / 139.6 x8 |
| 19 [Hyperflare][h] M A | 66c916c9 EXL3 3 bpw | plain 1234.1 / 1179.6 @2K/8K, draft 1205.3 / 1164.8 | 19.43 | NV 54.43 mean, 50.31 median, max 92.04 | plain 131.08, draft 138.13 x8 |
| 19 [Hyperflare][h] M A | 66c916c9 EXL3 4 bpw, 9-bridge | plain 1085.6 / 1039.2 / 1007.6 @2/8/32K | 16.01 | NV 50.50 mean, 57.08 median | draft 123.25 x8, plain 344.44 x32 (382.99 sum of stream rates) |
| 19 [Hyperflare][h] M A | 0aeccef7 EXL3 4 bpw | 1103.2 / 1088.3 / 1041.1 @2/8/32K | 15.94 | 47.54 code chat, 49.75 prose, short code 99.88 (τ 7.05), long4k 91.18 | plain 303.26, draft 293.35 x32 |
| 19 [Hyperflare][h] M A | 66c916c9 EXL3 5 / 6 bpw | plain 945.4 / 838.7 @2K | 13.19 / 11.33 | NV 44.56 / 36.43 means | draft 108.13 / 94.03 x8 |

| Dec 2026 · hardware | Engine, target, context or test | Prefill tok/s @ input | Plain x1 | Drafted x1 tok/s · DFlash-2 unless indicated | Concurrent aggregate tok/s |
|---|---|---:|---:|---|---|
| 18 [5090][meta] C A | Meta muse-inference INT4, verify 16 | 5.4K / 9.7K / 5.4K @128/2K/128K | — | 271.8 / 246.7 / 182.7 at same lengths | — |
| 18 [5090][meta] C A | same NVFP4 | 4K / 12.9K / 6.8K @128/2K/128K | — | 258.6 / 254.5 / 162.1 | — |
| 19 [5090][rtx] M A | vLLM bbeefbde + #75696 model file, NVFP4 T=.7 low | 9360 @2.9K, 8220 @21.7K warm kernels | — | NV 204 median of six, 155–350, 2.2 accepted + anchor | 476 x4 |
| 19 [5090][h] M A | Hyperflare job-498068c680 EXL3 4, plain / MXFP8 draft / NV draft | 3360 / 3380 / 3351 @2K | 74.42 | 211.88 / 180.95 four-prompt means, code 259.65 / 208.25 (τ 4.72 / 3.67) | plain 691.58 x32, draft 650.94 / 602.01 x8 |
| 19 [PRO 6000][h] M A | Hyperflare EXL3 4, plain / NV / MXFP8 | 4923.6 / 4981.8 / 5068.6 @2K, plain 4255.2 @64K | 75.41 | five-domain means 274.60 / 245.17 (τ 4.549 / 4.190), short peaks 561.37 / 663.81 | plain 681.87 x16, 1127.32 x64, draft 961.52 / 835.79 x16 |
| 19 [PRO 6000](https://github.com/jesdga95/basalt/pull/3400/files) M MIT | Basalt 0.10.0 3119e430f7, NVFP4 INT8 KV, 300 W, 65742 cap | 8787 @16K, 6569.8 @64K | — | community-1 score 479.9, conversation 240.1 (20.5%), structured 895.9 (96.9%), prose 179.7 (13.6%). Meta NVFP4 conversion with DFlash-2 | — |
| 19 [PRO 6000 Server][server] M U | llama.cpp 76559a2 Q4_K / Q8_0, vLLM 0.35 BF16, 512 in | — | 80.88 / 48.78 / 25.18 | Q4_K 171.86, coding sweep 207.39 @1024 | plain 726.14 / 624.75 / 666.96 x32 |
| 18 [M5 Max][meta] C A | muse-inference, verify 8, INT4 per [secondary table][secondary] | 1.4K / 1.4K / 812 @128/2K/128K | — | 55.6 / 50.0 / 45.8 | — |
| 19 [M5 Max](https://github.com/loopai-hq/pulsar) M A | Pulsar 1.4.0 INT4, greedy xhigh, 128 / 2K / 16K in | — | — | INT4 chat 71.7 / 120.9 / 98.5, edit 145.3 / 151 / 156.4, tools 97.4 / 348.3 / 169.7. Middle tool output copies 97% | — |
| 19 [M5 Max 128 GB][splash] M A | Splash #1337 Q4_K vs llama.cpp b13468, eight prompts, 128 out | — | llama.cpp 33.8 | Meta BF16 assistant source, 96.1 (21%), images 78.9 | 121.6 / 147.2 / 227.9 x2/4/8 (20.1/18.9/27.3%) |
| 19 [M5 Max](https://github.com/cglab-public/warpgrid/pull/193) M A | Warpgrid Metal 4 NVFP4 | 898.9 @1024, 1011.2 @2048 | 32.7 | 136.5 (mean accepted 9.75), exact greedy, draft ID unspecified | — |
| 19 [M5 Max](https://github.com/aurora-silicon/aurora-lily/pull/201) M A | Lily c7ecd6a Q4_K / Q8_0, Rust 512 in 128 out | 823.9 / 829.5 @512 | — | d5 55.3 / 32.7 (69.9% / 85.5%), Meta assistant | — |
| 19 [M5 Ultra 512 GB][metal] M A | TensorFold 58e4f37ff BF16, 1M cap | 1883.5 @2048, 1696.4 @12288 | 21.9 suite | Q8 g64 draft + Q4 head, 54.1 suite mean, 68.7 parity test (4.85 tokens/round), 132.3 ruler code | — |
| 19 [M4 Max 128 GiB][m4] M A | Lunatic #100 Q4_K / Q8_0, 128 out | 212.59 / 161.47 @512, 166.59 / 170.55 @2048 | 23.74 / 15.52 | Q4_K assistant adaptive 76.52 / 53.99, accelerated 100.12 / 57.40 counting. Sampled Q4 prose 21.49 vs 20.86 | — |
| 19 [R9700 gfx1201][amd] M MIT | Plasm #103 Q4_K, 162 in, 64 plain / 256 drafted out | 383.9 / 396.1 @162 | 26.47 | Q4_K 107.05 (210/705, 29.8%) | — |
| 19 [R9700][amd] M MIT | Plasm same, 64 out scaling | 400 x1, 432.1 x16 | — | 69.02 (16.5%) | draft 70.93 x2, plain WMMA 102.49 / 203.27 / 399.78 x4/8/16 |

M means a public author reports a run. C means a claim or trace-based figure. No local measurements, GPU runs or independent reproductions. Rates are output tokens/s unless marked prefill. — means none found for that field, including unspecified acceptance, prompt length, version or concurrency. Dates are UTC publication/PR dates or repository snapshot dates. A means Apache-2.0, MIT identifies the named project or recipe, U means no explicit reuse licence confirmed for the report. Third-party dependencies retain their licences. NV means the NVFP4 assistant. τ or tokens/round includes different accounting from a draft hit percentage. Meta uses batch one with acceptance averaged over reasoning and agent traces. Treat prompt length and configured capacity separately.

## Weights and implementation inventory

| Date (2026) | Public source | Licence | Reuse and evidence |
|---|---|---|---|
| Dec 18 | [Collection](https://huggingface.co/collections/meta-models/muse-glimmer-15-6b23144a00fbf0c875a35fb5), [card][base], [guide][guide], [muse-inference](https://github.com/meta-models/muse-inference), [ExecuTorch][et] | A | Official reference and local HTTP server. HF repositories created Dec 10, public launch Dec 18. |
| Dec 18 | [BF16][base] + [assistant][ba], [NVFP4][nv] + [assistant][na], [INT4][int] + [assistant][ia], [GGUF][gg] | A each | Guide lists 59.6+5.5 GB, 17.4+1.9 GB, 16+1.8 GB respectively. GGUF bundles separate Q4_K draft and mmproj. |
| Dec 18–19 | [Unsloth][un], [bartowski][bar], [Honkware][ho], [aktor EXL3][ak], [mixed assistant][aka] | A each | GGUF and EXL3 4 bpw choices. [Unsloth guide](https://unsloth.ai/docs/models/muse-glimmer) claims 170 tok/s on 5090, test conditions unclear. |
| Dec 18–19 | [MLX Community][mlx], [QAD INT4 MLX][se], [paired draft][sed], [kaisers draft][kai] | A each | 4-bit MLX conversions. Check packing and selector parity before substituting. |
| Dec 19 | [AWQ][aw] | A | Experimental W4A16 compressed-tensors. Card tests L40 vLLM 0.34, FP8 KV 32768 cap, none found on requested devices. |
| Dec 19 | [TensorFold CUDA main #10642](https://github.com/ashhart/TensorFold/pull/10642), [open #10478][tf], [Metal merge #10577](https://github.com/ashhart/TensorFold/pull/10577), [EXL3 proposal #10678](https://github.com/ashhart/TensorFold/issues/10678) | A | Main CUDA BF16/FP16 cuBLASLt, Metal NAX + vision + draft. No dedicated Glimmer Markdown guide found on main. |
| Dec 18–19 | [SGLang #59492](https://github.com/sgl-project/sglang/pull/59492), [#59636](https://github.com/sgl-project/sglang/pull/59636), [#59520](https://github.com/sgl-project/sglang/pull/59520) | A | First merged, SM12x KV fix tested on 5090 and Spark, Apple INT4 loader tested on M5 Pro. No rates in those fix reports. |
| Dec 18–19 | [vLLM #75696](https://github.com/vllm-project/vllm/pull/75696), [llama.cpp #35153](https://github.com/ggml-org/llama.cpp/pull/35153), [#35154](https://github.com/ggml-org/llama.cpp/pull/35154) | A / MIT / MIT | vLLM draft PR for quantized embedding, vision and video. llama.cpp vision merged, hybrid KV PR open. |
| Aug 11 / Nov 25 / Dec 17 | [mlx-lm #1710](https://github.com/ml-explore/mlx-lm/pull/1710), [#2108](https://github.com/ml-explore/mlx-lm/pull/2108), [#2199](https://github.com/ml-explore/mlx-lm/pull/2199) | MIT | Text model, channel parsing, indexed sliding-window kernel. Last reports 1856 prefill @8192 and 56.1 decode on M5 Ultra, 1003 and 31.8 on M5 Max. Predates launch, checkpoint unconfirmed, excluded. |
| Nov 4 / Dec 19 | [exllamav3 #582](https://github.com/turboderp-org/exllamav3/pull/582), [#803](https://github.com/turboderp-org/exllamav3/pull/803), [#804](https://github.com/turboderp-org/exllamav3/issues/804) | MIT | Bidirectional draft, separate draft logits, tree verification. Ampere results excluded. |
| Dec 19 | [Hyperflare #554](https://github.com/local-inference-lab/hyperflare-recipes/pull/554), [Plasm #103][amd] | A / MIT | SM120/121 EXL3 kernels and QAT drafter, gfx1201 WMMA and DFlash-2 with SSE and parity tests. |

## Spark implementation notes

1. **Check the exact weights before porting.** The [config][cfg] specifies 52 layers, 39 sliding RoPE windows of 2048 and 13 global NoPE, 32 Q / 2 KV heads, hidden 6656, head dim 128, 1048576 positions. The #10478 description says 40 layers and window 1024. Its reported BF16 draft footprint also differs from the full published assistant. Confirm shapes, actual loaded tensors and hashes before treating its numbers as parity evidence.
2. **Trace the linear path.** [ModelOpt 0.39 map][quant] mixes group-16 NVFP4 MLP with W4A16_NVFP4 attention, token embeddings and output head. Preserve the per-block E4M3 and FP32 secondary scales. [PR weights][weights] packs NVFP4, [forward][forward] fuses pairs and separates prompt handling. The [new CUDA kernel][embed] is an embedding gather. For one-row projections start from [QMMF contract](https://github.com/ashhart/TensorFold/blob/main/zig/src/cuda/qmmf.md) and [CUDA implementation](https://github.com/ashhart/TensorFold/blob/main/zig/kernels/cuda/qmmf.cu). No separately timed standalone Glimmer W4A16 GEMV for sm_121 found. #10478 reports 71.55–72.96 ms for 1–16 verify rows, 12.58 ms draft block. Hyperflare M=1 kernels use EXL3. [Opt5a][v] supplies the vLLM overlay, adaptive verify and benchmark scripts.
3. **Use the correct draft.** [NV assistant config][ac] declares DFlash2DraftModel, five noncausal layers, block 16, mask 201818, taps 1/13/25/37/49, convolution kernel 2 group 16, selector rank 256 top 16. [Inco, Aug 18](https://inco.ai/blog/dflash2/) explains parallel draft and suffix decay, predates 1.5. Check #803 before applying the target output multiplier and softcap to draft logits. Inspect [draft runner][run] and [Splash][splash]. Count accepted proposals separately from the anchor.
4. **Use engine-specific settings.** [Guide][guide] sets SGLang DFLASH to 16 with modelopt_fp4 draft and BF16 draft KV, vLLM dflash to 15 speculative tokens. BF16 KV first. For compressed global KV, SGLang uses nvfp4 with BF16 windows, vLLM nvfp4_swa_fp8 with FP8 windows. #59636 reports 5090 OOM at 0.90 static fraction on 4710 tokens, success at 0.86. The [BF16 recipe][bf] reports an NVFP4 shape error on stock 0.35.0. For INT4 preserve asymmetric group-256 codes, FP16 scales and fractional zero points, dynamic per-token INT8 activations and group-32 INT4 global KV. GGUF Q4_K repeats trained scales/offsets over sub-blocks.

## Request and vision compatibility

- [Official Jinja][jinja] and [sampling guide][guide] use temperature 1.0, top_p 0.95, top_k 64. Set reasoning_effort directly or via chat_template_kwargs. low / medium / high / xhigh map to strength 8 / 32 / 256 / 512. Default xhigh, high or xhigh for agents and code. An existing Reasoning strength line suppresses injection. No native off flag. The literal string none fails validation, enable_thinking=false alone has no template effect. [llama.cpp #35191](https://github.com/ggml-org/llama.cpp/pull/35191) proposes low plus forced user recipient when tools cannot be called. [Opt5a][v] reports tool_choice none can still call tools. Omit definitions when tools are forbidden.
- Generation starts at `<|start|>assistant`. Parse recipients self (reasoning), commentary, user and tool name. Keep commentary distinct from private reasoning. Tool arguments must already be a mapping for history replay. Escape names, JSON-encode nested values, use lowercase booleans/null. [SGLang #59602](https://github.com/sgl-project/sglang/pull/59602) addresses parameter unescaping. See [reference adapter](https://github.com/meta-models/muse-inference/blob/main/python/src/muse_inference/_glimmer_chat.py). Example wire format follows.

```text
<|start|>assistant to=lookup<|message|><atem:function_calls>
<atem:invoke name="lookup">
<atem:parameter name="key">abc</atem:parameter>
</atem:invoke>
</atem:function_calls><|eot|>
<|start|>tool lookup<|message|><tool_output name="lookup">
result
</tool_output><|eot|>
```

- Use `<|eom|>` between calls and before continuing the assistant turn, `<|eot|>` at turn end. Tool results need a name or a resolvable tool_call_id. Avoid duplicate start tokens.
- [Processor][proc] and [Splash PR][splash] specify RGB, Lanczos resize to multiples of 28, scale by 1/255, normalize each channel with mean and std 0.5. Spatial patch 14, temporal patch 2, merge 2×2, maximum **4096 visual tokens per image**. Preserve image_start/end around expanded patch slots, use 1.5 ij positions and matching mmproj. Video config specifies 2 fps, 600 frames, 256 tokens/frame and compression ratio 4. Reuse [SGLang processor](https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/multimodal/processors/muse_glimmer.py) or llama.cpp #35153.

## Search boundaries and exclusions

- [NVIDIA forum search](https://forums.developer.nvidia.com/search?q=glimmer) and [August Spark benchmark](https://forums.developer.nvidia.com/t/380229) concern older weights. No verified 1.5 Spark result there. [LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/search/?q=glimmer&sort=new) direct search was blocked, accessible archive results predated launch. [X](https://x.com/search?q=Muse%20Glimmer%20GB10) returned no readable posts. None found independently through indexed searches. These are coverage gaps.
- [TensorRT-LLM issue/PR search](https://github.com/NVIDIA/TensorRT-LLM/issues?q=glimmer) returned no Glimmer title hits. M4 Ultra and other desktop RTX 50xx besides 5090, none found with confirmed 1.5 measurements in this scan. [5090 Laptop](https://github.com/inordic/Muse-glimmer-1-5-RTX5090M-RTX4000) tested modified weights. Meta's MI300X proxy is excluded from RDNA4. No matched x16 Spark comparison across the engines above.
- Defaults taken — public sources only, model-specific release over generic family name, dates from source where possible, snapshot date otherwise. No TTFT-derived prefill, no conversion of summed stream rates to aggregate. Single-prompt maxima, especially copying, counting and structured output, do not predict mixed agent workloads.

[v]: https://github.com/tonyd2wild/Muse-Glimmer-1.5-30B-NVFP4-DGX-Spark
[s]: https://github.com/dedene/Muse-Glimmer-1.5-30B-DGX-Spark
[bf]: https://github.com/janaavula/Muse-Glimmer-1.5-DGX-Spark
[h]: https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
[rtx]: https://github.com/leo-dcfa/muse-glimmer-1.5-vllm-rtx5090
[server]: https://github.com/thehenrylabsdev/muse-glimmer-1.5-benchmark
[secondary]: https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks
[tf]: https://github.com/ashhart/TensorFold/pull/10478
[meta]: https://research.meta.ai/blog/muse-glimmer-1-5
[splash]: https://github.com/incoai/splash/pull/1337
[metal]: https://github.com/ashhart/TensorFold/pull/10493
[m4]: https://github.com/lunaroute/lunatic-local/pull/100
[amd]: https://github.com/ROCm/plasm/pull/103
[base]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
[et]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
[ba]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
[nv]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
[na]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
[int]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
[ia]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
[gg]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
[un]: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
[bar]: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
[ho]: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
[ak]: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
[aka]: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed
[mlx]: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit
[se]: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
[sed]: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
[kai]: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
[aw]: https://huggingface.co/stelterlab/Muse-Glimmer-1.5-30B-W4A16-AWQ
[guide]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
[cfg]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
[proc]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/processor_config.json
[jinja]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/chat_template.jinja
[quant]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/blob/main/hf_quant_config.json
[ac]: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant/blob/main/config.json
[weights]: https://github.com/ashhart/TensorFold/blob/9bde6a587881662796e6e73dcd106777c4702594/zig/src/families/muse_glimmer/weights.zig
[forward]: https://github.com/ashhart/TensorFold/blob/9bde6a587881662796e6e73dcd106777c4702594/zig/src/families/muse_glimmer/forward.zig
[embed]: https://github.com/ashhart/TensorFold/blob/9bde6a587881662796e6e73dcd106777c4702594/zig/kernels/cuda/muse_glimmer.cu
[run]: https://github.com/ashhart/TensorFold/blob/9bde6a587881662796e6e73dcd106777c4702594/zig/src/families/muse_glimmer/dflash2_run.zig

## One Radeon AI PRO R9700 (gfx1201, 32 GB GDDR6) · public results through 2026-12-20

| Date · source | Engine, target, context or test | Prefill tok/s @ input | Plain x1 | Drafted x1 tok/s | Concurrent aggregate tok/s |
|---|---|---:|---:|---|---|
| 2026 [Radiance U5][rad] M A (files) | Radiance 2.10.1-based build, Muse-Glimmer-**1.5** u5 g128 trunk + int8 head (25.7 GiB), Meta BF16 assistant re-packed int8 + 2-bit draft head, k=15 | 1,843 @64K; TTFT 171 ms | — | BetterBench combined 93.9 (k=7 config 11–22% faster at 20–60K depth) | 318.6 x16 |
| 19 [R9700 gfx1201][amd] M MIT | Plasm #103 Q4_K (also in the table above) | 383.9 / 396.1 @162 | 26.47 | 107.05 (29.8%) over 256 out | plain 399.78 x16 |
| 2026-09-22 [llm-benchmark.de][lbd] M U | llama.cpp ROCm 7.2.4 Q4_K_M, Glimmer 30B (1.0 per the page), weak 4-core host | 998.9 | 27.32 | — | 171.83 x10, best 199.1 |
| 2026 [AMD blog][amdblog] C U | llama.cpp Vulkan on Windows, Glimmer 30B (version unstated) + dFlash | — | — | "up to 53" | — |

Radiance's card claims ~1.2M tokens of KV on one card and a QualityBench quick run (MMLU-Pro 80/100, BFCL 36/40); no KL vs BF16 and no image input measured. Reusable: its Apache-2.0 template and recipe files; Radiance's own licence is not stated on the card.

[rad]: https://huggingface.co/Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance
[lbd]: https://llm-benchmark.de/benchmark/run-20260922-081655-bac6d2
[amdblog]: https://www.amd.com/en/blogs/2026/run-meta-muse-glimmer-30b-on-amd-ryzen-ai-max-and-radeon-gpus.html

## Five-line summary

- **Single GB10** — Opt5a 148.6 tok/s tool-call median, 76.7 code in the separate drafter test, 1273.4 aggregate code x64. SGLang cuDNN 2142 prefill @27K.
- **Blackwell desktop** — PRO 6000 Basalt 895.9 structured at 96.9% acceptance, 240.1 conversation. Hyperflare 274.60 five-domain mean. RTX 5090 Meta 271.8 @128 INT4, 258.6 NVFP4.
- **Apple** — M5 Max Pulsar 156.4 code edit @16K, 169.7 tools there, 348.3 with heavy copying @2K. M5 Ultra TensorFold 132.3 code. M4 Max 100.12 counting.
- **RDNA4** — R9700 Plasm 26.47 plain, 107.05 drafted over 256 output tokens, 399.78 aggregate x16 plain; Radiance u5 (1.5) 93.9 drafted BetterBench, 318.6 x16, 1,843 prefill @64K.
- **Three assets** — [TensorFold CUDA loader and graph path][tf], [official NVFP4 DFlash-2 assistant][na], [Opt5a vLLM patches and benchmarks][v].
