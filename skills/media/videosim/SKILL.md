---
name: videosim
description: "Use when finding or organizing visually similar videos that may differ by resolution, trim, watermark, container, or re-encoding, especially on /mnt/tc and other network mounts. Operates the local videosim perceptual-hashing CLI with mandatory scan-before-move review and server-side verification discipline."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [video, perceptual-hashing, deduplication, ffmpeg, network-mounts]
    related_skills: [network-filesystems, video-library-analysis]
---

# videosim

## Overview

`videosim` finds visually similar videos when byte hashing cannot: alternate resolutions, trims, watermarks, re-encodes, and renamed copies. It samples proportional frames, computes 64-bit dHashes, compares the sets by symmetric best-match Hamming distance, and clusters matches transitively.

For class-level library decisions—exact duplicates vs same-movie variants vs production provenance vs editorial relationships—load `video-library-analysis`; this skill is the tool-specific operating manual.

Authoritative local documentation: `/home/john/.local/share/videosim/README.md`. Read it before operating the tool if the workflow, implementation, cache, or failure handling matters.

Executable: `/home/john/.local/bin/videosim` (normally available as `videosim` on `PATH`). Implementation: `/home/john/.local/share/videosim/videosim.py`.

## When to Use

Use this skill when the user asks to:

- Find copies of the same video with different encoding, dimensions, trims, watermarks, filenames, or containers.
- Compare several videos to identify which depict the same source movie.
- Group visually similar videos into shared folders.
- Investigate likely video duplicates after byte-identical deduplication with `jdupes` has finished.

Do not use it for:

- Byte-identical duplicate detection alone; use `jdupes` for that faster, exact job.
- Images rather than videos.
- Automatic deletion. `videosim` groups or moves; deciding which quality variant to retain requires explicit criteria and review.

## Prerequisites

Before every run:

1. For `/mnt/tc`, AFP, NAS, or mount-sensitive work, read `/home/john/NAS-MOUNTS.md` first. Completion criterion: the protocol and move limitations for the target mount are understood.
2. Confirm the target exists and is the intended tree; do not guess a near-matching path.
3. Confirm access:

```bash
command -v videosim
command -v ffmpeg
command -v ffprobe
videosim --help
```

Expected paths on Palladium are `~/.local/bin/videosim`, `/usr/bin/ffmpeg`, and `/usr/bin/ffprobe`. Pillow is supplied by `python3-pil`.

## Mandatory Workflow

### 1. Scan read-only

Always start with `scan`:

```bash
videosim scan /path/to/videos
```

For multiple trees:

```bash
videosim scan /path/one /path/two --threshold 10
```

Capture stdout and stderr separately for long network scans. Use a tracked background process with completion notification:

```bash
videosim scan /path/to/videos > /tmp/videosim-scan.txt 2> /tmp/videosim-scan.err
```

`videosim` writes hashing progress to stderr and emits cluster results to stdout only after hashing/comparison finishes. Therefore, an empty stdout file during a running scan is normal; inspect the latest `[N/total] hashing ...` line in stderr for progress. Pillow `getdata()` deprecation warnings are noisy but non-fatal unless accompanied by a skip/error.

Completion criterion: the process exits successfully, every skip/error in stderr is reviewed, and the reported groups are shown or summarized for the user.

### 2. Tune conservatively

Default threshold is `10` on a 0–64 Hamming-distance scale. Lower is stricter; higher is looser. `16` is a reasonable exploratory looser scan, not an automatic move threshold.

If expected matches are absent, raise the threshold incrementally. If false positives appear, lower it. Never compare one threshold and move with another.

Completion criterion: the chosen threshold has a reviewed scan with acceptable groups.

### 3. Review before mutation

Before `move`, identify:

- Every proposed group and member path.
- The exact destination directory.
- Filename collisions at the destination.
- Whether source and destination are on the same mount.
- Whether the user asked to move, delete, or merely report.

Do not infer permission to delete from permission to scan or group.

### 4. Move only after reviewed scan

Run `move` with the exact reviewed source paths and threshold:

```bash
videosim move /path/to/videos --into /path/to/videos/_similar --threshold 10
```

The command creates `similar-NNN/` group folders under `--into` and moves real files. On network filesystems, prefer metadata-only same-mount moves. Never substitute copy-and-delete without explaining the cost and verifying the result.

Completion criterion: the command succeeds, destination groups exist with expected members, originals are absent from their old paths, and a fresh filesystem view confirms the layout.

### 5. Verify from a fresh view

For the custom AFP mount, cache state can mislead. After large mutating batches, follow `/home/john/NAS-MOUNTS.md` recovery/refresh guidance before claiming server-side success. Re-run a read-only scan if needed.

Completion criterion: verification is based on the mount's current server-side view, not only an in-process directory cache.

## Production-Series Similarity (Different Content)

The current dHash pipeline answers “are these substantially the same visual content?” It does **not** reliably answer “were these different movies made by the same creator, performer, set, camera workflow, or source site?” Raising `--threshold` is not a production-series detector; it usually creates transitive junk.

When the user means production provenance rather than duplicate variants, first inspect representative contact sheets and `ffprobe` profiles. Useful signals are:

- persistent watermark/logo text (OCR or logo matching);
- recurring performers and room/set (semantic image embeddings, not dHash);
- camera framing, lighting, and color treatment;
- resolution, frame rate, codecs, pixel format, audio profile, container brands, and encoder tags;
- source-ID/name patterns and temporal proximity.

Treat encoding metadata alone as weak evidence because common download/transcode pipelines produce the same profile for unrelated creators. Require multiple independent signals before grouping. The installed `videosim production` command implements this workflow with CLIP ViT-B/32, Tesseract OCR, encoding metadata, and source-ID proximity. It is read-only, caches features separately, and prints each score component for review. Load `references/production-similarity.md` for score calibration, OCR filtering, same-parent locking, contact-sheet review, and the validated benchmark pair:

```bash
videosim production /path/to/videos --threshold 0.68 --top 100
```

Use `production` for creator/set/provenance requests; do not substitute a looser dHash `scan`.

## Mechanics

For each video:

1. `ffprobe` obtains duration.
2. `ffmpeg` extracts frames at 15%, 35%, 50%, 65%, and 85% of that video's duration.
3. Each frame becomes a 64-bit dHash using a 9×8 grayscale resize.
4. Hash sets are compared by average symmetric best-match Hamming distance.
5. Matches are transitively clustered with union-find.

Proportional sampling makes trimmed copies more likely to align than fixed-timestamp sampling.

## Cache and Performance

Cache: `~/.cache/videosim/cache.json`, keyed by path + size + mtime and checkpointed every 10 files. Network scans can take hours because frame extraction reads remote content. Re-runs are usually much faster.

Delete the cache only to force a full re-hash after changing hashing behavior or when diagnosing stale/corrupt cache state. Cache deletion is not a routine cleanup step.

## Failure Handling

The tool skips individual failures instead of aborting the whole scan:

- `ffprobe` duration timeout/error: video skipped.
- Frame extraction timeout/error: failed frame skipped; remaining hashes may still compare.
- Unexpected per-file exception: file skipped and scan continues.

Inspect stderr for:

- `skipped, error:`
- `skipped, couldn't read duration/frames`

A successful process exit does not mean every video was analyzed. Report skip counts and paths.

## Common Pitfalls

1. **Using `jdupes` for re-encodes.** Byte hashes cannot recognize visual equivalence. Use `videosim`.
2. **Moving before reviewing.** `move` changes real paths. Scan first at the same threshold.
3. **Threshold drift.** A safe scan at 10 does not authorize a move at 16.
4. **Treating transitive clusters as pairwise proof.** A may match B and B match C while A and C are weaker. Review large clusters. On heterogeneous libraries, even threshold 4 can produce a nonsense cluster through generic dark/static frames. For high-confidence duplicate-variant candidates, inspect direct pair distance and require near-equal duration (a useful first filter is duration ratio ≤1.02) rather than trusting cluster membership alone. Title-labeled multi-part videos are a separate organizational judgment, not duplicate variants. For a deliberately looser excerpt/related-content pass, do not feed a raised threshold directly into `move`. First compute each video's nearest neighbor across the whole tree: if its best match already shares its parent folder, lock that relationship and exclude the video from cross-folder proposals. Then select mutual-nearest-neighbor pairs among the remaining cross-folder candidates under the reviewed loose threshold. This guard reduces union-find mega-clusters, but it does not infer common creator or production provenance; use the production-series workflow above for that.
5. **Ignoring stderr.** Skipped files can make a scan incomplete despite exit code 0.
6. **Destroying the cache casually.** This converts a quick incremental scan into hours of network reads.
7. **Claiming AFP success from stale cache.** Refresh and verify the server-side view after large mutations.
8. **Deleting quality variants automatically.** Similar is not identical. Resolution, bitrate, completeness, audio, and watermark trade-offs require explicit retention rules.

## Verification Checklist

- [ ] Read `/home/john/.local/share/videosim/README.md` and, for NAS work, `/home/john/NAS-MOUNTS.md`.
- [ ] `videosim`, `ffmpeg`, and `ffprobe` are accessible.
- [ ] Read-only scan completed before mutation.
- [ ] Scan and move use the same threshold and source scope.
- [ ] stderr skip/error output reviewed and reported.
- [ ] Every proposed group reviewed, especially transitive groups.
- [ ] Destination and filename collisions checked.
- [ ] No deletion performed without explicit instruction and retention criteria.
- [ ] Mutating results verified from a fresh filesystem/server view.
