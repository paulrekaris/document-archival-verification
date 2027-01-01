# Check a file

Use this page to check a file that someone else has cited. You need 3 things:

- the file
- the SHA-256 hash published with the citation
- the timestamp proof (`.ots`) published with the file

A release should keep all three in one [verification package](WORKFLOW.md#phase-4-check-and-record-always). If a citation gives only a link to a platform page, look there for the package.

If there is no published hash, you cannot confirm that your file is the version cited. If there is no proof, you cannot check the date.

1. **Calculate the hash.** Run `shasum -a 256 <file>`. On Linux use `sha256sum`; on Windows use `certutil -hashfile <file> SHA256`.
2. **Compare it with the published hash.** If they match, you have the version cited. If not, your file is a different version or has been changed.
3. **Check the date.** At opentimestamps.org, drop in the `.ots` file first, then the file. Without the website, install the client with `pip install opentimestamps-client` and run `ots --no-bitcoin verify -d <hash> <file>.ots`, using the hash from step 1. It gives a block number and merkle root (a single hash that summarises the block's transactions). Look up that block in a block explorer such as mempool.space, and check that the merkle root matches. The block time is the date to rely on.

A new proof can be pending for some hours. Check again later.

A match shows that the file existed in this form by the block time. It does not show who wrote it or that its contents are correct.

## What you should see

- **Step 2:** the two hashes are identical, character for character.
- **Step 3, with `--no-bitcoin`:** a line such as `To verify manually, check that Bitcoin block N has merkleroot X`. Look up block N in a block explorer. The merkle root shown there must equal X. On opentimestamps.org, a confirmed proof shows the Bitcoin block and the date it attests.
- **Step 3, with a local Bitcoin node (without `--no-bitcoin`):** `Success! Bitcoin block N attests existence as of YYYY-MM-DD`.
- **A pending proof** shows no Bitcoin block number. It is provisional and depends on the public calendar servers. Do not rely on it for the date until the upgraded proof is published.
- **A folder checked against a manifest:** `python3 scripts/verify.py <folder> <manifest.csv>` prints `OK` for each matching file and exits cleanly. It prints `CHANGED`, `MISSING`, `EXTRA` or `OUTSIDE FOLDER` for anything else.

## If something does not match

| What you see | What it means | What to do |
|---|---|---|
| Your hash differs from the published hash | Your file is a different version or has been changed | Do not cite that copy. Get the file from another listed copy and test again |
| `File does not match original!` from the client | The file is not the one this proof covers | Check that you have the matching `.ots` file, then try another copy |
| Proof pending, no block number | The proof is not yet confirmed in Bitcoin | Check again later. Do not rely on it for the date |
| Block explorer unavailable | You cannot read the merkle root | Try another block explorer. The block is public |
| Arweave copy will not download | A new upload can take days | Try later, or use another copy |
| A repository record is withdrawn or missing | That custodian no longer serves the file | Use another copy and check its hash. The hash and proof apply to any identical copy |
| No published hash or proof | You cannot confirm the version or the date | Ask the author. Treat the file as unverified |

## Private documents

For a private file, the owner holds the file, the hash and the proof, and can give them to one person to check. That person follows the same 3 steps with what the owner sends. A match shows that the file the owner supplied existed by the block time. It does not show who wrote the file or whether the owner held other versions. Send the file and proof by a channel you trust, and do not publish them.
