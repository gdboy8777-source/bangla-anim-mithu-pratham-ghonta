# Playbook 57 — Media Ingest, File Integrity & Asset Provenance

## Ingest every source safely
For each input image, SVG, audio, video, font, reference PDF, texture or illustration, record: stable asset ID, exact path/URI, byte size, detected media type, dimensions/duration where applicable, hash, colour profile, alpha/transparency, frame rate/sample rate, licence/provenance, intended use and public-repository approval.

## Reject or quarantine
- Extension does not match detected file type, corrupt/truncated decode, zero-byte file, unsupported codec, impossible dimensions, unexpected frame rate, invalid SVG XML, missing external SVG reference, broken font file, malformed audio or unreadable metadata.
- Path traversal, absolute paths outside approved roots, symlinks escaping the asset root, case-sensitive filename mismatch, duplicate IDs and ambiguous duplicate files.
- Unknown licence or missing required attribution for an asset that will be used.
- An externally downloaded image is not automatically public-domain or safe to redistribute.

## Image/vector details
- Check intended output scale; do not enlarge low-resolution raster artwork into a close-up without approval or a redraw.
- Preserve alpha; inspect premultiplied-alpha halos, unwanted matte edges, clipped shadows, wrong orientation and EXIF rotation.
- Detect SVG IDs, filters, masks, clipPaths, `<use>` references and external fonts. IDs must be unique in the rendered document, not only within individual files.
- Confirm texture tiling, seams, pixelation, aliasing and repeated-pattern artifacts at final output size.

## Provenance
Used external assets require a source, author/provider, licence/version, access date, attribution text if required and a stored proof/receipt where applicable. Store a local licence record. Do not copy reference artwork wholesale or trace copyrighted characters/styles too closely. Prefer original assets and public-domain/appropriately licensed references.
