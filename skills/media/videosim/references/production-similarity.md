# Production-family video similarity

Use this reference when the user means “different movies from the same creator, performer, set, capture workflow, or source family,” rather than alternate copies of the same movie.

## Why dHash threshold loosening fails

Whole-frame dHash answers content identity. Raising its threshold on a heterogeneous library creates transitive mega-clusters through generic dark frames, beds, close-ups, and repeated scene composition. Do not use `scan --threshold N` as a creator/provenance detector.

## Implemented workflow

Run the read-only production mode:

```bash
videosim production <file-or-dir> [...] --threshold 0.68 --top 100
```

Signals and default weights:

- 50%: CLIP ViT-B/32 semantic frame embedding (20%/50%/80% samples)
- 20%: stable watermark/text OCR overlap
- 20%: encoding profile (codec, dimensions, fps, pixel format, audio, container)
- 10%: proximity of leading numeric source IDs

Features are cached at `~/.cache/videosim/production-cache.json` by path + size + mtime. The command is report-only; it never moves or deletes.

## OCR discipline

Tesseract output is noisy on tiny translucent overlays. Treat OCR as bonus evidence, never a requirement.

- Remove generic caption tokens such as `this`, `video`, `uploaded`, `upload`, `was`, `www`, and `com`.
- Reject arbitrary three-letter tokens; allow short tokens only when explicitly meaningful (currently `ntb`).
- A shared OCR token can still be a false positive. Confirm with semantic frames and metadata.
- If OCR misses a visibly shared watermark, do not reject an otherwise strong pair.

## Semantic calibration

Adult/home-video imagery has a high CLIP cosine baseline. Similar genre alone can score around 0.89–0.92; a known same-production pair scored about 0.949. Therefore:

1. Rank candidates; do not treat threshold crossing as proof.
2. Generate contact sheets for cross-folder candidates.
3. Compare performers, room geometry, furniture, watermark placement, lighting, and camera treatment.
4. Keep same-parent matches locked before proposing cross-folder organization. Otherwise two genuine siblings can each be paired with an inferior outsider.

## Organization filter

Most production candidates may already share a parent folder. Separate:

- **Same-parent:** confirmation that organization is already sensible; do not move.
- **Cross-parent:** actionable candidates requiring contact-sheet review.

Never move raw ranked output automatically. Move only reviewed groups, preserve original names, and follow the `network-filesystems` skill for NAS metadata moves and fresh-view verification.

## Validated benchmark

The pair below depicts different scenes but shares an `ntb` production family, apparent performer/set continuity, 1080p H.264 at 29.97 fps, AAC/MP4 structure, and nearby source IDs:

- `6133875-3d973bcea1e681ca79c3087ce3b8ca9c.mp4`
- `6136831-1c4d2736d0cf9d8369b515a88d9819fa.mp4`

Observed production score: `0.749` (`semantic=0.949`, `encoding=1.000`, `source-id=0.744`, OCR absent). Their old dHash distance was `25.1`, proving that content-identity and production-family similarity are different tasks.

## Empirical calibration from a full library pass

A 1,775-video production scan produced 132 scored pairs: 115 already shared a parent and 17 were cross-parent candidates. Contact-sheet review proposed three cross-parent moves, but the user accepted only one. The other two shared generic sets/watermarks/composition without the production relationship the user intended.

Durable consequence:

- Automated scoring narrows the library; it does not authorize moves.
- Assistant contact-sheet review is still only a proposal.
- Present cross-parent groups to the user before mutation whenever practical.
- If the user says “move them” after reviewing a named set, move exactly that set—not all threshold-clearing candidates.
- Describe state precisely: “scanned,” “reviewed,” and “moved” are distinct milestones.
- On rejection, restore files from the original manifest, clean rejected group folders and metadata, and clear/rekey scoped cache entries.

## Review checklist

- [ ] Clarify same-content vs same-production intent.
- [ ] Use `production`, not a loose dHash scan, for provenance.
- [ ] Review stderr skips; successful exit does not mean every video was analyzed.
- [ ] Split same-parent confirmations from cross-parent candidates.
- [ ] Build contact sheets before any cross-folder move.
- [ ] Treat OCR and encoding as corroboration, not independent proof.
- [ ] Keep true same-parent siblings together.
- [ ] Use small verified cohorts for AFP/FUSE moves.
