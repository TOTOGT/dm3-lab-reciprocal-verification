# VERIFICATION_SPEC (DM3-RV-001 RV-006). Fill every <...> before the first evaluation; commit changes separately.
Project: <name>            Manuscript: manuscripts/<file>   sha256: <recompute, do not copy>
Scope Declaration: registers/SCOPE-DECLARATION.txt (frozen before evaluation, RV-004)
Roles (RV-002): author <name>; referee 1 <name/model>; referee 2 <name/model>; reconciler <name>; release authorizer <name>
Directory contract (never mix these):
- fixtures/            repository test fixtures: small hostile or sample inputs, committed.
- evidence/sealed/     sealed evidence kept in the repository; sealed by tools/evidence_manifest.py; never edited, only superseded.
- $HOME/replays/<date>/ external replay output: produced by a replay run, NEVER inside the checkout; scripts refuse an existing directory.
Pins: PINS.txt. Statuses and vocabulary: tools/status-vocabulary.json.
Mandatory list: <path>, status for agreement: PROPOSED/AGREED.
