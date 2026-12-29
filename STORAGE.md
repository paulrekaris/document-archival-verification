# Storage mechanisms


Numbers in square brackets refer to the [references](STANDARDS.md#references).

## Selection rules

1. Give each platform a distinct role and name one primary citation record.
2. Read deposit and removal terms before depositing, including duplicate deposit rules.
3. Spread custodians across organisations and countries.
4. Prefer deaccession (withdrawal that leaves a public notice) over deletion, so a DOI still resolves.
5. Never rely on a DOI alone to establish a file's contents.

Costs, licences and terms change. Check each platform's current terms before depositing.

## Platforms

The National Library of Australia entries apply to Australian material. Elsewhere, check what your national library accepts.

| Platform | Role | Deposit | Keep this identifier | How to check |
|---|---|---|---|---|
| OpenTimestamps and Bitcoin [2, 5] | Proof of existence | Hash only | `.ots` proof, block number | Check the proof against the file |
| Arweave [6] | Permanent public copy | Public release file | Data transaction ID | Download and compare SHA-256 |
| GitHub [16] | Working record and releases | Files and history | Tag and commit hash | Compare the commit |
| Zenodo [7, 23] | Primary citation record | Release | Concept and version DOIs | Open the DOI, compare files |
| Harvard Dataverse [8, 15] | Research data | Dataset | DOI and version | Download and compare |
| Mendeley Data [9] | Research data | Dataset | DOI and version | Download and compare |
| SSRN | Discovery | Paper | Abstract ID, DOI | Open the record |
| SocArXiv [10] | Discovery | Paper | DOI and version | Open the record |
| NLA National edeposit [11] | National collection | Publication | Deposit ID | Search Trove |
| Australian Web Archive | National web capture | Selected by the Library | Capture date and address | Open the capture |
| Internet Archive | Web capture and file copy | Page or file | Capture address, item identifier | Open and compare |
| Software Heritage [12] | Source code and history | Public repository | SWHID | Compare the revision with the commit |
| Local backup [13] | Owner's control | File, proofs, screenshots | Location and date checked | Recalculate hashes |

Private documents: use only OpenTimestamps and storage you control.
