# When to use this method

Numbers in square brackets refer to the [references](STANDARDS.md#references).

## When a Bitcoin timestamp adds something a DOI and hash do not

A Zenodo DOI [7] and a published SHA-256 [1] let a reader check 2 things: that a file is the version cited, and that it has not changed since the hash was recorded. For ordinary citation integrity, that is enough.

A Bitcoin timestamp through OpenTimestamps [2, 3] adds one more claim: that the exact file existed by the time of a given Bitcoin block. Once the proof is upgraded, a reader can check that claim without relying on any repository's own record of the date. It matters most when the date a file existed may later be disputed, or when you do not want to rely on one platform to hold both the file and the hash. Otherwise the timestamp is optional. The [release guide](WORKFLOW.md#release-guide) says which releases need one.

A timestamp does not show that the contents are correct, who wrote the file, or that it is lawful to publish.

## Where this method sits

| Approach | A reader can check | It does not | It suits you when |
|---|---|---|---|
| OpenTimestamps alone [2, 3] | A file existed by a Bitcoin block time and is unchanged | Give guidance on copies, citation or versions | You only need the date proof |
| Data repository DOI [7] and published SHA-256 [1] | A file is the version cited and has not changed | Give a date that does not rest on the repository's own record | Ordinary citation integrity is enough |
| Web archiving tools such as Perma.cc [40], ArchiveBox [41] and the Wayback Machine [42] | What a web page showed when it was captured | Cover documents you release yourself | You are preserving web pages |
| Institutional practice: OAIS systems [25], LOCKSS [4] and the NDSA levels [13] | Fixity, several independent copies and access under policy | Offer a short checklist for an individual | An archive or records office already has the infrastructure |
| This method | The version cited, that it is unchanged since hashing, that it existed by the block time, and where the copies are | Act as a full preservation system, or guarantee that any copy lasts | An individual or small group wants the combination, with the limits stated |

Most of the pieces already exist. This method packages them as a short checklist for people who do not run an institutional archive, and it states the limits in plain language.
