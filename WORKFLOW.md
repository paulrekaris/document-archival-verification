# Workflow

A release checklist in 4 phases. Use the [release guide](#release-guide) to see which phases you need. Numbers in square brackets refer to the [references](STANDARDS.md#references).

```mermaid
flowchart LR
  A[1. Prepare] --> B[2. Release] --> C[3. Confirm and store] --> D[4. Check and record]
```

## Release guide

| Release type | Phases | Timestamp |
|---|---|---|
| Minor corrections and metadata (x.y.Z) | 1, 2, 4 | No |
| New content that will not be cited or relied on (x.Y.0) | 1, 2, 4 | No |
| New content that will be cited or relied on (x.Y.0) | 1, 2, 3, 4 | Yes |
| Fundamental change (X.0.0) | 1, 2, 3, 4 | Yes |
| Before a legal, regulatory or parliamentary submission | 1, 2, 3, 4 | Yes |
| Stable version after a long quiet period | 1, 2, 3, 4 | Yes |

Release types follow [versioning](VERSIONING.md).

**Private documents:** follow all 4 phases, but do not publish, deposit or upload to Arweave. Keep copies in storage you control.

## Phase 1: Prepare (always)

- [ ] **Classify** the file as public or private.
- [ ] **Check the content.** Remove personal data and metadata that should not be kept. Confirm you have the right to deposit it.
- [ ] **Set the version** number and date. Update the change log and release notes.
- [ ] **Reserve the DOI** if the file needs to contain it. Start a Zenodo draft, get the DOI without publishing, and add it to the file. The automatic link from GitHub cannot reserve a DOI in advance.
- [ ] **Check links** and remove placeholder text.

## Phase 2: Release (always)

- [ ] **Freeze** the final PDF or ZIP. Do not edit, re-save or re-zip it after this step. For a GitHub source archive, publish the GitHub release first, then download its ZIP **once** and use that file for every later step, because GitHub archives may not be reproduced byte for byte [16].
- [ ] **Hash** the file and record the result in `manifest.csv`, or run `scripts/make_manifest.py`.

  | System | Command |
  |---|---|
  | macOS | `shasum -a 256 <file>` |
  | Linux | `sha256sum <file>` |
  | Windows | `certutil -hashfile <file> SHA256` |

- [ ] **Stamp**, if the release guide says so. Drop the file into opentimestamps.org, or run `ots stamp <file>`. To install `ots`, run `pip install opentimestamps-client`. Keep the pending `.ots` proof.
- [ ] **Publish** (public files) to GitHub and Zenodo, in either order. Publish the SHA-256 with the citation or release notes, and any `.ots` proof with the file, so that readers can [check it](VERIFY.md).
- [ ] **Compare** the Zenodo copy's SHA-256 with yours. If it differs, or the automatic link from GitHub fails, upload the frozen file by hand.
- [ ] **Deposit** elsewhere, as chosen:
  - Harvard Dataverse, Mendeley Data, SSRN or SocArXiv
  - National Library of Australia (NLA) National edeposit
  - Internet Archive direct upload and a Wayback Machine capture
  - Software Heritage "Save code now"

## Phase 3: Confirm and store (when required)

- [ ] **Upgrade the proof** after some hours. Run `ots upgrade <file>.ots`, or drop the `.ots` and then the file into opentimestamps.org. Dropping in only the file creates a new stamp. Keep both pending and upgraded proofs [17]. For a public file, publish the upgraded proof too.
- [ ] **Record the block.** Run `ots info <file>.ots`. It may list more than one Bitcoin block. Note the lowest block number and the transaction ID shown above it. Look up that block in a block explorer for its hash and time.
- [ ] **Store on Arweave** (optional, public files). Upload the same file. There is a one-time fee, although some services upload very small files free. Record the data transaction ID, not the metadata transaction.
- [ ] **Verify.** Download a stored copy, compare its hash, and check the proof. `ots verify` requires a local Bitcoin node; the website does not. A new Arweave upload may take days to download, so record the check as pending.

> **If a check fails:** do not cite that copy. Check the file and command, then compare another stored copy. Record what failed and when. If the released file itself is wrong, issue a new version.

## Phase 4: Check and record (always)

- [ ] **Test the links**, including the DOI and the release download.
- [ ] **Check a downloaded copy** against the recorded hash. If it does not match, follow the advice on failed checks in Phase 3.
- [ ] **Complete** `archive-record.md` with identifiers, dates and links [31, 32].
- [ ] **Name screenshots** by type and date, for example `bitcoin-timestamp-verification-YYYY-MM-DD.png`.
- [ ] **Back up** the file, any proofs and screenshots in at least 2 separate locations [13, 18].
- [ ] **Review** links and hashes at least once a year. Check copies on hard drives about every 6 months [27].
