# Case study

## A DOI record that was nearly removed

From the [archival verification records](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/blockchain-and-archival-verification/README.md) of my TGA audit:

> In late 2026, a repository holding a research dataset notified this depositor that the record breached its terms and would be removed. The depositor had been transparent in the record's metadata about where else the work was held, and earlier versions of the record had been published without objection. The record had already been cited and indexed elsewhere, meaning its removal risked breaking established links. This depositor sought a review, and the record was retained following negotiation with senior repository staff and agreement on a practical solution.
>
> **The risk.** A DOI does not, by itself, guarantee the continued availability of the underlying content. Copying a record across platforms provides protection against the failure of any one platform, but each repository operates under its own policies and retains its own authority over deposited content. A record can therefore be removed or restricted at any time, independently of any technical failure, including where the depositor believes the deposit complies with the repository's requirements and earlier versions were accepted.
>
> **Lessons.** Depositors should examine each repository's deposit policies before depositing, including provisions concerning separate identifiers, duplicate deposits, licensing and metadata, and should not assume that a deposit accepted today is guaranteed to remain hosted. Each repository should have a distinct preservation or dissemination role, with one clearly designated primary record for citation. Where removal cannot be avoided, the depositor should seek deaccession rather than deletion, so that the DOI continues to resolve to a landing page. A DOI alone should not be relied upon to establish the identity or contents of a particular release. The release file, its hash where recorded and independently verifiable timestamp evidence should be preserved separately from the repository record, which provides an independent means of establishing what was released and when, even if a repository subsequently restricts or removes the deposited material.

## Cyber incidents

### British Library, October 2023

A ransomware attack encrypted or destroyed much of the Library's servers. Its review reports that recovery was hampered by ageing infrastructure. [British Library, cyber incident review, 8 March 2024](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf)

**Lesson:** a large, established institution can lose access to its holdings and services for a long time. Keep a copy that does not depend on its systems.

### CloudNordic, August 2023

A ransomware attack on this Danish host encrypted servers along with primary and secondary backups, and most customers lost their data. [The Register, 23 August 2023](https://www.theregister.com/2023/08/23/ransomware_wipes_cloudnordic)

**Lesson:** backups held by the same provider on a connected network can fail together. Keep one copy elsewhere, under your own control.

### Internet Archive, October 2024

Denial of service attacks and a breach of user account data took services offline. The Wayback Machine resumed on 13 October and other services returned in stages. [Internet Archive, services update, October 2024](https://blog.archive.org/tag/ddos/)

**Lesson:** an archive can be unavailable when needed, even if its holdings survive. Do not make any one archive the only route to a document.

## Recent outages, as at 29 December 2026

Both events were still developing on that date.

### Springer Nature

The publisher took Nature, SpringerLink and other systems offline after finding evidence of a cybersecurity incident on 24 December, and expects a phased return. It reports no evidence that research records were affected. [BleepingComputer, 28 December 2026](https://www.bleepingcomputer.com/news/security/academic-publishing-giant-springer-nature-hit-by-cyberattack/)

**Lesson:** a DOI or publisher link is of little use while the site behind it is down. Keep your own copy of material you rely on.

### Harvard Dataverse

The repository's status notice announced an outage over the winter break, with gradual restoration expected in the week of 4 January 2027. It gives no cause, and no attack or data loss has been confirmed. [Harvard Dataverse status page](https://support.dataverse.harvard.edu/status); [CASRAI](https://casrai.org/news/harvard-dataverse-offline-january-2027)

The Harvard Crimson, the university's student newspaper, reported that a Harvard spokesperson later said Dataverse was taken offline because of cybersecurity risks. It also reported speculation linking the outage to allegations of fabricated data, and noted there was no evidence for this. [The Harvard Crimson, 29 December 2026](https://www.thecrimson.com/article/2026/12/29/harvard-research-shutdown-cybersecurity/)

**Lesson:** a deposit can be unreachable even when nothing has been lost. Keep a second route to the data.

## Worked example: an audit release

I applied the method to my independent audit of TGA COVID-19 vaccine safety monitoring: release 1.9.7, SHA-256 `284a2bb9dd241a17f29540568b9281b022862d71bdbfe2b1cd6eac9d5a33172b`, Bitcoin block 978564, Arweave transaction `0Z_o90rpkDl3pGeIOERfsBtg6v5YLPZ4cmbmhognPvc`.

A download of the Arweave copy had the same SHA-256 as the release ZIP. The timestamp shows that this file existed by the time of the block. It does not show that the audit's ratings are correct.

To [check it yourself](VERIFY.md), download the [release ZIP from Arweave](https://turbo-gateway.com/0Z_o90rpkDl3pGeIOERfsBtg6v5YLPZ4cmbmhognPvc) and the [timestamp proof](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/blockchain-and-archival-verification/TGA-COVID19-Vaccine-Safety-Monitoring-Audit-1.9.7.zip.ots).

## Source pages

- [Blockchain and archival verification records](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/blockchain-and-archival-verification/README.md), including this case study
- [Release workflow checklist](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/audit-governance/release-checklist.md)
- [Version control policy](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/audit-governance/version-control-policy.md)
- [Version history](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/audit-governance/version-history.md)
- [Permanent archive records (PDF)](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/blockchain-and-archival-verification/permanent-archive-records-2026-12-22.pdf)
- [Evidence storage methodology](https://github.com/paulrekaris/TGA-COVID19-Vaccine-Safety-Monitoring-Audit/blob/main/audit-governance/evidence-storage.md)
