# Audit history — Euler 1747 evidence retrieval (append-only)

## 2026-12-07 ~22:32 UTC — accidental overwrite of an existing receipt (recorded, not hidden)
- CONFIRMED: Downloading the run-10 `f8u-final-receipt` artifact (id 16085436514) into ~/Downloads reused the name `f8u-final-receipt.zip` and replaced an existing file of that name (size 3,089,532 B, mtime 04:15 UTC Dec 7). Its SHA-256 was never recorded before the overwrite.
- CONFIRMED: R10 was preserved first, under unique names (run number, run id, artifact id, receipt type).
- CONFIRMED: The run-6 receipt (run 47742165049, artifact 16026898217) was re-downloaded from GitHub under a unique name; its SHA-256 matches the GitHub digest and its size is 3,089,532 B, equal to the overwritten file.
- INFERRED (not proven): the overwritten file was the run-6 receipt. Size match and consistent contents support this; byte identity with the lost file cannot be shown. Not assumed in any conclusion.
- Consequence: no evidence used for a certification claim depended on the overwritten file. Historical record not replaced; the re-download is an independent copy.
- Rule adopted afterwards: unique filenames for every download; no existing file overwritten.
