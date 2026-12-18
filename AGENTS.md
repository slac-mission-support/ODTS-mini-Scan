# AGENTS.md

## Project overview

This repository runs the ODTS mini-Scan barcode reader on Raspberry Pi. The device reads returned dosimeter barcodes, records the return in ODTS, stores a local SQLite transaction record, and sends an email receipt.

## Source layout

- `Prod/` contains the deployed production Python scripts.
- `Test/` contains test counterparts and experiments. Test and production differ in database configuration and email recipients; preserve those boundaries.
- `Hardware/`, `Schematics/`, `Manuals/`, and `Photos/` document the device and its setup.
- `Software/` contains developer notes and requirements. Consult these before changing device behavior or deployment steps.

## Change guidance

- Keep changes focused and consistent with the existing Python style and comments.
- When changing a shared script, inspect both `Test/` and `Prod/` versions and intentionally account for their differences. Do not blindly copy one directory over the other.
- Treat email recipients, database targets, scanner configuration, and boot or cron behavior as environment-sensitive. Preserve test safeguards and verify production settings before suggesting deployment.
- Avoid editing generated/local configuration, logs, databases, or other device-specific state unless explicitly requested. Never expose credentials in code, output, or documentation.
- Do not add secrets to Git. Existing credential files may be tracked or locally present; do not open or reproduce them unless specifically needed for an authorized task.
- Prefer small, reviewable changes and explain any deployment implications.

## Verification

- Check the affected scripts and their Test/Prod counterparts for consistency.
- Follow the repository's documented testing plan for behavior changes on the device. Do not claim hardware, ODTS, or email integration has been verified unless it was actually exercised.
