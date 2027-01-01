# How to cite

## APA 7

Rekaris, P. (2026). *Document Archival and Timestamp Verification* (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25738431

## BibTeX

```bibtex
@software{rekaris_document_archival,
  author  = {Rekaris, Paul},
  title   = {Document Archival and Timestamp Verification},
  year    = {2026},
  version = {1.0.0},
  doi     = {10.5281/zenodo.25738431},
  url     = {https://doi.org/10.5281/zenodo.25738431}
}
```

Machine readable metadata: [CITATION.cff](CITATION.cff) [45].

## Citing a stamped file

A citation that relies on a timestamp should give the version, the SHA-256 and where the proof is kept. The DOI identifies the work, as the data citation principles ask [47]. The hash shows which file was cited, and the proof shows when it existed by. Replace the bracketed parts.

Plain text:

> Author. (Year). *Title* (Version x.y.z). Publisher. [DOI]. SHA-256: [64 characters]. Timestamp proof: [address of the `.ots` file or verification package].

BibTeX:

```bibtex
@misc{key,
  author = {Author},
  title  = {Title},
  year   = {Year},
  note   = {Version x.y.z. SHA-256: [64 characters]. Timestamp proof: [address]},
  doi    = {[DOI]}
}
```

## This release

The SHA-256 of the release ZIP is in the Zenodo description and the GitHub release notes. This release has no timestamp proof or Arweave copy, so the hash does not show when the files existed.

For later versions, use "New version" on the Zenodo record so that the versions stay linked under one concept DOI.

## Related work

Rekaris, P. *Documentation Gap Analysis: Independent Audit of TGA COVID-19 Vaccine Safety Monitoring Plan*. https://doi.org/10.5281/zenodo.17731054
