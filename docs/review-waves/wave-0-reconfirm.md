# Wave 0 — re-confirm audit-changed entries

These 17 entries were already `human_reviewed` when the 2026-12-02 attribution audit reworded them (see `docs/responsibility-attribution-audit-2026-12-02.md`). They also appear in wave 7; this packet is the priority re-confirmation set.

Nothing in this packet changes YAML. After the reviewer ticks an entry and confirms, the sign-off commit sets `review.reviewed_on` to the confirmation date on this branch. Entries that do not pass should be reverted to `draft` with the blocker in `review.rationale`, or fixed with new evidence in a separate commit.

**Quote coverage** is an AI pre-check against the quotes stored in each entry, not a substitute for the review: `Supported` = the stored quote directly covers the wording; `Partial` = covers one side or part of it; `Gap` = the stored quote does not support a material part of the wording.

## Summary

| Entry | Owner | What changed | Quote coverage |
|---|---|---|---|
| `bedrock/encryption-at-rest` | Shared Responsibility | Customer sentence made specific (KMS keys) and moved to third person; AWS sentence unchanged. | Gap |
| `bedrock/key-management` | Shared Responsibility | Customer sentence clarified: customer creates and maintains the KMS keys; AWS sentence unchanged. | Gap |
| `ec2/authorization-policies` | Customer-owned | Customer sentence moved to third person; meaning unchanged; still customer-owned. | Supported |
| `ec2/encryption-in-transit` | Shared Responsibility | Classification changed from customer-owned to shared, aligning `overall` with the AWS-side sentence that was already present; customer sentence moved to third person. | Gap |
| `iam/authorization-policies` | Shared Responsibility | AWS sentence now says AWS operates IAM and provides the mechanisms; customer sentence moved to third person. | Partial |
| `iam/traffic-filtering` | Shared Responsibility | AWS sentence now says Access Analyzer generates findings; customer reviews findings and restricts access. | Partial |
| `rds/backup` | Shared Responsibility | AWS sentence adds that backups enable data recovery; customer sentence moved to third person. | Partial |
| `rds/encryption-at-rest` | Shared Responsibility | Customer sentence moved to third person (enables at creation, maintains KMS keys); AWS sentence unchanged. | Partial |
| `rds/key-management` | Shared Responsibility | Customer sentence reworded to selects and maintains KMS keys; AWS sentence unchanged. | Gap |
| `s3/authorization-policies` | Shared Responsibility | AWS sentence now names IAM and bucket policies; customer sentence moved to third person. | Partial |
| `s3/backup` | Shared Responsibility | AWS sentence says the features enable backup and retention; customer sentence moved to third person. | Partial |
| `s3/configuration-management` | Customer-owned | AWS sentence describes AWS Config providing configuration visibility; customer enables it and maintains rules. Still customer-owned. | Partial |
| `s3/encryption-at-rest` | Shared Responsibility | Customer sentence moved to third person (SSE-KMS/DSSE-KMS and key policies); AWS sentence unchanged. | Partial |
| `s3/incident-response` | Shared Responsibility | AWS and customer sentences reworded for clarity; meaning unchanged. | Supported |
| `s3/key-management` | Shared Responsibility | Customer sentence moved to third person; AWS sentence unchanged. | Partial |
| `s3/logging` | Shared Responsibility | AWS sentence now names CloudTrail and S3 server access logging; customer configures trails, access logs and destinations (GuardDuty removed from this logging entry). | Partial |
| `s3/traffic-filtering` | Shared Responsibility | AWS sentence names VPC endpoints, bucket policies and public access blocks; customer configures them. | Gap |

Coverage: Supported 2, Partial 10, Gap 5. Owner: 15 Shared Responsibility, 2 Customer-owned. Classification changed for 1 entry (`ec2/encryption-in-transit`).

## Entries

### `bedrock/encryption-at-rest`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** Customer sentence made specific (KMS keys) and moved to third person; AWS sentence unchanged.
- **Quote coverage (pre-check):** Gap — Quote is a generic AWS data-protection sentence; it does not mention KMS or customer key configuration.
- **Reviewer focus:** The quote does not directly support the KMS wording. Consider a Bedrock-specific encryption/KMS source.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides encryption for data at rest in Amazon Bedrock. | Configure encryption and manage keys as needed. |
| Current | Provides encryption for data at rest in Amazon Bedrock. | Configures encryption options and maintains the KMS keys used by Bedrock. |

- Source <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use AWS encryption solutions, along with all default security controls within AWS services."

- [ ] Re-confirmed

### `bedrock/key-management`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** Customer sentence clarified: customer creates and maintains the KMS keys; AWS sentence unchanged.
- **Quote coverage (pre-check):** Gap — Same generic data-protection quote; it does not mention KMS or key creation.
- **Reviewer focus:** The quote does not support the KMS wording. Consider a Bedrock KMS source.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides AWS KMS integration. | Manage KMS keys used for Bedrock encryption. |
| Current | Provides AWS KMS integration. | Creates and maintains the KMS keys used for Bedrock encryption. |

- Source <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use AWS encryption solutions, along with all default security controls within AWS services."

- [ ] Re-confirmed

### `ec2/authorization-policies`

- **Owner:** Customer-owned (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** Customer sentence moved to third person; meaning unchanged; still customer-owned.
- **Quote coverage (pre-check):** Supported — Quote describes configuring IAM roles attached to instances and their permissions.
- **Reviewer focus:** Confirm the rewording preserves the quoted duty.

| | AWS | Customer |
|---|---|---|
| Before audit | — | Configuring the IAM roles that are attached to the instance and the permissions associated with those roles. |
| Current | — | Configures and maintains the IAM roles attached to instances and the permissions associated with those roles. |

- Source <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Configuring the IAM roles that are attached to the instance and the permissions associated with those roles."

- [ ] Re-confirmed

### `ec2/encryption-in-transit`

- **Owner:** Shared Responsibility (changed from Customer-owned)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** Classification changed from customer-owned to shared, aligning `overall` with the AWS-side sentence that was already present; customer sentence moved to third person.
- **Quote coverage (pre-check):** Gap — The only quote supports the customer-side TLS duty. Nothing in this entry supports the AWS-side sentence about encrypting the global network.
- **Reviewer focus:** Highest-risk re-confirmation: add an AWS source covering network encryption, or keep the entry customer-owned.

| | AWS | Customer |
|---|---|---|
| Before audit | Encrypts traffic on the AWS global network at the physical layer. | Use an encryption protocol such as TLS between clients and your instances. |
| Current | Encrypts traffic on the AWS global network at the physical layer. | Configures an encryption protocol such as TLS between clients and its instances. |

- Source <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "It is your responsibility to use an encryption protocol, such as Transport Layer Security (TLS), to encrypt sensitive data in transit between clients and your Amazon EC2 instances."

- [ ] Re-confirmed

### `iam/authorization-policies`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** AWS sentence now says AWS operates IAM and provides the mechanisms; customer sentence moved to third person.
- **Quote coverage (pre-check):** Partial — Intro quote supports the IAM service; the Access Analyzer quote supports validation. Creating users, roles and policies is implied by the service description.
- **Reviewer focus:** Confirm the split reads as capability (AWS) versus identity/policy operation (customer).

| | AWS | Customer |
|---|---|---|
| Before audit | Provides IAM infrastructure, authentication and authorization services. | Create and manage users, groups, roles and policies; validate them with IAM Access Analyzer. |
| Current | Operates the IAM service and provides authentication and authorization mechanisms. | Creates and maintains users, groups, roles, and policies, and validates them with IAM Access Analyzer. |

- Source <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html> — "AWS Identity and Access Management (IAM) is a web service that helps you securely control access to AWS resources."
- Source <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "IAM Access Analyzer provides more than 100 policy checks and actionable recommendations to help you author secure and functional policies."

- [ ] Re-confirmed

### `iam/traffic-filtering`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** AWS sentence now says Access Analyzer generates findings; customer reviews findings and restricts access.
- **Quote coverage (pre-check):** Partial — The quote advises verifying whether public or cross-account access is required. It does not mention Access Analyzer findings (another IAM entry cites the quote that does).
- **Reviewer focus:** Add a source for the Access Analyzer findings sentence or adjust the AWS side.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides IAM Access Analyzer for public and cross-account access findings. | Verify and restrict public and cross-account access. |
| Current | Provides IAM Access Analyzer, which generates findings for public and cross-account access. | Reviews findings and restricts public and cross-account access. |

- Source <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "Before you grant permissions for public or cross-account access in AWS, we recommend that you verify if such access is required."

- [ ] Re-confirmed

### `rds/backup`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** AWS sentence adds that backups enable data recovery; customer sentence moved to third person.
- **Quote coverage (pre-check):** Partial — Quote supports AWS running backups. Retention, snapshot copies and restore testing are not covered by this quote.
- **Reviewer focus:** Confirm the customer-side details are acceptable without a direct quote.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides automated backups and snapshots. | Configure retention, copy snapshots and test restores. |
| Current | Provides automated backups and snapshots that enable data recovery. | Configures and maintains retention, snapshot copies, and restore testing. |

- Source <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "You don't have to configure security access for processes that Amazon RDS manages. These include creating backups."

- [ ] Re-confirmed

### `rds/encryption-at-rest`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** Customer sentence moved to third person (enables at creation, maintains KMS keys); AWS sentence unchanged.
- **Quote coverage (pre-check):** Partial — Quote supports encryption at rest generally. It does not mention enabling at creation, KMS keys, or AES-256 (named in the AWS sentence).
- **Reviewer focus:** Confirm the customer-side details and the AES-256 claim are acceptable.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides Amazon RDS encryption using AES-256. | Enable encryption at DB instance creation; manage KMS keys. |
| Current | Provides Amazon RDS encryption using AES-256. | Enables encryption at DB instance creation and maintains the KMS keys. |

- Source <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Use Amazon RDS encryption to secure your DB instances and snapshots at rest."

- [ ] Re-confirmed

### `rds/key-management`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** Customer sentence reworded to selects and maintains KMS keys; AWS sentence unchanged.
- **Quote coverage (pre-check):** Gap — Quote describes AES-256 encryption on the DB host; it does not mention KMS or customer key selection.
- **Reviewer focus:** Consider a KMS-specific RDS source.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides AWS KMS integration for RDS encryption. | Choose and manage KMS keys used to encrypt DB instances and snapshots. |
| Current | Provides AWS KMS integration for RDS encryption. | Selects and maintains the KMS keys used to encrypt DB instances and snapshots. |

- Source <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Amazon RDS encryption uses the industry standard AES-256 encryption algorithm to encrypt your data on the server that hosts your DB instance."

- [ ] Re-confirmed

### `s3/authorization-policies`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** AWS sentence now names IAM and bucket policies; customer sentence moved to third person.
- **Quote coverage (pre-check):** Partial — Quote supports managing access with IAM roles and service configurations. Bucket policies are not named in the quote.
- **Reviewer focus:** Confirm the AWS-side mechanism list is acceptable.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides IAM integration and access management features. | Manage access to data using IAM roles and other service configurations to apply appropriate permissions. |
| Current | Provides AWS IAM and S3 bucket policies that enable access control. | Creates and maintains IAM policies and bucket policies to apply least-privilege permissions. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Managing access to your data using IAM roles and other service configurations to apply the appropriate permissions."

- [ ] Re-confirmed

### `s3/backup`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** AWS sentence says the features enable backup and retention; customer sentence moved to third person.
- **Quote coverage (pre-check):** Partial — Quote supports live replication only; versioning, Object Lock and AWS Backup plans are not covered.
- **Reviewer focus:** Confirm the additional features are acceptable without separate quotes.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides S3 Versioning, Replication, Object Lock and AWS Backup integration. | Configure versioning, replication, Object Lock and backup plans. |
| Current | Provides S3 Versioning, Replication, Object Lock, and AWS Backup integration that enable backup and retention. | Configures and maintains versioning, replication, Object Lock, and backup plans. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/data-protection.html> — "You can use live replication to enable automatic, asynchronous copying of objects across Amazon S3 buckets."

- [ ] Re-confirmed

### `s3/configuration-management`

- **Owner:** Customer-owned (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** AWS sentence describes AWS Config providing configuration visibility; customer enables it and maintains rules. Still customer-owned.
- **Quote coverage (pre-check):** Partial — Quote is "Enable AWS Config" (supports the customer action). The configuration-visibility and rules wording is not in the quote.
- **Reviewer focus:** Confirm the AWS-side description or consider a fuller quote.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides AWS Config and S3 security best practices. | Enable AWS Config and audit bucket configuration. |
| Current | Provides AWS Config, which enables visibility into resource configuration and change history. | Enables and maintains AWS Config rules and audits bucket configuration. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/vulnerability-analysis-and-management.html> — "Enable AWS Config"

- [ ] Re-confirmed

### `s3/encryption-at-rest`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** Customer sentence moved to third person (SSE-KMS/DSSE-KMS and key policies); AWS sentence unchanged.
- **Quote coverage (pre-check):** Partial — Quote supports default SSE-S3 encryption; customer key options are not covered.
- **Reviewer focus:** Confirm the customer-side wording.

| | AWS | Customer |
|---|---|---|
| Before audit | Encrypts new objects by default with SSE-S3 and manages the service-side keys. | Choose SSE-KMS/DSSE-KMS when key control is required; manage KMS key policies. |
| Current | Encrypts new objects by default with SSE-S3 and manages the service-side keys. | Configures SSE-KMS or DSSE-KMS and maintains the KMS key policies when key control is required. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "Amazon S3 now applies server-side encryption with Amazon S3 managed keys (SSE-S3) as the base level of encryption for every bucket in Amazon S3."

- [ ] Re-confirmed

### `s3/incident-response`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-11
- **What changed:** AWS and customer sentences reworded for clarity; meaning unchanged.
- **Quote coverage (pre-check):** Supported — Quote names enabling CloudTrail or GuardDuty detective controls for S3.
- **Reviewer focus:** Confirm the split (AWS provides detection, customer enables and responds).

| | AWS | Customer |
|---|---|---|
| Before audit | Provides CloudTrail and GuardDuty detection for S3. | Enable detection and respond to S3 incidents. |
| Current | Provides AWS CloudTrail and Amazon GuardDuty detection services that enable S3 incident detection. | Enables and maintains detection and responds to S3 incidents. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Enabling detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3."

- [ ] Re-confirmed

### `s3/key-management`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** Customer sentence moved to third person; AWS sentence unchanged.
- **Quote coverage (pre-check):** Partial — Quote supports choosing SSE-KMS/DSSE-KMS; AWS management of SSE-S3 keys is not in the quote.
- **Reviewer focus:** Confirm both sides.

| | AWS | Customer |
|---|---|---|
| Before audit | Manages SSE-S3 keys; integrates with AWS KMS for SSE-KMS. | Manage KMS key policies and key lifecycle when using SSE-KMS. |
| Current | Manages SSE-S3 keys; integrates with AWS KMS for SSE-KMS. | Creates and maintains KMS key policies and key lifecycle when using SSE-KMS. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "If you want to set a different default encryption configuration in the destination bucket, you can use SSE-KMS or DSSE-KMS."

- [ ] Re-confirmed

### `s3/logging`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** AWS sentence now names CloudTrail and S3 server access logging; customer configures trails, access logs and destinations (GuardDuty removed from this logging entry).
- **Quote coverage (pre-check):** Partial — Quote mentions CloudTrail and GuardDuty as detective controls. It does not mention S3 server access logging or log destinations.
- **Reviewer focus:** Confirm the customer sentence and consider an S3 logging source.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides CloudTrail and S3 access logging features. | Enable detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3. |
| Current | Provides AWS CloudTrail and S3 server access logging that enable logging of S3 API activity and access requests. | Configures and maintains trails, server access logs, and log destinations. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Enabling detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3."

- [ ] Re-confirmed

### `s3/traffic-filtering`

- **Owner:** Shared Responsibility (unchanged)
- **Review before audit:** `human_reviewed`, reviewed 2026-11-05
- **What changed:** AWS sentence names VPC endpoints, bucket policies and public access blocks; customer configures them.
- **Quote coverage (pre-check):** Gap — Quote is generic about managing access with IAM roles and service configurations; it does not name VPC endpoints or public access blocks.
- **Reviewer focus:** Consider an S3 network/access source, or narrow the mechanism list.

| | AWS | Customer |
|---|---|---|
| Before audit | Provides network isolation and VPC endpoints. | Configure bucket policies, public access blocks, and VPC endpoints. |
| Current | Provides VPC endpoints, bucket policies, and public access block mechanisms that enable network and access control for S3. | Configures and maintains bucket policies, public access blocks, and VPC endpoint policies to control access to buckets. |

- Source <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Managing access to your data using IAM roles and other service configurations to apply the appropriate permissions."

- [ ] Re-confirmed
