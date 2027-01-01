# Review worksheet

Generated from `data/services/` on 2027-01-01. Regenerate with `python scripts/build_review_worksheet.py`.

Use this as the reading checklist for the service pass. Review the rendered page for each service (`site` build: `/services/<id>/`), then record sign-off in the YAML by setting `review.status: human_reviewed` and `review.reviewed_on`. Never mark an entry reviewed without checking the quote and the ownership split. See `docs/review-guide.md`.

Rubric per entry:

1. **Quote** — verbatim, at most 200 characters, from the linked source, and it supports both sentences.
2. **Actor** — who performs the action? AWS as provider must not claim a control the customer operates.
3. **Owner type** — `shared` only when both sentences name a distinct part; otherwise the sole owner or `not_stated`.
4. **Specificity** — names the concrete mechanism for this service.
5. **Style** — AWS `provides/operates ... that enables ...`; customer `configures/manages/maintains ...`.
6. **Sign-off** — only after 1–5 pass; do not change sources or quotes in a review PR.

Legend: `[x]` = currently `human_reviewed`, `[ ]` = `draft`. Wave 0 entries are checked because they were reviewed before the audit; re-confirm them first.

## Wave 0 — Re-confirm audit-changed entries (17 entries)

These entries were already `human_reviewed` before the 2026-12-02 attribution audit changed their wording (see `docs/responsibility-attribution-audit-2026-12-02.md`). They also appear in wave 7. Re-confirm the updated wording against the quotes before ticking.

- [x] **`bedrock/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides encryption for data at rest in Amazon Bedrock.
  - **Customer:** Configures encryption options and maintains the KMS keys used by Bedrock.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use AWS encryption solutions, along with all default security controls within AWS services."

- [x] **`bedrock/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS KMS integration.
  - **Customer:** Creates and maintains the KMS keys used for Bedrock encryption.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use AWS encryption solutions, along with all default security controls within AWS services."

- [x] **`ec2/authorization-policies`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **Customer:** Configures and maintains the IAM roles attached to instances and the permissions associated with those roles.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Configuring the IAM roles that are attached to the instance and the permissions associated with those roles."

- [x] **`ec2/encryption-in-transit`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Encrypts traffic on the AWS global network at the physical layer.
  - **Customer:** Configures an encryption protocol such as TLS between clients and its instances.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "It is your responsibility to use an encryption protocol, such as Transport Layer Security (TLS), to encrypt sensitive data in transit between clients and your Amazon EC2 instances."

- [x] **`iam/authorization-policies`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Operates the IAM service and provides authentication and authorization mechanisms.
  - **Customer:** Creates and maintains users, groups, roles, and policies, and validates them with IAM Access Analyzer.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html> — "AWS Identity and Access Management (IAM) is a web service that helps you securely control access to AWS resources."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "IAM Access Analyzer provides more than 100 policy checks and actionable recommendations to help you author secure and functional policies."

- [x] **`iam/traffic-filtering`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides IAM Access Analyzer, which generates findings for public and cross-account access.
  - **Customer:** Reviews findings and restricts public and cross-account access.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "Before you grant permissions for public or cross-account access in AWS, we recommend that you verify if such access is required."

- [x] **`rds/backup`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides automated backups and snapshots that enable data recovery.
  - **Customer:** Configures and maintains retention, snapshot copies, and restore testing.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "You don't have to configure security access for processes that Amazon RDS manages. These include creating backups."

- [x] **`rds/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides Amazon RDS encryption using AES-256.
  - **Customer:** Enables encryption at DB instance creation and maintains the KMS keys.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Use Amazon RDS encryption to secure your DB instances and snapshots at rest."

- [x] **`rds/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS KMS integration for RDS encryption.
  - **Customer:** Selects and maintains the KMS keys used to encrypt DB instances and snapshots.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Amazon RDS encryption uses the industry standard AES-256 encryption algorithm to encrypt your data on the server that hosts your DB instance."

- [x] **`s3/authorization-policies`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides AWS IAM and S3 bucket policies that enable access control.
  - **Customer:** Creates and maintains IAM policies and bucket policies to apply least-privilege permissions.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Managing access to your data using IAM roles and other service configurations to apply the appropriate permissions."

- [x] **`s3/backup`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides S3 Versioning, Replication, Object Lock, and AWS Backup integration that enable backup and retention.
  - **Customer:** Configures and maintains versioning, replication, Object Lock, and backup plans.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/data-protection.html> — "You can use live replication to enable automatic, asynchronous copying of objects across Amazon S3 buckets."

- [x] **`s3/configuration-management`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS Config, which enables visibility into resource configuration and change history.
  - **Customer:** Enables and maintains AWS Config rules and audits bucket configuration.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/vulnerability-analysis-and-management.html> — "Enable AWS Config"

- [x] **`s3/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Encrypts new objects by default with SSE-S3 and manages the service-side keys.
  - **Customer:** Configures SSE-KMS or DSSE-KMS and maintains the KMS key policies when key control is required.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "Amazon S3 now applies server-side encryption with Amazon S3 managed keys (SSE-S3) as the base level of encryption for every bucket in Amazon S3."

- [x] **`s3/incident-response`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS CloudTrail and Amazon GuardDuty detection services that enable S3 incident detection.
  - **Customer:** Enables and maintains detection and responds to S3 incidents.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Enabling detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3."

- [x] **`s3/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Manages SSE-S3 keys; integrates with AWS KMS for SSE-KMS.
  - **Customer:** Creates and maintains KMS key policies and key lifecycle when using SSE-KMS.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "If you want to set a different default encryption configuration in the destination bucket, you can use SSE-KMS or DSSE-KMS."

- [x] **`s3/logging`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides AWS CloudTrail and S3 server access logging that enable logging of S3 API activity and access requests.
  - **Customer:** Configures and maintains trails, server access logs, and log destinations.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Enabling detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3."

- [x] **`s3/traffic-filtering`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides VPC endpoints, bucket policies, and public access block mechanisms that enable network and access control for S3.
  - **Customer:** Configures and maintains bucket policies, public access blocks, and VPC endpoint policies to control access to buckets.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Managing access to your data using IAM roles and other service configurations to apply the appropriate permissions."

## Wave 1 — Network and edge (41 entries)

- [ ] **`elb/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for Elastic Load Balancing resources.
  - **Customer:** Write IAM policies that grant least-privilege access to load balancers and target groups.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/load-balancer-authentication-access-control.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Elastic Load Balancing resources."

- [ ] **`elb/certificates`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Certificate Manager, which enables certificate issuance and deployment on load balancers.
  - **Customer:** Requests, renews, and replaces the certificates used by each secure listener before they expire.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/https-listener-certificates.html> — "We recommend that you create certificates for your load balancer using AWS Certificate Manager (ACM)."
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/https-listener-certificates.html> — "You must ensure that you renew or replace each certificate for your load balancer before its validity period ends."

- [ ] **`elb/data-classification`** — Customer-owned · `draft`
  - **Customer:** Maintain control over the content hosted on AWS and classify it according to your requirements.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`elb/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Distributes incoming traffic across multiple instances in one or more Availability Zones.
  - **Customer:** Specify the subnets and Availability Zones where the load balancer nodes are placed.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/disaster-recovery-resiliency.html> — "Distributes incoming traffic across multiple instances in a single Availability Zone or multiple Availability Zones."
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/infrastructure-security.html> — "When you create a load balancer, you can specify one or more subnets for the load balancer nodes."

- [ ] **`elb/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts each access log file before it is stored in your S3 bucket when SSE-S3 is enabled.
  - **Customer:** Enable server-side encryption with Amazon S3-managed keys on the bucket that receives access logs.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/data-protection.html> — "Elastic Load Balancing automatically encrypts each access log file before it is stored in your S3 bucket."
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/data-protection.html> — "If you enable server-side encryption with Amazon S3-managed encryption keys (SSE-S3) for your S3 bucket for Elastic Load Balancing access logs"

- [ ] **`elb/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Terminates HTTPS and TLS traffic from clients at the load balancer.
  - **Customer:** Configure a secure listener with the cipher suites, protocol versions, and certificate your application requires.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/data-protection.html> — "Elastic Load Balancing simplifies the process of building secure web applications by terminating HTTPS and TLS traffic from clients at the load balancer."
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/data-protection.html> — "When you configure a secure listener, you specify the cipher suites and protocol versions that are supported by your application, and a server certificate to install on your load balancer."

- [ ] **`elb/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides optional access logs that capture detailed information about requests sent to the load balancer.
  - **Customer:** Enables and maintains access logs and the S3 bucket or CloudWatch Logs destination that stores them.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-access-logs.html> — "Access logs is an optional feature of Elastic Load Balancing that is disabled by default."
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-access-logs.html> — "After you enable access logs for your load balancer, Elastic Load Balancing captures the logs and stores them in the Amazon S3 bucket that you specify as compressed files."

- [ ] **`elb/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`elb/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides internet-facing and internal load balancers in a VPC that enable network placement and traffic control.
  - **Customer:** Configures and maintains security groups so load balancers and targets accept traffic only from intended clients.
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/infrastructure-security.html> — "When you create a load balancer in a VPC, it can be either internet-facing or internal."
  - **Source:** <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/infrastructure-security.html> — "Configure the security groups for your Application Load Balancers and Classic Load Balancers to accept traffic only from specific clients."

- [ ] **`route53/application-api-security`** — Shared Responsibility · `draft`
  - **AWS:** Provides DNSSEC signing that signs every response for a hosted zone using public key cryptography.
  - **Customer:** Enables and maintains DNSSEC signing for the hosted zones that need response integrity validation.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html> — "When you use DNSSEC signing, every response for a hosted zone is signed using public key cryptography."
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html> — "You can work with DNSSEC signing in the AWS Management Console or programmatically with the API."

- [ ] **`route53/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for Route 53 resources.
  - **Customer:** Write IAM policies that control who can register domains, change records, and manage hosted zones.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam.html> — "AWS Identity and Access Management (IAM) requires you to authenticate that you're an approved AWS user."

- [ ] **`route53/data-classification`** — Customer-owned · `draft`
  - **Customer:** Maintain control over the content hosted on AWS and classify it according to your requirements.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`route53/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Operates Route 53 as a global service with separate control and data planes.
  - **Customer:** Configure health checks and routing policies to fail over between resources and Regions.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/disaster-recovery-resiliency.html> — "Route 53 divides its functionality into a control and a data plane."
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/disaster-recovery-resiliency.html> — "You can configure Route 53 health checks to check the health of resources that you create in specific Regions, such as Amazon EC2 instances and Elastic Load Balancing load balancers."

- [ ] **`route53/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Manages zone-signing keys for DNSSEC signing.
  - **Customer:** Manage the key-signing key, including rotating it, using an asymmetric customer managed key in AWS KMS.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html> — "You are responsible for KSK management, which includes rotating it if needed. ZSK management is performed by Route 53."

- [ ] **`route53/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides public DNS query logging that enables logging of queries received by hosted zones.
  - **Customer:** Configures and maintains query logging and the CloudWatch Logs log group that receives the logs.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html> — "You can configure Amazon Route 53 to log information about the public DNS queries that Route 53 receives"
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html> — "After you configure query logging, Route 53 will send logs to CloudWatch Logs."

- [ ] **`route53/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Provides Route 53 health checks and CloudWatch metrics for monitoring resources.
  - **Customer:** Create health checks and CloudWatch alarms that match your availability requirements.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/logging-monitoring.html> — "You can monitor your resources by creating Route 53 health checks, which use CloudWatch to collect and process raw data into readable, near real-time metrics."

- [ ] **`route53/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`shield/application-api-security`** — Shared Responsibility · `draft`
  - **AWS:** Provides automatic application layer DDoS mitigation through Shield Advanced.
  - **Customer:** Configure automatic mitigation to count or block the requests that are part of an attack.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary-capabilities.html> — "You can configure Shield Advanced to respond automatically to mitigate application layer (layer 7) attacks against your protected resources."

- [ ] **`shield/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Provides DDoS detection and mitigation for applications running on AWS.
  - **Customer:** Design the application architecture for the level of DDoS resiliency it needs.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html> — "Shield provides DDoS detection and mitigation benefits for all applications running on AWS"
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html> — "the decisions that you make when you design your application architecture will influence your level of DDoS resiliency."

- [ ] **`shield/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Provides the Shield Response Team to assist during a DDoS attack.
  - **Customer:** Contact the SRT during an attack and work with them on custom mitigations.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary-capabilities.html> — "As an AWS Shield Advanced customer, you can contact the SRT at any time for assistance during a DDoS attack that affects the availability of your application."

- [ ] **`shield/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Provides real-time metrics and reports for events and attacks on protected resources.
  - **Customer:** Associate Route 53 health checks and review the metrics to inform detection and response.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary-capabilities.html> — "Shield Advanced gives you access to advanced, real-time metrics and reports for extensive visibility into events and attacks on your protected AWS resources."
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary-capabilities.html> — "You can use Amazon Route 53 health checks with Shield Advanced to inform event detection and mitigation."

- [ ] **`shield/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`shield/threat-detection`** — Shared Responsibility · `draft`
  - **AWS:** Provides automatic Shield Standard protection against common network and transport layer DDoS attacks.
  - **Customer:** Subscribe to Shield Advanced for expanded protection and configure the protections you need.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html> — "All AWS customers benefit from the automatic protection of Shield Standard, at no additional charge."
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html> — "For higher levels of protection against attacks, you can subscribe to AWS Shield Advanced."

- [ ] **`shield/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides Shield Standard and Shield Advanced DDoS protections at layers 3, 4, and 7.
  - **Customer:** Add protection to your resources and configure the traffic controls for each protected resource.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html> — "AWS Shield Standard and AWS Shield Advanced provide protections against Distributed Denial of Service (DDoS) attacks for AWS resources"
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary.html> — "When you subscribe to Shield Advanced and add protection to your resources, Shield Advanced provides expanded DDoS attack protection for those resources."

- [ ] **`vpc/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for Amazon VPC resources.
  - **Customer:** Write IAM policies that grant least-privilege access to VPC resources.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon VPC resources."

- [ ] **`vpc/data-classification`** — Customer-owned · `draft`
  - **Customer:** Maintain control over the content hosted on AWS and classify it according to your requirements.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`vpc/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Builds the global infrastructure on Regions and Availability Zones with redundant networking.
  - **Customer:** Configure VPC topology and subnets to meet the resilience requirements of each workload.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/disaster-recovery-resiliency.html> — "The AWS global infrastructure is built around AWS Regions and Availability Zones."
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/disaster-recovery-resiliency.html> — "You can configure your VPCs to meet the resilience requirements for your workloads."

- [ ] **`vpc/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Provides Nitro-based encryption in transit and VPC Encryption Controls that enable encryption enforcement.
  - **Customer:** Configures and maintains VPC Encryption Controls in monitor or enforce mode, reviews flow logs, and maintains exclusions for resources it encrypts itself.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html> — "VPC Encryption Controls uses both application-layer encryption and built-in encryption in transit capability of AWS nitro system hardware to ensure encryption enforcement."
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html> — "You are responsible for encryption of traffic flows to and from these resources."

- [ ] **`vpc/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides VPC Flow Logs to capture IP traffic to and from network interfaces.
  - **Customer:** Create flow logs and choose the CloudWatch Logs, S3, or Firehose destination.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html> — "VPC Flow Logs is a feature that enables you to capture information about the IP traffic going to and from network interfaces in your VPC."
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html> — "After you create a flow log, you can retrieve and view the flow log records in the log group, bucket, or delivery stream that you configured."

- [ ] **`vpc/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`vpc/segmentation-isolation`** — Shared Responsibility · `draft`
  - **AWS:** Provides a logically isolated virtual network, subnets, and private connectivity through AWS PrivateLink that enable network segmentation.
  - **Customer:** Designs and maintains separate VPCs and subnets to isolate workloads, tiers, and internet-facing resources.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html> — "A virtual private cloud (VPC) is a virtual network in your own logically isolated area in the AWS Cloud."
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html> — "Use separate VPCs to isolate infrastructure by workload or organizational entity."

- [ ] **`vpc/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides security groups and network ACLs that enable inbound and outbound traffic filtering.
  - **Customer:** Configures and maintains security group and network ACL rules that allow only the traffic each resource needs.
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html> — "A security group controls the traffic that is allowed to reach and leave the resources that it is associated with."
  - **Source:** <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html> — "A network access control list (ACL) allows or denies specific inbound or outbound traffic at the subnet level."

- [ ] **`waf/application-api-security`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Managed Rules designed to protect against common web threats.
  - **Customer:** Tune rules for your application and keep responsibility for the resources the rules protect.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups.html> — "AWS Managed Rules are designed to protect you from common web threats."
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups.html> — "AWS Managed Rules rule groups aren't intended as a replacement for your security responsibilities, which are determined by the AWS resources that you select."

- [ ] **`waf/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for AWS WAF resources.
  - **Customer:** Write IAM policies that grant least-privilege access to web ACLs and rule groups.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use AWS WAF resources."

- [ ] **`waf/data-classification`** — Customer-owned · `draft`
  - **Customer:** Maintain control over the content hosted on AWS and classify it according to your requirements.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`waf/encryption-at-rest`** — AWS-owned · `draft`
  - **AWS:** Encrypts AWS WAF entities such as protection packs (web ACLs), rule groups, and IP sets at rest.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/data-protection.html> — "AWS WAF entities—such as protection packs (web ACLs), rule groups, and IP sets—are encrypted at rest"

- [ ] **`waf/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Requires TLS 1.2 for API calls to AWS WAF and recommends TLS 1.3.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/infrastructure-security.html> — "Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3."

- [ ] **`waf/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides optional logging for the traffic that web ACLs analyze.
  - **Customer:** Enable logging and choose the CloudWatch Logs, S3, or Firehose destination.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/logging.html> — "You can enable logging to get detailed information about traffic that is analyzed by your web ACL."
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/logging.html> — "You can send protection pack (web ACL) logs to an Amazon CloudWatch Logs log group, an Amazon Simple Storage Service (Amazon S3) bucket, or an Amazon Data Firehose delivery stream."

- [ ] **`waf/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Provides CloudWatch alarms, CloudTrail logs, and web ACL traffic logging that enable monitoring.
  - **Customer:** Configures and maintains CloudWatch alarms and reviews the logs for events that need a response.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/waf-incident-response.html> — "Using CloudWatch alarms, you watch a single metric over a time period that you specify."

- [ ] **`waf/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`waf/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Managed Rules and the web ACL engine that inspect and act on web requests.
  - **Customer:** Create rules and set the web ACL default action to allow or block matching traffic.
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/how-aws-waf-works.html> — "In your protection pack (web ACL), you create rules to define traffic patterns to look for in requests and to specify the actions to take on matching requests."
  - **Source:** <https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups.html> — "AWS Managed Rules for AWS WAF is a managed service that provides protection against application vulnerabilities or other unwanted traffic."

## Wave 2 — Identity and audit (35 entries)

- [ ] **`cloudtrail/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for CloudTrail resources.
  - **Customer:** Writes IAM policies that grant least-privilege access to trails, event data stores, and log destinations.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use CloudTrail resources."

- [ ] **`cloudtrail/data-classification`** — Customer-owned · `draft`
  - **Customer:** Maintains control over the content hosted on AWS and classifies it according to its requirements.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`cloudtrail/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts delivered log files and digest files by default, using SSE-KMS or SSE-S3.
  - **Customer:** Configures SSE-KMS and the KMS key when control over log file encryption is required.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html> — "By default, the log files and digest files delivered by CloudTrail to your bucket are encrypted by using server-side encryption with a KMS key (SSE-KMS)."
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html> — "If you don't enable SSE-KMS encryption, your log files and digest files are encrypted using SSE-S3 encryption."

- [ ] **`cloudtrail/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Requires TLS 1.2 for API calls to CloudTrail and recommends TLS 1.3.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/infrastructure-security.html> — "Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3."

- [ ] **`cloudtrail/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Provides organization trails that log events for all accounts in an AWS Organizations organization.
  - **Customer:** Creates the organization trail from the management or delegated administrator account and governs access to the logs.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html> — "If you have created an organization in AWS Organizations, you can create a trail that logs all events for all AWS accounts in that organization."

- [ ] **`cloudtrail/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS KMS and encrypts log and digest files with AWS managed keys by default.
  - **Customer:** Creates and manages the KMS key and its key policy when SSE-KMS is used.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html> — "To use SSE-KMS with CloudTrail, you create and manage a AWS KMS key."
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html> — "You attach a policy to the key that determines which users can use the key for encrypting and decrypting CloudTrail log files and digest files."

- [ ] **`cloudtrail/logging`** — Shared Responsibility · `draft`
  - **AWS:** Records account activity as events and provides a default 90-day event history.
  - **Customer:** Creates trails, chooses the destination bucket, and decides which event types to log.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail.html> — "When you create a trail, you enable ongoing delivery of events as log files to an Amazon S3 bucket that you specify."
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html> — "CloudTrail is enabled by default for your AWS account and you automatically have access to the CloudTrail event history."

- [ ] **`cloudtrail/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the global infrastructure that runs all of the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/data-protection.html> — "AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud."

- [ ] **`cloudtrail/retention-deletion`** — Customer-owned · `draft`
  - **Customer:** Configures the retention period for CloudTrail Lake event data stores, up to about 10 years.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake.html> — "You can keep the event data in an event data store for up to 3,653 days (about 10 years) if you choose the One-year extendable retention pricing option"

- [ ] **`cloudtrail/threat-detection`** — Shared Responsibility · `draft`
  - **AWS:** Analyzes management and data events to establish a baseline and generates Insights events when activity deviates.
  - **Customer:** Enables Insights on trails or event data stores and investigates the generated Insights events.
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-insights-events-with-cloudtrail.html> — "CloudTrail Insights help AWS users identify and respond to unusual activity associated with API call rates and API error rates by continuously analyzing CloudTrail management and data events."
  - **Source:** <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-insights-events-with-cloudtrail.html> — "CloudTrail then generates Insights events when the current API call rates or error rates deviate from the baseline."

- [ ] **`cloudwatch/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for CloudWatch resources.
  - **Customer:** Writes IAM policies that grant least-privilege access to metrics, dashboards, alarms, and log groups.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/auth-and-access-control-cw.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use CloudWatch resources."

- [ ] **`cloudwatch/data-classification`** — Customer-owned · `draft`
  - **Customer:** Maintains control over the content hosted on AWS and classifies it according to its requirements.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`cloudwatch/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Always encrypts CloudWatch data at rest, using AWS owned keys by default.
  - **Customer:** Configures a customer managed KMS key for CloudWatch Dataset resources when required.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/data-protection.html> — "CloudWatch always encrypts data at rest. By default, CloudWatch uses AWS owned keys to encrypt your data."
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/data-protection.html> — "For CloudWatch Dataset resources, you can optionally use a customer managed key in AWS Key Management Service to encrypt your data."

- [ ] **`cloudwatch/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Uses end-to-end encryption for CloudWatch data in transit.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/data-protection.html> — "CloudWatch uses end-to-end encryption of data in transit."

- [ ] **`cloudwatch/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts all CloudWatch Logs log groups by default with service-managed keys.
  - **Customer:** Associates a KMS key with a log group and manages the key policy when customer-managed keys are required.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/data-protection.html> — "All log groups are encrypted. By default, the CloudWatch Logs service manages the server-side encryption"
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html> — "As an alternative, you can use AWS Key Management Service for this encryption."

- [ ] **`cloudwatch/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides CloudWatch Logs to centralize logs from AWS services, applications, and systems.
  - **Customer:** Configures which logs are sent to CloudWatch Logs and manages the log groups.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html> — "CloudWatch Logs enables you to centralize the logs from all of your systems, applications, and AWS services that you use, in a single, highly scalable service."
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html> — "A log group is a group of log streams that share the same retention, monitoring, and access control settings."

- [ ] **`cloudwatch/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Provides CloudWatch alarms that enable metric monitoring, notification, and automated action.
  - **Customer:** Creates and maintains alarms, thresholds, and notification or action targets.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html> — "You can create alarms that watch metrics and send notifications or automatically make changes to the resources you are monitoring when a threshold is breached."
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html> — "A metric alarm watches a single CloudWatch metric or the result of a math expression based on CloudWatch metrics."

- [ ] **`cloudwatch/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the global infrastructure that runs all of the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/data-protection.html> — "AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud."

- [ ] **`cloudwatch/retention-deletion`** — Customer-owned · `draft`
  - **Customer:** Configures how long CloudWatch Logs retains data in each log group; older data is deleted.
  - **Source:** <https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html> — "By default, log data is stored in CloudWatch Logs indefinitely. However, you can configure how long to store log data in a log group. Any data older than the current retention setting is deleted."

- [ ] **`iam-access-analyzer/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Validates IAM policies against policy grammar and AWS best practices, and generates policies from access activity.
  - **Customer:** Authors and updates the policies, reviews the findings, and applies the recommended changes.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — "IAM Access Analyzer validates IAM policies against policy grammar and AWS best practices."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — "You can use the generated policy to refine an entity's permissions by attaching it to an IAM user or role."

- [ ] **`iam-access-analyzer/configuration-management`** — Shared Responsibility · `draft`
  - **AWS:** Continuously monitors IAM roles and users and generates findings for unused access.
  - **Customer:** Reviews unused access findings and removes permissions that are no longer needed.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — "IAM Access Analyzer continuously monitors all IAM roles and users in your AWS organization and accounts and generates findings for unused access."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — "The findings highlight unused roles, unused access keys for IAM users, and unused passwords for IAM users."

- [ ] **`iam-access-analyzer/logging`** — Shared Responsibility · `draft`
  - **AWS:** Is integrated with AWS CloudTrail, which records actions taken in IAM Access Analyzer.
  - **Customer:** Creates a trail to enable continuous delivery of CloudTrail events to an S3 bucket.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/logging-using-cloudtrail.html> — "IAM Access Analyzer is integrated with AWS CloudTrail, a service that provides a record of actions taken by a user, role, or an AWS service in IAM Access Analyzer."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/logging-using-cloudtrail.html> — "If you create a trail, you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for IAM Access Analyzer."

- [ ] **`iam-access-analyzer/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Sends an EventBridge event for each generated finding and finding status change.
  - **Customer:** Creates EventBridge rules that notify administrators or trigger automated responses.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-eventbridge.html> — "IAM Access Analyzer sends an event to EventBridge for each generated finding, for a change to the status of an existing finding, and when a finding is deleted."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-eventbridge.html> — "To receive findings and notifications about findings, you must create an event rule in Amazon EventBridge."

- [ ] **`iam-access-analyzer/threat-detection`** — Shared Responsibility · `draft`
  - **AWS:** Identifies resources shared with an external entity and generates findings for unintended access.
  - **Customer:** Reviews findings to determine whether access is intended or a risk, and remediates unintended access.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — "IAM Access Analyzer helps you identify the resources in your organization and accounts, such as Amazon S3 buckets or IAM roles, shared with an external entity."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html> — "You can review findings to determine if the access is intended and safe or if the access is unintended and a security risk."

- [ ] **`iam-identity-center/authentication-mfa`** — Shared Responsibility · `draft`
  - **AWS:** Provides MFA for IAM Identity Center users, including FIDO2 authenticators and virtual authenticator apps.
  - **Customer:** Configures MFA settings and enforcement for users signing in to the AWS access portal.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/mfa-types.html> — "IAM Identity Center MFA supports the following device types."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/mfa-types.html> — "You can also configure MFA settings to require MFA whenever they attempt to sign-in from a new device or browser, or when signing in from an unknown IP address."

- [ ] **`iam-identity-center/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides permission sets that define the level of access users and groups have to an AWS account.
  - **Customer:** Creates, assigns, and refines permission sets to grant least-privilege access.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html> — "Permission sets define the level of access that users and groups have to an AWS account."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html> — "When you sign in to the portal as that user, choose the role that corresponds to the most restrictive permission set that you can use to perform tasks in the account, rather than AdministratorAccess."

- [ ] **`iam-identity-center/data-classification`** — Customer-owned · `draft`
  - **Customer:** Retains control of the organization's data and decides which services receive user and group identities.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/data-protection.html> — "With IAM Identity Center, you retain control of your organization's data."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/data-protection.html> — "Your user and group identities stored in IAM Identity Center are shared with other AWS services such as AWS managed applications only if you enable them"

- [ ] **`iam-identity-center/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Operates IAM Identity Center across multiple Availability Zones and can replicate an instance to additional Regions.
  - **Customer:** Replicates the instance to additional Regions when Regional disruption protection is required.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/resiliency-regional-behavior.html> — "To ensure availability in the event of an Availability Zone disruption, IAM Identity Center operates across multiple Availability Zones."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/resiliency-regional-behavior.html> — "You can replicate your IAM Identity Center instance to additional Regions to maintain account access with already provisioned permissions in the event of a Regional disruption."

- [ ] **`iam-identity-center/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts IAM Identity Center customer data at rest with AWS owned keys by default.
  - **Customer:** Configures a customer managed KMS key for workforce identity data in an organization instance.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/encryption-at-rest.html> — "IAM Identity Center uses these keys by default to automatically encrypt your data."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/encryption-at-rest.html> — "In organization instances of IAM Identity Center, you can choose a symmetric customer managed key for encryption at rest of your workforce identity data such as user and group attributes."

- [ ] **`iam-identity-center/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Protects data in transit by automatically encrypting all inter-network data with TLS 1.2 or TLS 1.3.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/data-protection.html> — "IAM Identity Center protects data in transit, as it travels to and from the service"
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/data-protection.html> — "by automatically encrypting all inter-network data using the Transport Layer Security (TLS) 1.2 or TLS 1.3 encryption protocol."

- [ ] **`iam-identity-center/logging`** — Shared Responsibility · `draft`
  - **AWS:** Supports AWS CloudTrail and Amazon EventBridge for monitoring activity in your organization.
  - **Customer:** Monitors the organization to ensure changes are logged and investigates unexpected changes.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/security-logging-and-monitoring.html> — "IAM Identity Center currently supports two AWS services that help you monitor your organization and the activity that happens within it: AWS CloudTrail and Amazon EventBridge."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/security-logging-and-monitoring.html> — "A best practice is to monitor your organization to ensure that changes are logged."

- [ ] **`iam-identity-center/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Integrates with Amazon EventBridge to raise events in response to IAM Identity Center actions.
  - **Customer:** Configures EventBridge rules to notify administrators or invoke automated workflows.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/eventbridge-integration.html> — "You can integrate IAM Identity Center with Amazon EventBridge to raise events that initiate administrative notifications or invoke automated workflows"
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/eventbridge-integration.html> — "you might configure EventBridge rules to detect when a user deletes an application or when IAM Identity Center creates a new group."

- [ ] **`iam-identity-center/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`iam-identity-center/privileged-root-access`** — Customer-owned · `draft`
  - **Customer:** Sets up break-glass or emergency access so privileged users can reach the console if IAM Identity Center is disrupted.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access.html> — "we recommend that you set up a configuration that you can use to provide temporary access to the AWS Management Console."

- [ ] **`iam-identity-center/retention-deletion`** — Shared Responsibility · `draft`
  - **AWS:** Stores user and group identities and metadata until they are deleted, and deletes the data when the instance is deleted.
  - **Customer:** Deletes identities and metadata, or the whole IAM Identity Center instance, when they are no longer needed.
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/data-protection.html> — "IAM Identity Center stores your data such as user and group identities, and metadata, until you delete them from the service."
  - **Source:** <https://docs.aws.amazon.com/singlesignon/latest/userguide/data-protection.html> — "When you delete an IAM Identity Center instance, the data it contains is also deleted."

## Wave 3 — Storage and data (44 entries)

- [ ] **`dynamodb/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM to authenticate and authorize access to DynamoDB resources.
  - **Customer:** Create IAM policies, including fine-grained conditions, for tables and indexes.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/identity-and-access-mgmt.html> — "Administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon DynamoDB and DynamoDB Accelerator resources."

- [ ] **`dynamodb/backup`** — Shared Responsibility · `draft`
  - **AWS:** Provides on-demand backup and point-in-time recovery that store backups encrypted.
  - **Customer:** Creates and maintains on-demand backups and PITR settings, including the recovery period for each table.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Backup-and-Restore.html> — "DynamoDB offers on-demand backups and point-in-time recovery (PITR) backups to help protect your DynamoDB data from disaster events and offers data archiving for long-term retention."

- [ ] **`dynamodb/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify table data and avoid sensitive identifiers in table names, tags and free-form fields.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-protection.html> — "We strongly recommend that you never put sensitive identifying information, such as your customers' account numbers, into free-form fields"

- [ ] **`dynamodb/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Replicates data across three Availability Zones in a Region.
  - **Customer:** Use global tables and restore procedures to design multi-Region recovery.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/disaster-recovery-resiliency.html> — "Amazon DynamoDB automatically replicates your data across three Availability Zones in a Region, providing built-in high durability and a 99.99% availability SLA."

- [ ] **`dynamodb/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts all user data at rest by default using keys stored in AWS KMS.
  - **Customer:** Choose an AWS managed or customer managed KMS key when you need key control.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EncryptionAtRest.html> — "All user data stored in Amazon DynamoDB is fully encrypted at rest."

- [ ] **`dynamodb/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Protects data in transit between clients, DynamoDB and other AWS resources in the Region.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/data-protection.html> — "DynamoDB protects user data stored at rest and also data in transit between on-premises clients and DynamoDB, and between DynamoDB and other AWS resources within the same AWS Region."

- [ ] **`dynamodb/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Operates AWS KMS and provides the default AWS owned key.
  - **Customer:** Choose an AWS managed or customer managed key and manage its policy and rotation.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EncryptionAtRest.html> — "When creating a new table, you can choose one of the following AWS KMS key types to encrypt your table."

- [ ] **`dynamodb/logging`** — Shared Responsibility · `draft`
  - **AWS:** Records DynamoDB API calls in CloudTrail.
  - **Customer:** Create a trail to retain events, and enable data-plane logging when required.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html> — "CloudTrail captures all API calls for DynamoDB as events."
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/logging-using-cloudtrail.html> — "If you create a trail, you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for DynamoDB."

- [ ] **`dynamodb/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all AWS Cloud services, including DynamoDB.
  - **Source:** <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`ebs/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS IAM to authenticate and authorize access to EBS resources.
  - **Customer:** Create IAM policies that grant least-privilege access to volumes and snapshots.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon EBS resources."

- [ ] **`ebs/backup`** — Shared Responsibility · `draft`
  - **AWS:** Provides EBS snapshots and stores snapshot data in Amazon S3, replicated across Availability Zones.
  - **Customer:** Create snapshots on a regular basis or automate them with Data Lifecycle Manager or AWS Backup.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html> — "AWS does not automatically back up the data stored on your EBS volumes."
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html> — "Snapshot data is automatically replicated across all Availability Zones in the Region."

- [ ] **`ebs/configuration-management`** — Customer-owned · `draft`
  - **Customer:** Configure encryption defaults, volume settings, snapshots, access and resource tags.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/data-protection.html> — "You are also responsible for the security configuration and management tasks for the AWS services that you use."

- [ ] **`ebs/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify data stored on volumes and apply handling rules; avoid putting sensitive data in tags.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`ebs/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Replicates snapshot data across Availability Zones in the Region.
  - **Customer:** Design multi-AZ or cross-Region recovery and restore volumes from snapshots.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html> — "Snapshot data is automatically replicated across all Availability Zones in the Region."

- [ ] **`ebs/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Provides Amazon EBS encryption for volumes and snapshots using AWS KMS keys.
  - **Customer:** Enable encryption by default or when creating each volume, and choose the KMS key.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html> — "Amazon EBS encryption uses AWS KMS keys when creating encrypted volumes and snapshots."

- [ ] **`ebs/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts traffic between an instance and its attached EBS volume when the volume is encrypted.
  - **Customer:** Enable EBS encryption and use TLS for application traffic you send over the network.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/data-protection.html> — "Encryption operations occur on the servers that host EC2 instances, ensuring the security of both data-at-rest and data-in-transit between an instance and its attached EBS storage."

- [ ] **`ebs/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Operates AWS KMS and provides the default AWS managed key aws/ebs.
  - **Customer:** Choose a customer managed KMS key, grant key permissions and enable rotation.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/data-protection.html> — "By default, Amazon EBS uses the AWS managed KMS key for Amazon EBS in your account and Region (`aws/ebs`)."

- [ ] **`ebs/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the global infrastructure that runs all AWS Cloud services, including Amazon EBS.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`efs/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS IAM and EFS file system policies that enable access control.
  - **Customer:** Creates and maintains identity-based and file system policies with least-privilege NFS access.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon EFS resources."
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/security-iam.html> — "You control access in AWS by creating policies and attaching them to AWS identities or resources."

- [ ] **`efs/backup`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Backup integration and a default backup plan for file systems created in the console.
  - **Customer:** Configures and maintains backup plans, retention, and restore testing, and enables backups for CLI- or API-created file systems.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/awsbackup.html> — "File systems that you create using the Amazon EFS console are automatically backed up by AWS Backup by default."

- [ ] **`efs/configuration-management`** — Customer-owned · `draft`
  - **Customer:** Configure encryption, mount targets, access points, policies and tags for each file system.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/data-protection.html> — "You are also responsible for the security configuration and management tasks for the AWS services that you use."

- [ ] **`efs/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify the data you store and apply handling rules; avoid putting sensitive data in tags.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`efs/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Runs file systems that are resilient to Availability Zone failures and provides mount targets per AZ.
  - **Customer:** Create mount targets in multiple AZs and use replication for cross-Region recovery.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/disaster-recovery-resiliency.html> — "Amazon EFS file systems are resilient to one or more Availability Zone failures within an AWS Region."

- [ ] **`efs/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts all new file systems at rest by default and manages metadata keys.
  - **Customer:** Choose a customer managed KMS key when you need control over the file data key.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/encryption-at-rest.html> — "As of September 4, 2026, Amazon EFS encrypts all new file systems."

- [ ] **`efs/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Provides TLS endpoints and the EFS mount helper that enable encrypted connections.
  - **Customer:** Configures and enforces TLS mount options or a policy that denies non-TLS access.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/encryption-in-transit.html> — "When encryption of data in transit is declared as a mount option for your EFS file system, Amazon EFS establishes a secure TLS connection"

- [ ] **`efs/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Manages the AWS managed key aws/elasticfilesystem for metadata and default file data encryption.
  - **Customer:** Creates and maintains a customer managed KMS key, its key policy, and rotation.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/EFSKMS.html> — "Amazon EFS integrates with AWS Key Management Service (AWS KMS) for key management."

- [ ] **`efs/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS CloudTrail integration that records EFS API calls as events.
  - **Customer:** Create a trail to retain CloudTrail events, or review recent events in event history.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/logging-using-cloudtrail.html> — "CloudTrail captures all API calls for Amazon EFS as events, including calls from the Amazon EFS console and from code calls to Amazon EFS API operations."

- [ ] **`efs/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the global infrastructure that runs all AWS Cloud services, including Amazon EFS.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/security-considerations.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`efs/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides Security Groups, Network ACLs, and networking mechanisms that enable traffic filtering and network access control.
  - **Customer:** Configures and maintains Security Group and Network ACL rules to control which traffic can reach the file system, including restricting NFS (TCP 2049) access to authorized clients.
  - **Source:** <https://docs.aws.amazon.com/efs/latest/ug/NFS-access-control-efs.html> — "You can control access by NFS clients to Amazon EFS file systems using network layer security and EFS file system policies."

- [ ] **`elasticache/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM and RBAC mechanisms that enable authentication and authorization of cache users.
  - **Customer:** Creates and maintains IAM policies, users, and user groups, and assigns access strings.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/IAM.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use ElastiCache resources."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html> — "With RBAC, you create users and assign them specific permissions by using an access string"

- [ ] **`elasticache/backup`** — Shared Responsibility · `draft`
  - **AWS:** Writes cache backups to Amazon S3 for durable storage.
  - **Customer:** Creates and maintains snapshots and automatic backup schedules for its caches.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups.html> — "All backups are written to Amazon Simple Storage Service (Amazon S3), which provides durable storage."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups.html> — "With ElastiCache, you can manage backups using the AWS Management Console, the AWS Command Line Interface (AWS CLI), and the ElastiCache API."

- [ ] **`elasticache/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classifies and handles the content it stores in the cache.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`elasticache/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Regions and Availability Zones for cache deployment.
  - **Customer:** Plans and maintains its cache implementation so failures have minimal impact on applications and data.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/disaster-recovery-resiliency.html> — "The AWS global infrastructure is built around AWS Regions and Availability Zones."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/disaster-recovery-resiliency.html> — "When planning your Amazon ElastiCache implementation, you should plan so that failures have a minimal impact upon your application and data."

- [ ] **`elasticache/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Provides default service-managed encryption at rest and always-on encryption for serverless caches.
  - **Customer:** Configures encryption options and selects a customer managed KMS key where supported.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/at-rest-encryption.html> — "ElastiCache offers default (service managed) encryption at rest, as well as ability to use your own symmetric customer managed AWS KMS keys"
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/at-rest-encryption.html> — "It is always enabled on a serverless cache, on clusters with durability enabled, and on clusters that use the cache.i8ge.48xlarge node type."

- [ ] **`elasticache/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Enables in-transit encryption on all serverless caches.
  - **Customer:** Enables in-transit encryption on node-based clusters when creating the replication group.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption.html> — "All serverless caches have in-transit encryption enabled."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption.html> — "For node-based clusters, you can enable in-transit encryption on a replication group by setting the parameter TransitEncryptionEnabled to true"

- [ ] **`elasticache/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Makes third-party audit reports available through AWS Artifact.
  - **Customer:** Determines its compliance responsibility from data sensitivity, objectives and applicable laws.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/elasticache-compliance.html> — "You can download third-party audit reports using AWS Artifact."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/elasticache-compliance.html> — "Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations."

- [ ] **`elasticache/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides a service-managed default encryption key for caches.
  - **Customer:** Selects the service-managed default key or a customer managed key and maintains its policy and rotation.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/at-rest-encryption.html> — "ElastiCache offers default (service managed) encryption at rest, as well as ability to use your own symmetric customer managed AWS KMS keys in AWS Key Management Service (KMS)."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/at-rest-encryption.html> — "When the cache is backed up, under encryption options, choose whether to use the default encryption key or a customer-managed key."

- [ ] **`elasticache/logging`** — Shared Responsibility · `draft`
  - **AWS:** Captures all ElastiCache API calls as CloudTrail events.
  - **Customer:** Creates a trail to deliver events to an S3 bucket for ongoing retention.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/logging-using-cloudtrail.html> — "CloudTrail captures all API calls for Amazon ElastiCache as events, including calls from the Amazon ElastiCache console and from code calls to the Amazon ElastiCache API operations."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/logging-using-cloudtrail.html> — "If you create a trail, you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for Amazon ElastiCache."

- [ ] **`elasticache/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Publishes cache performance metrics to Amazon CloudWatch.
  - **Customer:** Monitors cache performance and responds to the published metrics and events.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/MonitoringECMetrics.html> — "ElastiCache generates metrics that are published to Amazon CloudWatch Logs for monitoring your cache performance."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/MonitoringECMetrics.html> — "To manage your cache, it's important that you know how your caches are performing."

- [ ] **`elasticache/patching`** — Shared Responsibility · `draft`
  - **AWS:** Automatically applies service updates, including critical security updates, to caches.
  - **Customer:** Schedules and controls self-service updates for node-based clusters.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Self-Service-Updates.html> — "ElastiCache automatically monitors your fleet of caches, clusters, and nodes to apply service updates as they become available."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Self-Service-Updates.html> — "With self-service updates, you control when and which updates are applied to your node-based clusters."

- [ ] **`elasticache/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`elasticache/secrets-credentials`** — Customer-owned · `draft`
  - **Customer:** Creates cache users and sets and rotates their passwords through the ElastiCache API.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html> — "When creating a user, you can set up to two passwords."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html> — "You can't specify passwords in an access string. You set passwords with CreateUser or ModifyUser calls."

- [ ] **`elasticache/segmentation-isolation`** — Shared Responsibility · `draft`
  - **AWS:** Provides Amazon VPC networking and VPC endpoints that enable network isolation for caches.
  - **Customer:** Configures and maintains VPC placement and subnet isolation for caches.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/VPCs.html> — "The Amazon Virtual Private Cloud (Amazon VPC) service defines a virtual network that closely resembles a traditional data center."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/VPCs.html> — "You can also add a cluster to the virtual network, and control access to the cluster by using Amazon VPC security groups."

- [ ] **`elasticache/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides VPC security groups and VPC networking that enable access control for caches.
  - **Customer:** Configures and maintains security group rules that allow only intended sources to reach the cache.
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/VPCs.html> — "You can also add a cluster to the virtual network, and control access to the cluster by using Amazon VPC security groups."
  - **Source:** <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/internetwork-traffic-privacy.html> — "For ElastiCache Serverless caches with a public endpoint, connections are secured with IAM authentication and TLS 1.3 instead of Amazon Virtual Private Cloud (Amazon VPC) security groups."

## Wave 4 — Containers and images (45 entries)

- [ ] **`ecr/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS IAM and ECR repository policies that enable access control.
  - **Customer:** Creates and maintains IAM and repository policies that grant least-privilege access to repositories and images.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html> — "Amazon ECR uses resource-based permissions to control access to repositories."

- [ ] **`ecr/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify the images and metadata you store and avoid secrets in image layers or tags.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/security.html> — "You are also responsible for other factors including the sensitivity of your data, your company's requirements, and applicable laws and regulations."

- [ ] **`ecr/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Stores images in Amazon S3 buckets it manages and encrypts them at rest by default with AES-256.
  - **Customer:** Choose SSE-KMS or DSSE-KMS with a KMS key when you need control over the encryption key.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/encryption-at-rest.html> — "By default, Amazon ECR uses server-side encryption with Amazon S3-managed encryption keys which encrypts your data at rest using an AES-256 encryption algorithm."
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/encryption-at-rest.html> — "For more control over the encryption for your Amazon ECR repositories, you can use server-side encryption with KMS keys stored in AWS Key Management Service (AWS KMS)."

- [ ] **`ecr/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Requires TLS 1.2 for API calls to Amazon ECR and recommends TLS 1.3.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/infrastructure-security.html> — "Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3."

- [ ] **`ecr/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides the default AWS managed key aws/ecr for repositories that enable KMS encryption without a key.
  - **Customer:** Create and manage a customer managed key, its key policy and grants.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/encryption-at-rest.html> — "If you create your Amazon ECR repository with KMS encryption and you do not specify a KMS key, Amazon ECR uses an AWS managed key with the alias aws/ecr by default."
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/encryption-at-rest.html> — "For more control over the encryption for your Amazon ECR repositories, you can use server-side encryption with KMS keys stored in AWS Key Management Service (AWS KMS)."

- [ ] **`ecr/logging`** — Shared Responsibility · `draft`
  - **AWS:** Integrates with AWS CloudTrail to record Amazon ECR actions as events.
  - **Customer:** Create a trail to retain events beyond the 90-day event history.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/logging-using-cloudtrail.html> — "Amazon ECR is integrated with AWS CloudTrail, a service that provides a record of actions taken by a user, a role, or an AWS service in Amazon ECR."
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/logging-using-cloudtrail.html> — "If you don't configure a trail, you can still view the most recent events in the CloudTrail console in Event history."

- [ ] **`ecr/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all AWS Cloud services, including Amazon ECR.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`ecr/retention-deletion`** — Customer-owned · `draft`
  - **Customer:** Define lifecycle policies to expire or archive images and verify the preview before applying them.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html> — "Amazon ECR lifecycle policies provide more control over the lifecycle management of images in a private repository."

- [ ] **`ecr/vulnerability-scanning`** — Shared Responsibility · `draft`
  - **AWS:** Provides basic and enhanced image scanning, including continuous scanning through Amazon Inspector, that enables vulnerability detection.
  - **Customer:** Enables and maintains scan on push or continuous scanning and remediates the findings.
  - **Source:** <https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html> — "Amazon ECR image scanning helps to identify software vulnerabilities in your container images."

- [ ] **`ecs/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM to authenticate and authorize access to Amazon ECS resources.
  - **Customer:** Write IAM policies and task roles that grant least-privilege access.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon ECS resources."

- [ ] **`ecs/containers`** — Customer-owned · `draft`
  - **Customer:** Build minimal images, scan them for vulnerabilities and run containers as non-root.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-tasks-containers.html> — "You should consider the container image as your first line of defense against an attack."

- [ ] **`ecs/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify the data processed by tasks and avoid secrets in environment variables or image layers.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security.html> — "You are also responsible for other factors including the sensitivity of your data, your company's requirements, and applicable laws and regulations."

- [ ] **`ecs/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts Fargate task ephemeral volume storage by default with a service managed key.
  - **Customer:** Encrypt task data volumes and choose encryption for logs, secrets and storage.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html> — "On AWS Fargate, volume storage is automatically encrypted using a service managed key."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "Client and service storage encryption."

- [ ] **`ecs/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts traffic between supported Nitro instance types by default.
  - **Customer:** Use TLS between clients, load balancers and tasks, and configure network encryption where required.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-network.html> — "By default, traffic is automatically encrypted between the following Nitro instance types: C5n, G4, I3en, M5dn, M5n, P3dn, R5dn, and R5n."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-network.html> — "You should use network encryption where applicable."

- [ ] **`ecs/host-os`** — Shared Responsibility · `draft`
  - **AWS:** Fargate provisions and patches the compute infrastructure that runs containers.
  - **Customer:** Patch and harden the EC2 instances used as container instances.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "Fargate will provision and patch the infrastructure upon which customer workloads run."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "The EC2 instance AMI, including patching and hardening."

- [ ] **`ecs/logging`** — Shared Responsibility · `draft`
  - **AWS:** Integrates with AWS CloudTrail to record Amazon ECS API calls as events.
  - **Customer:** Configure the awslogs driver and create a trail to retain events.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/logging-using-cloudtrail.html> — "CloudTrail captures all API calls for Amazon ECS as events."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/logging-using-cloudtrail.html> — "For an ongoing record of events in your AWS account past 90 days, create a trail or a CloudTrail Lake event data store."

- [ ] **`ecs/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Provides CloudWatch metrics, alarms, and Container Insights that enable monitoring of Amazon ECS.
  - **Customer:** Configures and maintains CloudWatch alarms and responds to them.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_cloudwatch_logs.html> — "You can use the following automated monitoring tools to watch Amazon ECS and report when something is wrong:"

- [ ] **`ecs/patching`** — Shared Responsibility · `draft`
  - **AWS:** Patches Fargate platform versions and retires tasks running on vulnerable revisions.
  - **Customer:** Patch the EC2 instance AMI and the container instances.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "Fargate will provision and patch the infrastructure upon which customer workloads run."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "The EC2 instance AMI, including patching and hardening."

- [ ] **`ecs/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all AWS Cloud services, including Amazon ECS.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`ecs/secrets-credentials`** — Shared Responsibility · `draft`
  - **AWS:** Provides integration with AWS Secrets Manager and Systems Manager Parameter Store to inject secrets into containers.
  - **Customer:** Store secrets in Secrets Manager or Parameter Store, restrict access with IAM, and rotate them.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html> — "Secrets can be seamlessly injected into containers from AWS Secrets Manager and Amazon EC2 Systems Manager Parameter Store."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html> — "Access to these secrets should be restricted to specific IAM principals that are using IAM and injected into containers at runtime."

- [ ] **`ecs/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides VPC security groups and task networking that enable traffic filtering for tasks.
  - **Customer:** Configures and maintains security group rules that control inbound and outbound traffic to tasks.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-network.html> — "The security group acts as a virtual firewall that you can use to control inbound and outbound traffic."

- [ ] **`eks/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM to authenticate and authorize access to Amazon EKS resources.
  - **Customer:** Configure IAM policies and Kubernetes RBAC for least-privilege access.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon EKS resources."

- [ ] **`eks/containers`** — Customer-owned · `draft`
  - **Customer:** Secure the containers and pods you run, including avoiding root and host-namespace access.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "Running a container as the root user (UID 0) or granting a container access to host resources or namespaces such as the host network or host PID namespace are strongly discouraged"

- [ ] **`eks/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify the data your workloads process and apply handling rules.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "The sensitivity of your data, your company's requirements, and applicable laws and regulations"

- [ ] **`eks/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Runs and scales the Kubernetes control plane across multiple Availability Zones.
  - **Customer:** Design multi-AZ node groups and test failover.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/disaster-recovery-resiliency.html> — "Amazon EKS runs and scales the Kubernetes control plane across multiple AWS Availability Zones to ensure high availability."

- [ ] **`eks/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts the EBS volumes that back etcd nodes with EBS encryption.
  - **Customer:** Enable KMS envelope encryption for Kubernetes secrets and encrypt persistent volumes.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/best-practices/data-encryption-and-secrets-management.html> — "On EKS, the EBS volumes for etcd nodes are encrypted with EBS encryption."
  - **Source:** <https://docs.aws.amazon.com/eks/latest/best-practices/data-encryption-and-secrets-management.html> — "This allows you to encrypt your secrets with a unique data encryption key (DEK)."

- [ ] **`eks/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Requires TLS 1.2 for API calls to Amazon EKS and recommends TLS 1.3.
  - **Customer:** Configure TLS for workload traffic and the Kubernetes API server.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/infrastructure-security.html> — "Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3."
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "The configuration of the nodes and the containers themselves"

- [ ] **`eks/host-os`** — Shared Responsibility · `draft`
  - **AWS:** Manages the Kubernetes control plane, including the control plane nodes and etcd.
  - **Customer:** Patch and harden worker nodes and their operating system.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "AWS is responsible for the Kubernetes control plane, which includes the control plane nodes and etcd database."
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "The node's operating system (including updates and security patches)"

- [ ] **`eks/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS KMS to encrypt the data encryption keys used for Kubernetes secrets.
  - **Customer:** Create and manage the KMS key, its key policy and rotation.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/best-practices/data-encryption-and-secrets-management.html> — "The DEK is then encrypted using a key encryption key (KEK) from AWS KMS which can be automatically rotated on a recurring schedule."

- [ ] **`eks/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides control plane logging that enables audit and diagnostic logs to be sent to CloudWatch Logs.
  - **Customer:** Enables and maintains each control plane log type and retains the logs.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html> — "By default, cluster control plane logs aren't sent to CloudWatch Logs. You must enable each log type individually to send logs for your cluster."

- [ ] **`eks/patching`** — Shared Responsibility · `draft`
  - **AWS:** Detects and replaces unhealthy control plane instances and automatically patches the control plane.
  - **Customer:** Patch and update worker nodes and their operating system.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/disaster-recovery-resiliency.html> — "Amazon EKS automatically scales control plane instances based on load, detects and replaces unhealthy control plane instances, and automatically patches the control plane."
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "The node's operating system (including updates and security patches)"

- [ ] **`eks/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all AWS Cloud services, including Amazon EKS.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`eks/secrets-credentials`** — Shared Responsibility · `draft`
  - **AWS:** Provides the KMS plugin so Kubernetes secrets are stored in etcd as ciphertext.
  - **Customer:** Manage Kubernetes secrets, rotate them and restrict access by namespace.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/best-practices/data-encryption-and-secrets-management.html> — "With the KMS plugin for Kubernetes, all Kubernetes secrets are stored in etcd in ciphertext instead of plain text and can only be decrypted by the Kubernetes API server."

- [ ] **`eks/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Creates a cluster API server endpoint and the security groups used to reach it.
  - **Customer:** Restrict or disable public endpoint access and configure security group rules.
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html> — "When you create a new cluster, Amazon EKS creates an endpoint for the managed Kubernetes API server"
  - **Source:** <https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html> — "You can limit the IP addresses that can access your API server from the internet, or completely disable internet access to the API server."

- [ ] **`fargate/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM task roles for applications running on Fargate.
  - **Customer:** Create task roles and policies that grant least-privilege access.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "IAM permissions for the applications by using the task role."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon ECS resources."

- [ ] **`fargate/containers`** — Customer-owned · `draft`
  - **Customer:** Build minimal images, scan them for vulnerabilities and run containers as non-root.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-tasks-containers.html> — "You should consider the container image as your first line of defense against an attack."

- [ ] **`fargate/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify the data processed by tasks and avoid secrets in image layers or environment variables.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security.html> — "You are also responsible for other factors including the sensitivity of your data, your company's requirements, and applicable laws and regulations."

- [ ] **`fargate/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts Fargate task volume storage automatically with a service managed key.
  - **Customer:** Encrypt persistent data volumes and secrets used by tasks.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html> — "On AWS Fargate, volume storage is automatically encrypted using a service managed key."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "Client and service storage encryption."

- [ ] **`fargate/encryption-in-transit`** — Customer-owned · `draft`
  - **Customer:** Use TLS for traffic between clients, load balancers and Fargate tasks.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-network.html> — "You should use network encryption where applicable."

- [ ] **`fargate/host-os`** — AWS-owned · `draft`
  - **AWS:** Runs each task in an isolated environment and does not require the customer to manage the host.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "When using Fargate, customers are not responsible for securing the compute infrastructure that runs their containers."

- [ ] **`fargate/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides CloudWatch Logs integration through the awslogs log driver.
  - **Customer:** Configure the awslogs log driver and retain the logs.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_cloudwatch_logs.html> — "Monitor, store, and access the log files from the containers in your Amazon ECS tasks by specifying the awslogs log driver in your task definitions."

- [ ] **`fargate/patching`** — AWS-owned · `draft`
  - **AWS:** Provisions and patches the Fargate infrastructure and retires tasks on vulnerable platform revisions.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html> — "A new task that runs on Fargate always runs on the latest revision of a platform version, ensuring that tasks are always started on secure and patched infrastructure."

- [ ] **`fargate/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all AWS Cloud services, including AWS Fargate.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`fargate/secrets-credentials`** — Shared Responsibility · `draft`
  - **AWS:** Provides integration with AWS Secrets Manager and Parameter Store to inject secrets into tasks.
  - **Customer:** Store secrets in Secrets Manager or Parameter Store, restrict access with IAM, and rotate them.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html> — "Secrets can be seamlessly injected into containers from AWS Secrets Manager and Amazon EC2 Systems Manager Parameter Store."
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html> — "Access to these secrets should be restricted to specific IAM principals that are using IAM and injected into containers at runtime."

- [ ] **`fargate/traffic-filtering`** — Customer-owned · `draft`
  - **Customer:** Configure VPC, security groups, NACLs and route tables for tasks.
  - **Source:** <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-shared-model.html> — "Network configuration including VPC, NACLs, security groups, and route tables"

## Wave 5 — Compute and scaling (43 entries)

- [ ] **`ec2-auto-scaling/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for Auto Scaling resources.
  - **Customer:** Attaches identity-based policies that define allowed actions, resources and conditions.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon EC2 Auto Scaling resources."
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/control-access-using-iam.html> — "With IAM identity-based policies, you can specify allowed or denied actions and resources as well as the conditions under which actions are allowed or denied."

- [ ] **`ec2-auto-scaling/configuration-management`** — Shared Responsibility · `draft`
  - **AWS:** Enforces the minimum and maximum group size and maintains desired capacity.
  - **Customer:** Defines the Auto Scaling group size, launch template and scaling policies.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html> — "Amazon EC2 Auto Scaling ensures that your group never goes below this size."
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html> — "You can specify the minimum number of instances in each Auto Scaling group"

- [ ] **`ec2-auto-scaling/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classifies and handles the content hosted on the instances it manages.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`ec2-auto-scaling/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Replaces unhealthy instances and launches capacity in other Availability Zones.
  - **Customer:** Configures the Auto Scaling group to span multiple Availability Zones and enables health checks.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/disaster-recovery-resiliency.html> — "Checks instances for health and reachability issues. When an instance becomes unhealthy, it automatically terminates the instance and launches a new one."
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/disaster-recovery-resiliency.html> — "Span your Auto Scaling group across multiple Availability Zones."

- [ ] **`ec2-auto-scaling/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Supports AWS managed keys to encrypt EBS volume data for Auto Scaling instances.
  - **Customer:** Configures the Auto Scaling group or launch template to encrypt EBS volumes with KMS keys.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-data-protection.html> — "Amazon EC2 Auto Scaling supports AWS managed and customer managed keys to encrypt your data."
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-data-protection.html> — "You can configure your Auto Scaling group to encrypt Amazon EBS volume data stored in the cloud with AWS KMS keys."

- [ ] **`ec2-auto-scaling/encryption-in-transit`** — AWS-owned · `draft`
  - **AWS:** Requires TLS 1.2 for API calls to Amazon EC2 Auto Scaling and recommends TLS 1.3.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/infrastructure-security.html> — "Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3."

- [ ] **`ec2-auto-scaling/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Validates Auto Scaling for PCI DSS and makes third-party audit reports available through AWS Artifact.
  - **Customer:** Determines its compliance responsibility from data sensitivity, objectives and applicable laws.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-compliance.html> — "Amazon EC2 Auto Scaling supports the processing, storage, and transmission of credit card data by a merchant or service provider"
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-compliance.html> — "Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations."

- [ ] **`ec2-auto-scaling/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides an AWS managed key that Amazon EBS creates, owns, and manages.
  - **Customer:** Creates, owns, and manages a customer managed key and its key policy.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/key-policy-requirements-EBS-encryption.html> — "An encryption key in your account that Amazon EBS creates, owns, and manages."
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/key-policy-requirements-EBS-encryption.html> — "A custom encryption key that you create, own, and manage."

- [ ] **`ec2-auto-scaling/logging`** — Shared Responsibility · `draft`
  - **AWS:** Logs all Auto Scaling control plane operations as CloudTrail management events.
  - **Customer:** Creates a trail to retain events beyond the 90-day event history.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/logging-using-cloudtrail.html> — "Amazon EC2 Auto Scaling logs all Auto Scaling control plane operations as management events."
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/logging-using-cloudtrail.html> — "For an ongoing record of events in your AWS account past 90 days, create a trail."

- [ ] **`ec2-auto-scaling/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Detects unreliable CloudWatch metrics and pauses scale-in while data points are missing.
  - **Customer:** Defines scaling policies and monitors group activity and health.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/disaster-recovery-resiliency.html> — "Detects issues in the reliability of the Amazon CloudWatch metrics that support scaling policies and pauses scale-in activities when reliable metrics are not available"
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html> — "If you specify scaling policies, then Amazon EC2 Auto Scaling can launch or terminate instances as demand on your application increases or decreases."

- [ ] **`ec2-auto-scaling/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`ec2-auto-scaling/secrets-credentials`** — Customer-owned · `draft`
  - **Customer:** Avoids placing confidential or sensitive information in instance user data.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-data-protection.html> — "We also recommend that you never put confidential or sensitive information in the user data that will get passed to an instance."

- [ ] **`ec2-auto-scaling/traffic-filtering`** — Customer-owned · `draft`
  - **Customer:** Configures interface VPC endpoints and endpoint policies to control access to the Auto Scaling API.
  - **Source:** <https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-vpc-endpoints.html> — "You can attach a policy to your VPC endpoint to control access to the Amazon EC2 Auto Scaling API."

- [ ] **`ec2-spot/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Identity and Access Management for EC2 resources.
  - **Customer:** Writes IAM policies and configures the IAM roles attached to instances and their permissions.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon EC2 resources."
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Configuring the IAM roles that are attached to the instance and the permissions associated with those roles."

- [ ] **`ec2-spot/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classifies and handles the content and data hosted on Spot Instances.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`ec2-spot/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Provides Regions and Availability Zones with redundant networking for failover.
  - **Customer:** Architects fault-tolerant Spot workloads and is flexible across instance types and Availability Zones.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disaster-recovery-resiliency.html> — "Regions provide multiple physically separated and isolated Availability Zones, which are connected through low-latency, high-throughput, and highly redundant networking."
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html> — "The best way for you to gracefully handle Spot Instance interruptions is to architect your application to be fault-tolerant."

- [ ] **`ec2-spot/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts data on NVMe instance store volumes by default with per-volume keys in hardware.
  - **Customer:** Enables EBS encryption by default or encrypts EBS volumes and snapshots with KMS keys.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "The data on NVMe instance store volumes is encrypted using an XTS-AES-256 cipher, implemented on a hardware module on the instance."
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html> — "You can configure your AWS account to enforce the encryption of the new EBS volumes and snapshot copies that you create."

- [ ] **`ec2-spot/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts traffic across AWS Regions and between Availability Zones at the physical layer.
  - **Customer:** Configures TLS or another encryption protocol between clients and EC2 instances.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "All data flowing across AWS Regions over the AWS global network is automatically encrypted at the physical layer before it leaves AWS secured facilities."
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "It is your responsibility to use an encryption protocol, such as Transport Layer Security (TLS), to encrypt sensitive data in transit between clients and your Amazon EC2 instances."

- [ ] **`ec2-spot/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Makes third-party audit reports available through AWS Artifact.
  - **Customer:** Determines its compliance responsibility from data sensitivity, objectives and applicable laws.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/compliance-validation.html> — "You can download third-party audit reports using AWS Artifact."
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/compliance-validation.html> — "Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations."

- [ ] **`ec2-spot/host-os`** — Customer-owned · `draft`
  - **Customer:** Owns the guest operating system and software on Spot Instances, including its updates.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Managing the guest operating system and software deployed to the guest operating system"

- [ ] **`ec2-spot/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Creates and manages the default AWS managed KMS key used for EBS encryption.
  - **Customer:** Selects a customer managed KMS key and maintains its key policy.
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html> — "Amazon EBS automatically creates a unique AWS managed key in each Region where you create Amazon EBS resources."
  - **Source:** <https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html> — "You can change the default encryption key to a customer managed key."

- [ ] **`ec2-spot/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Emits rebalance recommendations and two-minute interruption notices for Spot Instances.
  - **Customer:** Creates EventBridge rules to capture the signals and gracefully handle or checkpoint work.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html> — "An EC2 Instance rebalance recommendation is a signal that notifies you when a Spot Instance is at an elevated risk of interruption."
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html> — "We recommend that you create a rule in Amazon EventBridge that captures the rebalance recommendations and interruption notifications"

- [ ] **`ec2-spot/patching`** — Customer-owned · `draft`
  - **Customer:** Applies updates and security patches to the guest operating system and software.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "including updates and security patches"

- [ ] **`ec2-spot/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the global infrastructure that runs all of the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud."

- [ ] **`ec2-spot/secrets-credentials`** — Customer-owned · `draft`
  - **Customer:** Manages the credentials used to connect to Spot Instances.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Managing the credentials used to connect to your instances."

- [ ] **`ec2-spot/segmentation-isolation`** — Shared Responsibility · `draft`
  - **AWS:** Isolates EC2 instances on the same physical host from each other with the hypervisor.
  - **Customer:** Configures separate VPCs and subnets to isolate workloads and application tiers.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/infrastructure-security.html> — "Different EC2 instances on the same physical host are isolated from each other as though they are on separate physical hosts."
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/infrastructure-security.html> — "Use separate VPCs to isolate infrastructure by workload or organizational entity."

- [ ] **`ec2-spot/traffic-filtering`** — Customer-owned · `draft`
  - **Customer:** Configures VPC security groups and network ACLs to control traffic to Spot Instances.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Controlling network access to your instances, for example, through configuring your VPC and security groups."

- [ ] **`elastic-beanstalk/application-api-security`** — Customer-owned · `draft`
  - **Customer:** Secures the application, its data and any components it downloads.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-shared-responsibility.html> — "This includes ensuring the security of your application, your data, and any components that your application requires and that you downloaded."

- [ ] **`elastic-beanstalk/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM managed policies for instance profiles, service roles and users.
  - **Customer:** Creates and assigns the service role, instance profile and least-privilege user policies.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-iam.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use AWS Elastic Beanstalk resources."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/concepts-roles.html> — "When you create an environment, AWS Elastic Beanstalk prompts you to provide the following AWS Identity and Access Management (IAM) roles"

- [ ] **`elastic-beanstalk/configuration-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS Config visibility into resource configuration and change history.
  - **Customer:** Defines AWS Config rules to evaluate environment configurations for compliance.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-best-practices.html> — "AWS Config provides a detailed view of the configuration of AWS resources in your account."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-best-practices.html> — "You can use AWS Config to define rules that evaluate resource configurations for data compliance."

- [ ] **`elastic-beanstalk/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classifies and handles application data and content hosted in the environment.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`elastic-beanstalk/disaster-recovery-availability`** — AWS-owned · `draft`
  - **AWS:** Manages and automates the use of AWS global infrastructure, including Regions and Availability Zones, on the customer's behalf.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/disaster-recovery-resiliency.html> — "AWS Elastic Beanstalk manages and automates the use of the AWS global infrastructure on your behalf."

- [ ] **`elastic-beanstalk/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Creates encrypted S3 buckets for each Region using Amazon S3 default encryption.
  - **Customer:** Enables EBS encryption by default to encrypt environment instance volumes and snapshots.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-data-protection-encryption.html> — "Because Elastic Beanstalk retains the default encryption provided by Amazon S3, it creates encrypted Amazon S3 buckets."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-data-protection-encryption.html> — "To protect data stored on Amazon Elastic Block Store(Amazon EBS) volumes attached to your environment's instances, enable Amazon EBS encryption by default in your AWS account and Region."

- [ ] **`elastic-beanstalk/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Requires TLS 1.2 or later for API calls to Elastic Beanstalk.
  - **Customer:** Encrypts application connections with SSL and configures HTTPS for the environment.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/infrastructure-security.html> — "Clients must support Transport Layer Security (TLS) 1.2 or later."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-data-protection-encryption.html> — "To secure the connection, encrypt it using SSL whenever your application, its developers and administrators, and its end users send or receive any objects."

- [ ] **`elastic-beanstalk/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Has Elastic Beanstalk assessed by third-party auditors and provides reports through AWS Artifact.
  - **Customer:** Determines its compliance responsibility from data sensitivity, objectives and applicable laws.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/compliance-validation.html> — "The security and compliance of AWS Elastic Beanstalk is assessed by third-party auditors as part of multiple AWS compliance programs."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/compliance-validation.html> — "Your compliance responsibility when using Elastic Beanstalk is determined by the sensitivity of your data, your organization's compliance objectives, and applicable laws and regulations."

- [ ] **`elastic-beanstalk/host-os`** — Shared Responsibility · `draft`
  - **AWS:** Releases OS, runtime, application server and web server updates for supported platforms.
  - **Customer:** Patches and maintains custom AMIs and any components it controls.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-shared-responsibility.html> — "Releases patch, minor, and major updates of operating system (OS), runtime, application server, and web server components typically within 30 days of their availability."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-shared-responsibility.html> — "If you're using a custom Amazon machine image (AMI) for your Elastic Beanstalk environment, patch, maintain, and test your custom AMI"

- [ ] **`elastic-beanstalk/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Provides monitoring tools and enhanced health reporting for responding to potential incidents.
  - **Customer:** Collects monitoring data and uses the tools to debug and respond to failures.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/incident-response.html> — "AWS provides several tools for monitoring your Elastic Beanstalk resources and responding to potential incidents."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/incident-response.html> — "You should collect monitoring data from all of the parts of your AWS solution so that you can more easily debug a multipoint failure if one occurs."

- [ ] **`elastic-beanstalk/logging`** — Shared Responsibility · `draft`
  - **AWS:** Captures all Elastic Beanstalk API calls as CloudTrail events.
  - **Customer:** Creates a trail to deliver events to an S3 bucket for ongoing retention.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.cloudtrail.html> — "CloudTrail captures all API calls for Elastic Beanstalk as events, including calls from the Elastic Beanstalk console, from the EB CLI, and from your code to the Elastic Beanstalk APIs."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.cloudtrail.html> — "If you create a trail, you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for Elastic Beanstalk."

- [ ] **`elastic-beanstalk/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Analyzes environment data to report overall health and identify issues.
  - **Customer:** Enables enhanced health reporting and configures SNS notifications and CloudWatch alarms.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/incident-response.html> — "Elastic Beanstalk analyzes the information to provide a better picture of overall environment health and help identify issues that can cause your application to become unavailable."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/incident-response.html> — "You can configure your Elastic Beanstalk environment to use Amazon Simple Notification Service (Amazon SNS) to notify you of important events that affect your application."

- [ ] **`elastic-beanstalk/patching`** — Shared Responsibility · `draft`
  - **AWS:** Applies patch and minor updates automatically through managed platform updates.
  - **Customer:** Maintains environments on supported platform versions and patches components if managed updates are disabled.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/vulnerability-analysis-and-management.html> — "This feature automatically applies patch and minor updates for an Elastic Beanstalk supported platform version."
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-shared-responsibility.html> — "Patch the OS, runtime, application server, and web server yourself if you opted out of Elastic Beanstalk managed updates."

- [ ] **`elastic-beanstalk/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all of the services offered in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security.html> — "AWS is responsible for protecting the infrastructure that runs all of the services offered in the AWS Cloud and providing you with services that you can use securely."

- [ ] **`elastic-beanstalk/secrets-credentials`** — Customer-owned · `draft`
  - **Customer:** Retrieves secrets at runtime and avoids logging or exposing sensitive data.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-best-practices.html> — "Retrieve sensitive data directly from AWS Secrets Manager or AWS Systems Manager Parameter Store using their respective SDKs or APIs in your application code."

- [ ] **`elastic-beanstalk/segmentation-isolation`** — Customer-owned · `draft`
  - **Customer:** Configures VPC boundaries and subnets to isolate application resources and control traffic.
  - **Source:** <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/security-data-protection-internetwork.html> — "You can use Amazon Virtual Private Cloud (Amazon VPC) to create boundaries between resources in your Elastic Beanstalk application and control traffic between them"

## Wave 6 — Databases (43 entries)

- [ ] **`aurora/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS IAM and security group mechanisms that enable access control for Aurora resources.
  - **Customer:** Creates and maintains IAM policies and database users, and grants least-privilege access.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAM.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon RDS resources."

- [ ] **`aurora/backup`** — Shared Responsibility · `draft`
  - **AWS:** Runs continuous incremental backups and stores them in Amazon S3.
  - **Customer:** Set the backup retention period and take snapshots for retention beyond it.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html> — "Aurora backs up your cluster volume automatically and retains restore data for the length of the backup retention period."

- [ ] **`aurora/configuration-management`** — Customer-owned · `draft`
  - **Customer:** Configure cluster settings, security groups, encryption and database users.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "You have to configure security only for your use cases. You don't have to configure security access for processes that Amazon Aurora manages."

- [ ] **`aurora/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classify the data in your databases and apply handling rules and access controls.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "You are also responsible for other factors including the sensitivity of your data, your organization's requirements, and applicable laws and regulations."

- [ ] **`aurora/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Stores cluster data across multiple Availability Zones and supports automatic failover.
  - **Customer:** Create Aurora Replicas across AZs and design cross-Region recovery.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/disaster-recovery-resiliency.html> — "Aurora stores copies of the data in a DB cluster across multiple Availability Zones in a single AWS Region."

- [ ] **`aurora/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts all new DB clusters at rest by default using AES-256 and AWS KMS.
  - **Customer:** Choose a customer managed KMS key when you need control over the encryption key.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html> — "All new database clusters created on or after February 18, 2026, in Amazon Aurora are encrypted at rest using industry standard AES-256 encryption."

- [ ] **`aurora/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts traffic between Availability Zones and provides SSL/TLS endpoints for DB clusters.
  - **Customer:** Require SSL/TLS in your application connections and manage certificate trust.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html> — "You can use Secure Socket Layer (SSL) or Transport Layer Security (TLS) from your application to encrypt a connection to a DB cluster running Aurora MySQL or Aurora PostgreSQL."

- [ ] **`aurora/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Integrates with AWS KMS and provides the default AWS managed key aws/rds.
  - **Customer:** Create and manage a customer managed key, including its key policy and rotation.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.Keys.html> — "Amazon Aurora automatically integrates with AWS Key Management Service (AWS KMS) for key management."

- [ ] **`aurora/logging`** — Shared Responsibility · `draft`
  - **AWS:** Records API activity in CloudTrail and provides database and audit logs.
  - **Customer:** Enable and export the logs you need, and configure CloudWatch alarms.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.LoggingAndMonitoring.html> — "CloudTrail provides a record of actions taken by a user, role, or an AWS service in Amazon Aurora."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.LoggingAndMonitoring.html> — "You can view, download, and watch database logs using the AWS Management Console, AWS CLI, or RDS API."

- [ ] **`aurora/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs all AWS Cloud services, including Aurora.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`aurora/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides VPC security groups and private networking that enable traffic control for DB clusters.
  - **Customer:** Configures and maintains security group ingress rules that allow only intended sources and ports.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.RDSSecurityGroups.html> — "VPC security groups control the access that traffic has in and out of a DB cluster. By default, network access is turned off for a DB cluster."

- [ ] **`aurora-dsql/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides IAM roles and policies for cluster authorization.
  - **Customer:** Writes IAM policies and creates PostgreSQL database roles and grants.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/authentication-authorization.html> — "Aurora DSQL uses IAM roles and policies for cluster authorization."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/authentication-authorization.html> — "You create PostgreSQL roles using SQL commands. To manage database-level authorization, grant PostgreSQL permissions to your PostgreSQL database roles."

- [ ] **`aurora-dsql/backup`** — Shared Responsibility · `draft`
  - **AWS:** Integrates with AWS Backup to provide full cluster backups.
  - **Customer:** Configures backup schedules and retention policies, and restores clusters.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/backup-aurora-dsql.html> — "Amazon Aurora DSQL helps you meet your regulatory compliance and business continuity requirements through integration with AWS Backup"
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/backup-aurora-dsql.html> — "Establish backup plans for automated, scheduled backups."

- [ ] **`aurora-dsql/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classifies its data and applies handling rules and access controls.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/security.html> — "You are also responsible for other factors including the sensitivity of your data, your company's requirements, and applicable laws and regulations."

- [ ] **`aurora-dsql/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Provides Multi-AZ availability for single-Region clusters and multi-Region cluster options.
  - **Customer:** Selects and configures the single-Region or multi-Region topology that meets its availability needs.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/disaster-recovery-resiliency.html> — "By default, single-Region clusters in Aurora DSQL have Multi-AZ availability, providing tolerance to major component failures and infrastructure disruptions that might impact access to a full AZ."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/disaster-recovery-resiliency.html> — "Multi-Region clusters provide all of the benefits from Multi-AZ resiliency while still providing the strongly consistent database availability"

- [ ] **`aurora-dsql/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts all Aurora DSQL clusters at rest by default with AWS owned keys.
  - **Customer:** Configures a customer managed KMS key to control the key and its policy.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/data-encryption.html> — "Amazon Aurora DSQL encrypts all user data at rest. For enhanced security, this encryption uses AWS Key Management Service (AWS KMS)."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/data-encryption.html> — "You create, own, and manage customer managed keys in your AWS account."

- [ ] **`aurora-dsql/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts all Aurora DSQL communications with TLS by default.
  - **Customer:** Configures clients to use TLS 1.2 or later when connecting to a cluster.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/data-encryption.html> — "Aurora DSQL encrypts all communications using Transport Layer Security (TLS) by default"
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/infrastructure-security.html> — "Clients must support Transport Layer Security (TLS) 1.2 or later."

- [ ] **`aurora-dsql/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Makes third-party audit reports available through AWS Artifact.
  - **Customer:** Determines its compliance responsibility from data sensitivity, objectives and applicable laws.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/compliance-validation.html> — "You can download third-party audit reports using AWS Artifact."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/compliance-validation.html> — "Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations."

- [ ] **`aurora-dsql/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Responds to incidents affecting the Aurora DSQL service itself.
  - **Customer:** Responds to incidents on its side of the shared responsibility model.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/incident-response.html> — "AWS is responsible for any incident response with respect to the Amazon Aurora DSQL service itself."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/incident-response.html> — "you're responsible for incident response on your side of the shared responsibility model."

- [ ] **`aurora-dsql/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Creates, owns and rotates the default AWS owned keys annually.
  - **Customer:** Creates and manages customer managed keys and their key policies.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/data-encryption.html> — "These keys are free to use and rotate annually to protect your account resources."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/data-encryption.html> — "You create, own, and manage customer managed keys in your AWS account."

- [ ] **`aurora-dsql/logging`** — Shared Responsibility · `draft`
  - **AWS:** Records API calls and authenticated connection attempts in CloudTrail.
  - **Customer:** Configures and maintains audit log delivery to an S3 bucket and selects the statement classes to audit.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/logging-using-cloudtrail.html> — "CloudTrail captures all API calls for Aurora DSQL as events."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/audit-logging.html> — "With Amazon Aurora DSQL audit logging, you can record the SQL statements that run on your cluster and deliver the audit records to an Amazon Simple Storage Service (Amazon S3) bucket that you own."

- [ ] **`aurora-dsql/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Publishes CloudWatch metrics and Database Insights for Aurora DSQL clusters.
  - **Customer:** Collects monitoring data and configures CloudWatch alarms.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/monitoring-overview.html> — "Amazon CloudWatch monitors your AWS resources and the applications you run on AWS in real time."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/best-practices-security-detective.html> — "Using Amazon CloudWatch alarms, you watch a single metric over a time period that you specify."

- [ ] **`aurora-dsql/patching`** — AWS-owned · `draft`
  - **AWS:** Applies guest operating system and database patches.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/configuration-vulnerability.html> — "AWS handles basic security tasks like guest operating system (OS) and database patching, firewall configuration, and disaster recovery."

- [ ] **`aurora-dsql/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`aurora-dsql/privileged-root-access`** — Customer-owned · `draft`
  - **Customer:** Creates custom database roles instead of using the admin role for everyday operations.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/best-practices-security-preventative.html> — "don't use the admin role in Aurora DSQL to perform everyday operations."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/best-practices-security-preventative.html> — "Instead, we recommend that you create custom database roles to manage and connect to your cluster."

- [ ] **`aurora-dsql/secrets-credentials`** — Customer-owned · `draft`
  - **Customer:** Uses IAM roles and temporary authentication tokens instead of long-term AWS credentials.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/authentication-authorization.html> — "Generate a temporary authentication token using an IAM identity with authorization to connect to your cluster."
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/best-practices-security-preventative.html> — "You shouldn't store AWS credentials directly in the application or EC2 instances."

- [ ] **`aurora-dsql/segmentation-isolation`** — AWS-owned · `draft`
  - **AWS:** Protects the managed service with AWS global network security procedures.
  - **Source:** <https://docs.aws.amazon.com/aurora-dsql/latest/userguide/infrastructure-security.html> — "As a managed service, Amazon Aurora DSQL is protected by the AWS global network security procedures"

- [ ] **`aurora-postgresql-limitless/authorization-policies`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS IAM mechanisms that enable authentication and authorization for Aurora resources.
  - **Customer:** Creates and maintains IAM policies and grants PostgreSQL privileges to database roles.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAM.html> — "IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon RDS resources."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.Security.html> — "Commands such as CREATE ROLE, ALTER ROLE, GRANT, and REVOKE work just as they do in on-premises databases"

- [ ] **`aurora-postgresql-limitless/backup`** — Shared Responsibility · `draft`
  - **AWS:** Includes DB shard group data in continuous and automated backups.
  - **Customer:** Takes manual DB cluster snapshots and restores clusters when needed.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-bak.html> — "Continuous backups include data from the DB shard group."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-bak.html> — "You create an Aurora PostgreSQL Limitless Database DB cluster snapshot in the same way as for a standard Aurora DB cluster"

- [ ] **`aurora-postgresql-limitless/configuration-management`** — Customer-owned · `draft`
  - **Customer:** Configures security for its own use cases and leaves managed processes to Aurora.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "You have to configure security only for your use cases. You don't have to configure security access for processes that Amazon Aurora manages."

- [ ] **`aurora-postgresql-limitless/data-classification`** — Customer-owned · `draft`
  - **Customer:** Classifies its data and applies handling rules and access controls.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "You are also responsible for other factors including the sensitivity of your data, your organization's requirements, and applicable laws and regulations."

- [ ] **`aurora-postgresql-limitless/disaster-recovery-availability`** — Shared Responsibility · `draft`
  - **AWS:** Places shard group nodes in the Availability Zones available to the DB cluster.
  - **Customer:** Configures compute redundancy and a DB subnet group that spans at least three AZs.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-reqs-limits.html> — "When creating a shard group, or when adding new shard group nodes (shards or routers), those nodes are created in one of the Availability Zones (AZs) available to the DB cluster."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-reqs-limits.html> — "If you use a compute redundancy of 2 (two compute standbys for the DB shard group), make sure that your DB subnet group has at least three AZs."

- [ ] **`aurora-postgresql-limitless/encryption-at-rest`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts new Aurora clusters at rest by default using AES-256 and AWS KMS.
  - **Customer:** Configures a customer managed KMS key when it needs control over the encryption key.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html> — "All new database clusters created on or after February 18, 2026, in Amazon Aurora are encrypted at rest using industry standard AES-256 encryption."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html> — "Customer managed key (CMK) - The key is stored in your account and is created, owned, and managed by you."

- [ ] **`aurora-postgresql-limitless/encryption-in-transit`** — Shared Responsibility · `draft`
  - **AWS:** Encrypts traffic between Availability Zones at the physical layer.
  - **Customer:** Configures SSL/TLS to encrypt application connections to the DB cluster.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html> — "All traffic between AZs is encrypted."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.SSL.html> — "You can use Secure Socket Layer (SSL) or Transport Layer Security (TLS) from your application to encrypt a connection to a DB cluster running Aurora MySQL or Aurora PostgreSQL."

- [ ] **`aurora-postgresql-limitless/governance-risk-compliance`** — Shared Responsibility · `draft`
  - **AWS:** Has Aurora assessed by third-party auditors and provides reports through AWS Artifact.
  - **Customer:** Determines its compliance responsibility from data sensitivity, objectives and applicable laws.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/RDS-compliance.html> — "Third-party auditors assess the security and compliance of Amazon Aurora as part of multiple AWS compliance programs."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/RDS-compliance.html> — "Your compliance responsibility when using Amazon Aurora is determined by the sensitivity of your data, your organization's compliance objectives, and applicable laws and regulations."

- [ ] **`aurora-postgresql-limitless/key-management`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS KMS and an AWS owned key for default cluster encryption.
  - **Customer:** Creates, owns and manages a customer managed key when it needs full key control.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html> — "AWS KMS combines secure, highly available hardware and software to provide a key management system scaled for the cloud."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html> — "Customer managed key (CMK) - The key is stored in your account and is created, owned, and managed by you."

- [ ] **`aurora-postgresql-limitless/logging`** — Shared Responsibility · `draft`
  - **AWS:** Records API activity in CloudTrail and provides database logs.
  - **Customer:** Enables and exports the logs it needs, and configures alarms.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.LoggingAndMonitoring.html> — "CloudTrail provides a record of actions taken by a user, role, or an AWS service in Amazon Aurora."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.LoggingAndMonitoring.html> — "You can view, download, and watch database logs using the AWS Management Console, AWS CLI, or RDS API."

- [ ] **`aurora-postgresql-limitless/monitoring-alerting`** — Shared Responsibility · `draft`
  - **AWS:** Provides CloudWatch, Enhanced Monitoring and Performance Insights for Limitless clusters.
  - **Customer:** Collects monitoring data and investigates multi-point failures.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-monitoring.html> — "You can use Amazon CloudWatch, Enhanced Monitoring, and Performance Insights to monitor Aurora PostgreSQL Limitless Database."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.LoggingAndMonitoring.html> — "You should collect monitoring data from all of the parts of your AWS solution so that you can more easily debug a multi-point failure if one occurs."

- [ ] **`aurora-postgresql-limitless/patching`** — Shared Responsibility · `draft`
  - **AWS:** Releases patches and applies pending maintenance during the maintenance window.
  - **Customer:** Configures and maintains the maintenance window during which pending patches are applied.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-upg.html> — "Patching Aurora PostgreSQL Limitless Database is supported. Patches appear as pending maintenance to be applied during your maintenance window."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Updates.html> — "You can view or change your maintenance window settings from the AWS Management Console."

- [ ] **`aurora-postgresql-limitless/physical-security`** — AWS-owned · `draft`
  - **AWS:** Protects the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [ ] **`aurora-postgresql-limitless/segmentation-isolation`** — Shared Responsibility · `draft`
  - **AWS:** Requires Aurora DB clusters to be created in an Amazon VPC that provides network isolation.
  - **Customer:** Configures and maintains the DB cluster's VPC placement and network access controls.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.Security.html> — "Aurora DB clusters must be created in a virtual private cloud (VPC) based on the Amazon VPC service."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.html> — "Run your DB cluster in a virtual private cloud (VPC) based on the Amazon VPC service for the greatest possible network access control."

- [ ] **`aurora-postgresql-limitless/threat-detection`** — Shared Responsibility · `draft`
  - **AWS:** Provides GuardDuty RDS Protection, which analyzes and profiles login events for access threats.
  - **Customer:** Enables and maintains RDS Protection and investigates its findings.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-monitoring.gd.html> — "GuardDuty RDS Protection analyzes and profiles login events for potential access threats to your Amazon Aurora databases."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-monitoring.gd.html> — "When you turn on RDS Protection, GuardDuty consumes RDS login events from your Aurora databases."

- [ ] **`aurora-postgresql-limitless/traffic-filtering`** — Shared Responsibility · `draft`
  - **AWS:** Provides VPC security groups that enable traffic control for DB clusters.
  - **Customer:** Configures and maintains security group rules that allow only intended sources and ports.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/infrastructure-security.html> — "Security groups control the access that traffic has in and out of a DB cluster. By default, network access is turned off to a DB cluster."
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/infrastructure-security.html> — "You can specify rules in a security group that allow access from an IP address range, port, or security group."

## Wave 7 — Previously reviewed services (73 entries)

- [x] **`bedrock/authorization-policies`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides IAM integration.
  - **Customer:** Manage IAM permissions and access to models.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "We recommend that you protect AWS account credentials and set up individual users with AWS IAM Identity Center or AWS Identity and Access Management (IAM)."

- [ ] **`bedrock/backup`** — Not stated · `draft`
  - **AWS:** Operates the managed service infrastructure.
  - **Customer:** Plan for continuity of your prompts, knowledge bases and integrations.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [x] **`bedrock/configuration-management`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Own the security configuration and management tasks for the AWS services that you use.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "You are also responsible for the security configuration and management tasks for the AWS services that you use."

- [x] **`bedrock/data-classification`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Maintain control over your content and avoid placing sensitive data in tags or free-form fields.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "We strongly recommend that you never put confidential or sensitive information, such as your customers' email addresses, into tags or free-form text fields."

- [x] **`bedrock/data-residency`** — Customer-owned · `human_reviewed` (reviewed 2026-11-12)
  - **AWS:** Provides per-Region retention settings and optional cross-region inference.
  - **Customer:** Choose the Regions used for inference and data retention.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html> — "If cross-region inference is enabled for these models, retained inputs and outputs are stored in destination Regions."

- [x] **`bedrock/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides encryption for data at rest in Amazon Bedrock.
  - **Customer:** Configures encryption options and maintains the KMS keys used by Bedrock.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use AWS encryption solutions, along with all default security controls within AWS services."

- [x] **`bedrock/encryption-in-transit`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Requires TLS 1.2 and recommends TLS 1.3.
  - **Customer:** Use SSL/TLS to communicate with AWS resources.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use SSL/TLS to communicate with AWS resources. We require TLS 1.2 and recommend TLS 1.3."

- [x] **`bedrock/guardrails-and-output-filtering`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides the Guardrails feature.
  - **Customer:** Design, configure and test guardrail policies.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [ ] **`bedrock/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Provides abuse detection and service-side monitoring.
  - **Customer:** Monitor your use and respond to incidents involving prompts or outputs.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "For more information on how your data is processed for abuse detection, see Amazon Bedrock abuse detection."

- [x] **`bedrock/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS KMS integration.
  - **Customer:** Creates and maintains the KMS keys used for Bedrock encryption.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use AWS encryption solutions, along with all default security controls within AWS services."

- [x] **`bedrock/logging`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides CloudTrail logging of API activity.
  - **Customer:** Set up API and user activity logging with AWS CloudTrail.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Set up API and user activity logging with AWS CloudTrail."

- [x] **`bedrock/model-output-liability`** — Not stated · `human_reviewed` (reviewed 2026-11-11)
  - **Source:** <https://aws.amazon.com/service-terms/> — "This is a contract question, not a technical control. See the AWS Service Terms."

- [x] **`bedrock/model-weights-and-safety`** — Not stated · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Operates Model Deployment Accounts per model provider in each Region.
  - **Customer:** Select an appropriate model and validate its behavior for your use case.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "These accounts are owned and operated by the Amazon Bedrock service team. Model providers don't have any access to those accounts."

- [x] **`bedrock/patching`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Patches and secures the managed Amazon Bedrock service infrastructure.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/security.html> — "Security of the cloud – AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [x] **`bedrock/physical-security`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud."

- [x] **`bedrock/prompt-and-data-handling`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Hosts infrastructure; does not access prompts per docs.
  - **Customer:** Own prompts, RAG data and knowledge bases.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Model providers don't have any access to those accounts."

- [x] **`bedrock/retention-deletion`** — Customer-owned · `human_reviewed` (reviewed 2026-11-12)
  - **AWS:** Provides configurable retention modes at the account and project level.
  - **Customer:** Set a data retention mode and enforce it with IAM policies or SCPs.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html> — "Amazon Bedrock gives you explicit control over whether the prompts and outputs from your inference requests are retained."

- [x] **`bedrock/traffic-filtering`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Supports Amazon VPC and AWS PrivateLink.
  - **Customer:** Configure VPC endpoints and network access.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/usingVPC.html> — "You can further protect your data by configuring your VPC so that your data isn't available over the internet."

- [ ] **`bedrock/vulnerability-scanning`** — Shared Responsibility · `draft`
  - **AWS:** Secures and patches the managed Amazon Bedrock service.
  - **Customer:** Tests and maintains prompts, applications, and integrations for abuse and vulnerabilities.
  - **Source:** <https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html> — "Use advanced managed security services such as Amazon Macie, which assists in discovering and securing sensitive data that is stored in Amazon S3."

- [x] **`ec2/authorization-policies`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **Customer:** Configures and maintains the IAM roles attached to instances and the permissions associated with those roles.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Configuring the IAM roles that are attached to the instance and the permissions associated with those roles."

- [ ] **`ec2/backup`** — Customer-owned · `draft`
  - **Customer:** Creates and maintains EBS snapshots and AMIs for instance backup.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Security is a shared responsibility between AWS and you."

- [x] **`ec2/configuration-management`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Own the security configuration and management tasks for the AWS services that you use.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "You are also responsible for the security configuration and management tasks for the AWS services that you use."

- [x] **`ec2/data-classification`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Maintain control over your content hosted on AWS infrastructure.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [x] **`ec2/disaster-recovery-availability`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-12)
  - **AWS:** Operates physically separated Availability Zones with low-latency, redundant networking.
  - **Customer:** Spread instances across Availability Zones and use Auto Scaling and Elastic Load Balancing.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disaster-recovery-resiliency.html> — "With Availability Zones, you can design and operate applications and databases that automatically fail over between zones without interruption."

- [x] **`ec2/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides Amazon EBS encryption and KMS integration, and encrypts instance-store volumes by default.
  - **Customer:** Enable EBS encryption, choose KMS keys, and protect data stored on guest volumes.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "Amazon EBS encryption is an encryption solution for your EBS volumes and snapshots. It uses AWS KMS keys."

- [x] **`ec2/encryption-in-transit`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Encrypts traffic on the AWS global network at the physical layer.
  - **Customer:** Configures an encryption protocol such as TLS between clients and its instances.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "It is your responsibility to use an encryption protocol, such as Transport Layer Security (TLS), to encrypt sensitive data in transit between clients and your Amazon EC2 instances."

- [ ] **`ec2/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Provides detection services and incident response support.
  - **Customer:** Monitor, detect and respond to incidents in your instances and applications.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Security is a shared responsibility between AWS and you."

- [x] **`ec2/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS KMS and manages keys for instance-store encryption.
  - **Customer:** Create, rotate and restrict KMS keys used for EBS encryption.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html> — "The keys used to encrypt data that's written to locally-attached NVMe storage devices are per-customer, and per volume."

- [ ] **`ec2/logging`** — Shared Responsibility · `draft`
  - **AWS:** Provides AWS CloudTrail and VPC Flow Logs that enable logging of EC2 API activity and network traffic.
  - **Customer:** Configures and maintains trails and flow logs, including their destinations and retention.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Security is a shared responsibility between AWS and you."

- [x] **`ec2/patching`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **Customer:** Managing the guest operating system and software deployed to the guest operating system, including updates and security patches.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Managing the guest operating system and software deployed to the guest operating system, including updates and security patches."

- [x] **`ec2/physical-security`** — AWS-owned · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [x] **`ec2/traffic-filtering`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **Customer:** Controlling network access to your instances, for example, through configuring your VPC and security groups.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Controlling network access to your instances, for example, through configuring your VPC and security groups."

- [x] **`ec2/vulnerability-scanning`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Patches and secures the underlying infrastructure.
  - **Customer:** Scan and remediate vulnerabilities in the guest OS and applications.
  - **Source:** <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html> — "Managing the guest operating system and software deployed to the guest operating system, including updates and security patches."

- [x] **`iam/authorization-policies`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Operates the IAM service and provides authentication and authorization mechanisms.
  - **Customer:** Creates and maintains users, groups, roles, and policies, and validates them with IAM Access Analyzer.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html> — "AWS Identity and Access Management (IAM) is a web service that helps you securely control access to AWS resources."
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "IAM Access Analyzer provides more than 100 policy checks and actionable recommendations to help you author secure and functional policies."

- [x] **`iam/backup`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Replicates IAM data across multiple servers for high availability.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html> — "If a request to change some data is successful, the change is committed and safely stored."

- [x] **`iam/configuration-management`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Apply IAM security best practices: least privilege, MFA, federation and guardrails.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "To help secure your AWS resources, follow these best practices for AWS Identity and Access Management (IAM)."

- [x] **`iam/data-classification`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Classify identities, credentials and permissions by sensitivity.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "Safeguard your root user credentials the same way you would protect other sensitive personal information."

- [x] **`iam/disaster-recovery-availability`** — AWS-owned · `human_reviewed` (reviewed 2026-11-12)
  - **AWS:** Replicates IAM data across multiple servers and data centers for high availability.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html> — "IAM achieves high availability by replicating data across multiple servers within Amazon's data centers around the world."

- [x] **`iam/encryption-at-rest`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Encrypts data collected and stored by IAM at rest using AES-256 or hashes it with SHA-256.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/data-protection.html> — "Data that is collected and stored by IAM is encrypted at rest."

- [x] **`iam/encryption-in-transit`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Encrypts IAM and AWS STS traffic in transit using TLS 1.2 and 1.3.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/data-protection.html> — "Customer identifying data, including passwords, is encrypted in transit using TLS 1.2 and 1.3."

- [ ] **`iam/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Provides access activity logs and findings.
  - **Customer:** Investigate and respond to credential or permission incidents.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "Regularly review and remove unused users, roles, permissions, policies, and credentials."

- [x] **`iam/key-management`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Manages the keys that protect IAM; customers cannot manage them through IAM or AWS STS.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/data-protection.html> — "You can't manage encryption keys using IAM or AWS STS."

- [x] **`iam/logging`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS CloudTrail and IAM access activity logs.
  - **Customer:** Enable trails, review access activity and monitor for anomalies.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "To grant only the permissions required to perform a task, you can generate policies based on your access activity that is logged in AWS CloudTrail."

- [x] **`iam/patching`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Patches and operates IAM as a managed AWS service.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/data-protection.html> — "AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud."

- [x] **`iam/physical-security`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** AWS operates IAM across data centers worldwide.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html> — "IAM achieves high availability by replicating data across multiple servers within Amazon's data centers around the world."

- [x] **`iam/traffic-filtering`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides IAM Access Analyzer, which generates findings for public and cross-account access.
  - **Customer:** Reviews findings and restricts public and cross-account access.
  - **Source:** <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — "Before you grant permissions for public or cross-account access in AWS, we recommend that you verify if such access is required."

- [x] **`rds/authorization-policies`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides IAM integration and database authentication.
  - **Customer:** Manage IAM policies, security groups, and DB user accounts.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Use AWS Identity and Access Management (IAM) policies to assign permissions that determine who is allowed to manage Amazon RDS resources."

- [x] **`rds/backup`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides automated backups and snapshots that enable data recovery.
  - **Customer:** Configures and maintains retention, snapshot copies, and restore testing.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "You don't have to configure security access for processes that Amazon RDS manages. These include creating backups."

- [x] **`rds/configuration-management`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Own the security configuration and management tasks for the AWS services that you use.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/DataDurability.html> — "You are also responsible for the security configuration and management tasks for the AWS services that you use."

- [x] **`rds/data-classification`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **Customer:** Maintain control over your content hosted on AWS infrastructure.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/DataDurability.html> — "You are responsible for maintaining control over your content that is hosted on this infrastructure."

- [x] **`rds/disaster-recovery-availability`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-12)
  - **AWS:** Provides Multi-AZ deployments and managed failover.
  - **Customer:** Enable Multi-AZ and test failover for your databases.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html> — "A Multi-AZ DB instance deployment has one standby DB instance that provides failover support, but doesn't serve read traffic."

- [x] **`rds/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides Amazon RDS encryption using AES-256.
  - **Customer:** Enables encryption at DB instance creation and maintains the KMS keys.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Use Amazon RDS encryption to secure your DB instances and snapshots at rest."

- [x] **`rds/encryption-in-transit`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Supports SSL/TLS connections.
  - **Customer:** Use SSL/TLS to encrypt connections to DB instances.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Use Secure Socket Layer (SSL) or Transport Layer Security (TLS) connections with DB instances."

- [ ] **`rds/incident-response`** — Shared Responsibility · `draft`
  - **AWS:** Provides event notifications and support.
  - **Customer:** Monitor events and respond to database incidents.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.LoggingAndMonitoring.html> — "Amazon RDS uses the Amazon Simple Notification Service (Amazon SNS) to provide notification when an Amazon RDS event occurs."

- [x] **`rds/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS KMS integration for RDS encryption.
  - **Customer:** Selects and maintains the KMS keys used to encrypt DB instances and snapshots.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Amazon RDS encryption uses the industry standard AES-256 encryption algorithm to encrypt your data on the server that hosts your DB instance."

- [x] **`rds/logging`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides CloudWatch, CloudTrail, Enhanced Monitoring, Performance Insights and database logs.
  - **Customer:** Collect monitoring data and configure alarms and log exports.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.LoggingAndMonitoring.html> — "You should collect monitoring data from all of the parts of your AWS solution so that you can more easily debug a multi-point failure if one occurs."

- [x] **`rds/patching`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Applies DB engine patches during the maintenance window.
  - **Customer:** Choose maintenance windows and apply OS/application patches where applicable.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "You have to configure security only for your use cases. You don't have to configure security access for processes that Amazon RDS manages."

- [x] **`rds/physical-security`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/DataDurability.html> — "AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud."

- [x] **`rds/traffic-filtering`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **Customer:** Run DB instances in a VPC and control access with security groups.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Run your DB instance in a virtual private cloud (VPC) based on the Amazon VPC service for the greatest possible network access control."

- [ ] **`rds/vulnerability-scanning`** — Shared Responsibility · `draft`
  - **AWS:** Patches the managed database engine and host infrastructure.
  - **Customer:** Scans and remediates vulnerabilities in applications and database objects, and applies engine upgrades and configuration fixes.
  - **Source:** <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html> — "Use the security features of your DB engine to control who can log in to the databases on a DB instance."

- [x] **`s3/authorization-policies`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides AWS IAM and S3 bucket policies that enable access control.
  - **Customer:** Creates and maintains IAM policies and bucket policies to apply least-privilege permissions.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Managing access to your data using IAM roles and other service configurations to apply the appropriate permissions."

- [x] **`s3/backup`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides S3 Versioning, Replication, Object Lock, and AWS Backup integration that enable backup and retention.
  - **Customer:** Configures and maintains versioning, replication, Object Lock, and backup plans.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/data-protection.html> — "You can use live replication to enable automatic, asynchronous copying of objects across Amazon S3 buckets."

- [x] **`s3/configuration-management`** — Customer-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS Config, which enables visibility into resource configuration and change history.
  - **Customer:** Enables and maintains AWS Config rules and audits bucket configuration.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/vulnerability-analysis-and-management.html> — "Enable AWS Config"

- [x] **`s3/data-classification`** — Customer-owned · `human_reviewed` (reviewed 2026-11-05)
  - **Customer:** Classifying your assets.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Classifying your assets."

- [x] **`s3/disaster-recovery-availability`** — AWS-owned · `human_reviewed` (reviewed 2026-11-12)
  - **AWS:** Redundantly stores objects across a minimum of three Availability Zones and repairs lost redundancy.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/DataDurability.html> — "Designed to provide 99.999999999% durability and 99.99% availability of objects over a given year."

- [x] **`s3/encryption-at-rest`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Encrypts new objects by default with SSE-S3 and manages the service-side keys.
  - **Customer:** Configures SSE-KMS or DSSE-KMS and maintains the KMS key policies when key control is required.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "Amazon S3 now applies server-side encryption with Amazon S3 managed keys (SSE-S3) as the base level of encryption for every bucket in Amazon S3."

- [x] **`s3/encryption-in-transit`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Supports SSL/TLS for data in transit.
  - **Customer:** Enforce HTTPS/TLS in bucket policies and clients.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "You can protect data in transit by using Secure Socket Layer/Transport Layer Security (SSL/TLS)."

- [x] **`s3/incident-response`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Provides AWS CloudTrail and Amazon GuardDuty detection services that enable S3 incident detection.
  - **Customer:** Enables and maintains detection and responds to S3 incidents.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Enabling detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3."

- [x] **`s3/key-management`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Manages SSE-S3 keys; integrates with AWS KMS for SSE-KMS.
  - **Customer:** Creates and maintains KMS key policies and key lifecycle when using SSE-KMS.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html> — "If you want to set a different default encryption configuration in the destination bucket, you can use SSE-KMS or DSSE-KMS."

- [x] **`s3/logging`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides AWS CloudTrail and S3 server access logging that enable logging of S3 API activity and access requests.
  - **Customer:** Configures and maintains trails, server access logs, and log destinations.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Enabling detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3."

- [x] **`s3/patching`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** Patches and operates the S3 service infrastructure.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/vulnerability-analysis-and-management.html> — "AWS handles basic security tasks like guest operating system (OS) and database patching, firewall configuration, and disaster recovery."

- [x] **`s3/physical-security`** — AWS-owned · `human_reviewed` (reviewed 2026-11-11)
  - **AWS:** AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud."

- [x] **`s3/traffic-filtering`** — Shared Responsibility · `human_reviewed` (reviewed 2026-11-05)
  - **AWS:** Provides VPC endpoints, bucket policies, and public access block mechanisms that enable network and access control for S3.
  - **Customer:** Configures and maintains bucket policies, public access blocks, and VPC endpoint policies to control access to buckets.
  - **Source:** <https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html> — "Managing access to your data using IAM roles and other service configurations to apply the appropriate permissions."
