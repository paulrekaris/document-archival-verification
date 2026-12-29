# Workflow


Numbers in square brackets refer to the [references](STANDARDS.md#references).

```mermaid
flowchart LR
  A[Classify] --> B[Freeze] --> C[Hash] --> D[Stamp] --> E[Store] --> F[Upgrade proof] --> G[Back up] --> H[Verify] --> I[Record]
```

1. **Classify.** Decide whether the file is public or private. Private files get a hash and timestamp only, with copies kept in storage you control.
2. **Check content.** Remove personal data and metadata that should not be kept. Confirm you have the right to deposit it.
3. **Version.** Assign a version number and date. Update the change log and release notes.
4. **Freeze.** Create the final PDF or ZIP. If you use a GitHub source archive, publish the GitHub release first, then download its ZIP **once** and use that file for every later step, because GitHub archives may not be reproduced byte for byte [16].
5. **Hash.** `shasum -a 256 <file>`. Record the result in `manifest.csv`, or run `scripts/make_manifest.py`. On Linux use `sha256sum`; on Windows use `certutil -hashfile <file> SHA256`.
6. **Stamp.** Drop the file into opentimestamps.org, or run `ots stamp <file>`. To install `ots`, run `pip install opentimestamps-client`. Keep the pending `.ots` proof.
7. **Publish and deposit (public files).** Publish to GitHub and Zenodo, in either order. Publish the SHA-256 with the citation or release notes, and any `.ots` proof with the file, so that readers can [check it](VERIFY.md). Check that the Zenodo copy has the same SHA-256. If it does not, or the automatic link from GitHub fails, upload the frozen file by hand. Then, as chosen:
    - Harvard Dataverse, Mendeley Data, SSRN or SocArXiv
    - National Library of Australia (NLA) National edeposit
    - Internet Archive direct upload and a Wayback Machine capture
    - Software Heritage "Save code now"
8. **Store permanently (optional, public files).** Upload the same file to Arweave. There is a one-time fee, although some services upload very small files free. Record the data transaction ID, not the metadata transaction.
9. **Upgrade the proof.** After some hours, run `ots upgrade <file>.ots`, or drop the `.ots` and the file into opentimestamps.org. Keep both pending and upgraded proofs [17]. Drop the `.ots` file in first: dropping in only the document creates a new stamp. For a public file, publish the upgraded proof too.
10. **Record the block.** Run `ots info <file>.ots`. It may list more than one Bitcoin block. Note the lowest block number and the transaction ID shown just above it. Look up that block in a block explorer for its hash and time.
11. **Back up.** Keep the file, proofs and screenshots in at least 2 separate locations [13, 18].
12. **Verify.** Download a stored copy, compare its hash, and check the proof. `ots verify` requires a local Bitcoin node; the website does not. A new Arweave upload may take days to download, so record the check as pending.
13. **Record.** Complete `archive-record.md` with identifiers, dates and links [31, 32]. Name screenshots by type and date, for example `bitcoin-timestamp-verification-YYYY-MM-DD.png`.
14. **Review.** Check links and hashes once a year.

## Which steps apply

Release types follow [versioning](VERSIONING.md).

| Release | Steps |
|---|---|
| Minor corrections and metadata (x.y.Z) | 1 to 5, 7, 13 |
| New content that will not be cited or relied on (x.Y.0) | 1 to 5, 7, 13 |
| New content that will be cited or relied on (x.Y.0) | All |
| Fundamental change (X.0.0) | All |
| Before a legal, regulatory or parliamentary submission | All |
| Stable version after a long quiet period | All |

## Minimum version

For one private document: steps 1, 4, 5, 6, 9, 11 and 12.
