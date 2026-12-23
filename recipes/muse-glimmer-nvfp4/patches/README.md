# Unified `release-v1` TensorFold Patch Series

This directory holds the 146 linear `git format-patch` patches exported from the folded
`muse-glimmer/release-v1` TensorFold branch. Both `[engine.cuda]` (`gb10x1`, `sm_121`) and
`[engine.hip]` (`r9700x1`, `gfx1201`) apply this single series onto the same pinned upstream base.

- **Upstream repository:** `https://github.com/ashhart/TensorFold.git`
- **Pinned base commit:** `c7c270d1652f30851310bdcef40ce1abda8afd3b`
- **Patch count:** `146` (`0001`–`0146`)
- **Verified tree SHA:** `0eea3aedaccf9455678222b5c932bb77f5c40354`

## Highlights

1. **Native CUDA `muse_glimmer` family (`0001`–`0055`, `0119`–`0134`):**
   - ModelOpt mixed NVFP4 / W4A16 loader, paged KV engine, and native CUDA vision tower (`--vision`).
   - Raw-prompt resume, NVMe disk prompt-cache persistence across restarts, and `chat_template_kwargs` forwarding.
   - DFlash-2 assistant drafter (`x16` batching, dynamic draft pricing, one-term W4A4 drafter, BF16 MMA draft attention, CUDA graph precapture).
   - Two-term W4A4 prompt & decode/verify FFN (`TF_MG_MLP4=two`, `TF_MG_DOWN4=two`), prompt attention (`TF_MG_ATTN4=qgo`), two-term W4A4 `lm_head`, 4,096-row prompt passes, SMEM fused norms, fused softcap argmax, and `d64w` verify tiles.
   - 8-bit WHT-128 global NoPE KV cache (`fp8_wht` FP8 E4M3 default on `sm_89+` with warp-specialized prefill attention; `i8_wht` symmetric INT8 on `sm_80`/`sm_86`).
   - Structured output via grammar-masked draws (`libtfgrammar.so` / xgrammar `v0.2.8`), thinking-off recipient replies (`self` messages returned as reasoning), and prefill decode sharing.
2. **Native HIP `muse_glimmer` family (`0056`–`0118`, `0135`–`0146`):**
   - Full native HIP `muse_glimmer` text & vision tower on RDNA4 (`gfx1201`), ModelOpt NVFP4 loader, and shared WHT-128 INT8 global KV page pool (`i8_wht`) with INT8 prefill attention (`qk_kv_row` wave32, LDS K+V staging, overlapped PV reads).
   - gfx12 NVFP4 WMMA projections + full-decoder W4A8 FP8 WMMA decode/verify, pipelined tall BF16 prompt GEMMs (512-row blocks from 4,096 rows) and SwiGLU bands.
   - DFlash-2 drafter on HIP (r48/r64 BF16 & W4A8 FP8 WMMA kernels, BF16 WMMA draft attention, batched absorb, decode/verify/prompt HIP graph precapture).
   - Pinned host RAM prompt-state cache (`--checkpoint-slots 64`, `--prompt-cache-gib 16`) over NVMe disk offload (`--prompt-cache-disk`), plus `--decode-share` for low-latency concurrent chats during long prompt fills.
   - Release lean splits, formatting, and CUDA/HIP host test alignment (`0146`).

## Manual Apply Check

```sh
git clone --filter=blob:none https://github.com/ashhart/TensorFold.git tf-check
git -C tf-check checkout --detach c7c270d1652f30851310bdcef40ce1abda8afd3b
git -C tf-check am --whitespace=nowarn /path/to/recipes/muse-glimmer-nvfp4/patches/*.patch
git -C tf-check rev-parse HEAD^{tree}
# Expected: 0eea3aedaccf9455678222b5c932bb77f5c40354
```
