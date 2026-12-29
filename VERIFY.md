# Check a file

Use this page to check a file that someone else has cited. You need 3 things:

- the file
- the SHA-256 hash published with the citation
- the timestamp proof (`.ots`) published with the file

If there is no published hash, you cannot confirm that your file is the version cited. If there is no proof, you cannot check the date.

1. **Calculate the hash.** Run `shasum -a 256 <file>`. On Linux use `sha256sum`; on Windows use `certutil -hashfile <file> SHA256`.
2. **Compare it with the published hash.** If they match, you have the version cited. If not, your file is a different version or has been changed.
3. **Check the date.** At opentimestamps.org, drop in the `.ots` file first, then the file. Without the website, install the client with `pip install opentimestamps-client` and run `ots --no-bitcoin verify -d <hash> <file>.ots`, using the hash from step 1. It gives a block number and merkle root (a single hash that summarises the block's transactions). Look up that block in a block explorer such as mempool.space, and check that the merkle root matches. The block time is the date to rely on.

A new proof can be pending for some hours. Check again later.

A match shows that the file existed in this form by the block time. It does not show who wrote it or that its contents are correct.
