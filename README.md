# Document Archival and Timestamp Verification

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25738431.svg)](https://doi.org/10.5281/zenodo.25738431)
[![Version](https://img.shields.io/github/v/release/paulrekaris/document-archival-verification?label=Version)](CHANGELOG.md)
[![Last commit](https://img.shields.io/github/last-commit/paulrekaris/document-archival-verification)](https://github.com/paulrekaris/document-archival-verification/commits/main)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--1338--9578-green)](https://orcid.org/0009-0000-1338-9578)
[![Licence](https://img.shields.io/badge/Licence-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)

A method for fixing, timestamping, storing and checking important documents.

Numbers in square brackets refer to the [references](STANDARDS.md#references).

## Contents

- [When to use it](WHEN-TO-USE.md)
- [Workflow](WORKFLOW.md)
- [Check a file](VERIFY.md)
- [Storage mechanisms](STORAGE.md)
- [Versioning and updates](VERSIONING.md)
- [Standards, principles and references](STANDARDS.md)
- [Case study](CASE-STUDY.md)
- [How to cite](CITATION.md)
- [Templates](templates/) and [scripts](scripts/)

## Introduction

Important documents are often kept in one place, under one account, with no independent way to show when a version existed or whether it has changed. I drew this method from the one I used in my independent audit of TGA COVID-19 vaccine safety monitoring.

## Purpose

To let any reader confirm 3 things about a file: that it is the version cited, that it has not changed, and that it existed by a stated time. To check a file, see [Check a file](VERIFY.md).

## Description

The method freezes a file, calculates its SHA-256 hash [1], anchors proof of that hash to the Bitcoin blockchain through OpenTimestamps [2, 3], and keeps copies with several independent custodians [4]. The document itself is not placed on the Bitcoin blockchain. The method uses established tools and practices. It is not a new preservation method or a full preservation system.

## Documents it suits

| Type | Example | Why preserve it | Publish? |
|---|---|---|---|
| Research and audit outputs | A report with its evidence register | Show which version made which finding | Usually public |
| Public interest records | FOI releases, decisions, submissions | Pages can move or be withdrawn | Public if you have the right and personal data is removed |
| Governance records | An approved policy or board resolution | Show the text in force on a date | Private: hash and timestamp only |
| Personal and creative works | A manuscript, design or signed agreement | Show the file existed by a date | Private: hash and timestamp only |

A timestamp does not replace signing, witnessing, registration or any legal form that a document needs.

## Who it is for

Researchers, records and governance staff, auditors, journalists, community organisations and individuals holding documents that may later be disputed.

## Elements and storage mechanisms

| Element | What it does | Mechanism | Question answered | Limit |
|---|---|---|---|---|
| Frozen release file | Fixes what is being preserved | ZIP or PDF | What exactly was kept? | Later edits need a new version |
| Hash | Identifies the file's contents | SHA-256 [1] | Has it changed? | Says nothing about date or author |
| Timestamp | Fixes a latest date of existence | OpenTimestamps, Bitcoin [2, 3, 5] | Did it exist by then? | Does not show truth or authorship |
| Permanent storage | Holds a retrievable public copy | Arweave [6] | Can the stamped file be obtained? | Treat as impossible to remove |
| Version control | Records changes | Git, GitHub | What changed and when? | History can be rewritten; account can be lost |
| Citable archive | Gives a persistent identifier | Zenodo DOI [7] | Which version is cited? | Subject to repository terms |
| Data repository | Preserves evidence or datasets | Harvard Dataverse, Mendeley Data [8, 9] | Can the evidence be reused? | Own terms on licensing and removal |
| Scholarly preprint | Makes work findable | SSRN, SocArXiv | Can it be found and read? | Moderation is not peer review [10, 43] |
| National collection | Preserves material of national value | National Library of Australia: National edeposit and Australian Web Archive [11] | Will a public institution keep it? | Web capture is at the Library's choice |
| Web capture | Shows what was published | Wayback Machine [42] | What did the page show? | Capture may be incomplete |
| Source code archive | Preserves repository and history | Software Heritage [12] | Will the code history survive? | Captures only up to the visit |
| Local backup | Keeps control with the owner | 2 or more devices and locations [13] | What if every service fails? | Needs periodic checking |

## Benefits

- Anyone with a hash or proof recorded earlier can detect a later change to the file.
- A dated proof supports claims about when a version existed.
- No single platform, account or country holds the only copy.
- Citations point to a numbered version, and its hash shows whether a file is that version.
- A document can be timestamped without being published.
- Bitcoin timestamping through OpenTimestamps needs no fee or account [2, 3].

## Risks of not preserving

| Risk | What can happen | Control |
|---|---|---|
| Link and content decay | Cited material can no longer be reached [14] | Independent copies |
| Platform closure | Hosting services shut down [12] | Several custodians |
| Removal by a repository | A record is restricted or withdrawn under its terms [15] | Keep file, hash and proof separately |
| Silent alteration | Versions are changed without notice | Hash and timestamp |
| Disputed date | No independent evidence of when a file existed | Timestamp |
| Version confusion | Readers cite different texts | Version numbers and release records |
| Account or device loss | The only copy is lost | Backups outside the account |

## Limits

- A timestamp shows that a file existed in a given form by a given time. It does not show that its contents are correct, who wrote it or that it is lawful to publish.
- Each proof covers one file only. Stamp the release file. The manifest inside it lists the other files.
- No copy is guaranteed to stay available. "Permanent storage" means an intention to keep a copy indefinitely, not a promise that any storage system, archive or access point will last [24, 25].
- Preservation is not independent review.
- Do not upload personal, confidential or third party material to permanent or public storage.
- Legal admissibility depends on the jurisdiction and the facts. Get advice if it matters.
- The method cannot tell whether a file was false or altered before it was hashed.
- A published hash or proof does not reveal a document, but anyone with a possible copy can test whether it matches.
- For large or institutional collections, consider a package format or system such as BagIt [37] or Archivematica [44].

## Quick start

Check the example against its manifest (a list of file names and their hashes):

```bash
python3 scripts/verify.py example/files example/manifest.csv
```

To make a manifest for your own files:

```bash
python3 scripts/make_manifest.py <folder> <manifest.csv>
```

Keep that manifest. If you make it again after a file changes, it records the changed file and the check will pass.

To run the tests on the scripts:

```bash
python3 -m unittest discover tests
```

Then follow the [workflow](WORKFLOW.md) to timestamp and store the files.

## Author

Paul Rekaris, Independent researcher. [ORCID 0009-0000-1338-9578](https://orcid.org/0009-0000-1338-9578)

## Licence

Text and templates: CC BY 4.0. Scripts: MIT. See [LICENSE](LICENSE).
