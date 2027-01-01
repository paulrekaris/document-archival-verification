# Versioning and updates


Numbers in square brackets refer to the [references](STANDARDS.md#references).

| Change | Number [19] | Timestamp? |
|---|---|---|
| Fundamental change to scope, method or conclusions | X.0.0 | Yes |
| New substantive content | x.Y.0 | If it will be cited or relied on |
| Minor corrections and metadata | x.y.Z | Normally no |
| Before a legal, regulatory or parliamentary submission | Current version | Yes |
| Stable version after a long quiet period | Current version | Yes |

- Keep a change log, with unreleased changes at the top [20].
- Treat released files as fixed. Correct by issuing a new version [21, 22].
- Repository records are snapshots. Refresh them at releases, or sooner for a material error.
- On Zenodo, use a new version for a file change. An owner can also make minor corrections to files under the same DOI, if the edit starts within 30 days of publication and is published within 45 days [23]. Metadata can be edited without a new version.
- A DOI therefore does not show that a file is unchanged. Check the file against its hash.
- Each version's archive record names the version it replaces and the version that replaces it [22, 34]. Keep earlier records.
- If SHA-256 is ever considered too weak, hash the same file with a stronger algorithm and stamp that hash as a new proof. Keep the original proof, which still shows the earlier date [39].
