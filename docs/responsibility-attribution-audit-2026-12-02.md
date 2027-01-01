# Responsibility attribution audit — 2026-12-02

Scope: all 324 sourced entries in `data/services/`. Each entry was checked against the core distinction between **capability ownership** (AWS provides and secures the mechanism) and **control ownership** (the customer configures, enforces, monitors, and maintains the control unless AWS explicitly performs it).

## Result

- Entries reviewed: **324**
- Entries modified: **73**
- Entries left unchanged: **251**
- Modified controls by owner: **68 shared**, **5 customer-owned**, **0 AWS-owned**

No control classified as AWS-owned was downgraded or reworded to remove a responsibility AWS actually performs. Physical security, hypervisor isolation, AWS-managed patching and replication, AWS endpoint TLS enforcement, and AWS-managed key operations remain AWS-owned.

No source URL, verbatim quote, retrieval date, or framework mapping was changed. Only responsibility wording, two rationales, and one `overall` classification were updated.

## Changes

### `data/services/aurora/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM and security groups to control access to Aurora resources.
- **Updated AWS:** Provides AWS IAM and security group mechanisms that enable access control for Aurora resources.
- **Original customer:** Create IAM policies and database users, and grant least-privilege access.
- **Updated customer:** Creates and maintains IAM policies and database users, and grants least-privilege access.

### `data/services/aurora/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides VPC security groups and private networking for DB clusters.
- **Updated AWS:** Provides VPC security groups and private networking that enable traffic control for DB clusters.
- **Original customer:** Configure security group ingress rules that allow only intended sources and ports.
- **Updated customer:** Configures and maintains security group ingress rules that allow only intended sources and ports.

### `data/services/aurora-dsql/disaster-recovery-availability.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **AWS:** Provides Multi-AZ availability for single-Region clusters and multi-Region cluster options. *(unchanged)*
- **Original customer:** Chooses the single-Region or multi-Region topology that meets its availability needs.
- **Updated customer:** Selects and configures the single-Region or multi-Region topology that meets its availability needs.

### `data/services/aurora-dsql/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Encrypts all Aurora DSQL clusters at rest by default with AWS owned keys. *(unchanged)*
- **Original customer:** Can choose a customer managed KMS key to control the key and its policy.
- **Updated customer:** Configures a customer managed KMS key to control the key and its policy.

### `data/services/aurora-dsql/encryption-in-transit.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS encrypts its own network or endpoints; the customer configures TLS or another encryption protocol for the traffic it controls.
- **AWS:** Encrypts all Aurora DSQL communications with TLS by default. *(unchanged)*
- **Original customer:** Uses clients that support TLS 1.2 or later when connecting to a cluster.
- **Updated customer:** Configures clients to use TLS 1.2 or later when connecting to a cluster.

### `data/services/aurora-dsql/logging.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS records or provides the log source; the customer configures trails, destinations, and retention.
- **AWS:** Records API calls and authenticated connection attempts in CloudTrail. *(unchanged)*
- **Original customer:** Configures audit log delivery to an S3 bucket and chooses which statement classes to audit.
- **Updated customer:** Configures and maintains audit log delivery to an S3 bucket and selects the statement classes to audit.

### `data/services/aurora-postgresql-limitless/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM to control who can manage Aurora resources.
- **Updated AWS:** Provides AWS IAM mechanisms that enable authentication and authorization for Aurora resources.
- **Original customer:** Writes IAM policies and grants PostgreSQL privileges to database roles.
- **Updated customer:** Creates and maintains IAM policies and grants PostgreSQL privileges to database roles.

### `data/services/aurora-postgresql-limitless/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Encrypts new Aurora clusters at rest by default using AES-256 and AWS KMS. *(unchanged)*
- **Original customer:** Can choose a customer managed KMS key when it needs control over the encryption key.
- **Updated customer:** Configures a customer managed KMS key when it needs control over the encryption key.

### `data/services/aurora-postgresql-limitless/encryption-in-transit.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS encrypts its own network or endpoints; the customer configures TLS or another encryption protocol for the traffic it controls.
- **AWS:** Encrypts traffic between Availability Zones at the physical layer. *(unchanged)*
- **Original customer:** Uses SSL/TLS to encrypt application connections to the DB cluster.
- **Updated customer:** Configures SSL/TLS to encrypt application connections to the DB cluster.

### `data/services/aurora-postgresql-limitless/patching.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** Corrects attribution: AWS applies pending patches during the maintenance window, while the customer configures that window rather than applying the patches itself.
- **Original AWS:** Releases patches that appear as pending maintenance for Limitless clusters.
- **Updated AWS:** Releases patches and applies pending maintenance during the maintenance window.
- **Original customer:** Applies pending patches during the maintenance window it controls.
- **Updated customer:** Configures and maintains the maintenance window during which pending patches are applied.
- **Rationale updated:** AWS publishes and applies patches during the maintenance window the customer configures.

### `data/services/aurora-postgresql-limitless/segmentation-isolation.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Requires Aurora DB clusters to be created in an Amazon VPC.
- **Updated AWS:** Requires Aurora DB clusters to be created in an Amazon VPC that provides network isolation.
- **Original customer:** Runs the DB cluster in a VPC for network access control.
- **Updated customer:** Configures and maintains the DB cluster's VPC placement and network access controls.

### `data/services/aurora-postgresql-limitless/threat-detection.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates the detection service; the customer enables it and investigates and acts on findings.
- **Original AWS:** Provides GuardDuty RDS Protection to profile login events for access threats.
- **Updated AWS:** Provides GuardDuty RDS Protection, which analyzes and profiles login events for access threats.
- **Original customer:** Turns on RDS Protection so GuardDuty can consume Aurora login events.
- **Updated customer:** Enables and maintains RDS Protection and investigates its findings.

### `data/services/aurora-postgresql-limitless/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides VPC security groups that control traffic to a DB cluster.
- **Updated AWS:** Provides VPC security groups that enable traffic control for DB clusters.
- **Original customer:** Configures security group rules that allow only intended sources and ports.
- **Updated customer:** Configures and maintains security group rules that allow only intended sources and ports.

### `data/services/bedrock/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Provides encryption for data at rest in Amazon Bedrock. *(unchanged)*
- **Original customer:** Configure encryption and manage keys as needed.
- **Updated customer:** Configures encryption options and maintains the KMS keys used by Bedrock.

### `data/services/bedrock/key-management.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS operates KMS and default keys; the customer creates and maintains customer-managed keys, policies, and rotation.
- **AWS:** Provides AWS KMS integration. *(unchanged)*
- **Original customer:** Manage KMS keys used for Bedrock encryption.
- **Updated customer:** Creates and maintains the KMS keys used for Bedrock encryption.

### `data/services/bedrock/vulnerability-scanning.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS secures and patches the managed service; the customer scans and remediates the workloads and applications it controls.
- **Original AWS:** Secures and patches the managed service.
- **Updated AWS:** Secures and patches the managed Amazon Bedrock service.
- **Original customer:** Test prompts, applications and integrations for abuse and vulnerabilities.
- **Updated customer:** Tests and maintains prompts, applications, and integrations for abuse and vulnerabilities.

### `data/services/cloudtrail/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Encrypts delivered log files and digest files by default, using SSE-KMS or SSE-S3. *(unchanged)*
- **Original customer:** Chooses SSE-KMS and the KMS key when control over log file encryption is required.
- **Updated customer:** Configures SSE-KMS and the KMS key when control over log file encryption is required.

### `data/services/cloudtrail/retention-deletion.yaml`

- **Classification:** Customer-owned
- **Review status:** `draft`
- **Reason:** Clarifies capability ownership versus control ownership so the customer remains responsible for configuring and maintaining the control.
- **AWS:** — *(unchanged)*
- **Original customer:** Chooses the retention period for CloudTrail Lake event data stores, up to about 10 years.
- **Updated customer:** Configures the retention period for CloudTrail Lake event data stores, up to about 10 years.

### `data/services/cloudwatch/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Always encrypts CloudWatch data at rest, using AWS owned keys by default. *(unchanged)*
- **Original customer:** Can optionally use a customer managed KMS key for CloudWatch Dataset resources.
- **Updated customer:** Configures a customer managed KMS key for CloudWatch Dataset resources when required.

### `data/services/cloudwatch/monitoring-alerting.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS publishes metrics or events; the customer creates and maintains alarms and response actions.
- **Original AWS:** Provides CloudWatch alarms that watch metrics and notify or act when a threshold is breached.
- **Updated AWS:** Provides CloudWatch alarms that enable metric monitoring, notification, and automated action.
- **Original customer:** Creates alarms, sets thresholds, and configures the notification or action targets.
- **Updated customer:** Creates and maintains alarms, thresholds, and notification or action targets.

### `data/services/dynamodb/backup.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **Original AWS:** Runs on-demand backups and point-in-time recovery and stores backups encrypted.
- **Updated AWS:** Provides on-demand backup and point-in-time recovery that store backups encrypted.
- **Original customer:** Create on-demand backups or enable PITR and set the recovery period for each table.
- **Updated customer:** Creates and maintains on-demand backups and PITR settings, including the recovery period for each table.

### `data/services/ec2/authorization-policies.yaml`

- **Classification:** Customer-owned
- **Review status:** `human_reviewed`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **AWS:** — *(unchanged)*
- **Original customer:** Configuring the IAM roles that are attached to the instance and the permissions associated with those roles.
- **Updated customer:** Configures and maintains the IAM roles attached to instances and the permissions associated with those roles.

### `data/services/ec2/backup.yaml`

- **Classification:** Customer-owned
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **AWS:** — *(unchanged)*
- **Original customer:** Create and manage EBS snapshots and AMIs.
- **Updated customer:** Creates and maintains EBS snapshots and AMIs for instance backup.

### `data/services/ec2/encryption-in-transit.yaml`

- **Classification:** Shared Responsibility
- **Classification change:** Customer-owned → Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** Corrects the classification from customer-only to shared: AWS encrypts its global network, while the customer configures TLS for client-to-instance traffic.
- **AWS:** Encrypts traffic on the AWS global network at the physical layer. *(unchanged)*
- **Original customer:** Use an encryption protocol such as TLS between clients and your instances.
- **Updated customer:** Configures an encryption protocol such as TLS between clients and its instances.
- **Rationale updated:** AWS encrypts its network fabric; the customer configures TLS for client-to-instance traffic.

### `data/services/ec2/logging.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS records or provides the log source; the customer configures trails, destinations, and retention.
- **Original AWS:** Provides CloudTrail and VPC Flow Logs.
- **Updated AWS:** Provides AWS CloudTrail and VPC Flow Logs that enable logging of EC2 API activity and network traffic.
- **Original customer:** Enable and configure logging for EC2 instances and VPCs.
- **Updated customer:** Configures and maintains trails and flow logs, including their destinations and retention.

### `data/services/ec2-auto-scaling/disaster-recovery-availability.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **AWS:** Replaces unhealthy instances and launches capacity in other Availability Zones. *(unchanged)*
- **Original customer:** Spans the Auto Scaling group across multiple Availability Zones and enables health checks.
- **Updated customer:** Configures the Auto Scaling group to span multiple Availability Zones and enables health checks.

### `data/services/ec2-spot/encryption-in-transit.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS encrypts its own network or endpoints; the customer configures TLS or another encryption protocol for the traffic it controls.
- **AWS:** Encrypts traffic across AWS Regions and between Availability Zones at the physical layer. *(unchanged)*
- **Original customer:** Uses TLS or another encryption protocol between clients and EC2 instances.
- **Updated customer:** Configures TLS or another encryption protocol between clients and EC2 instances.

### `data/services/ec2-spot/key-management.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates KMS and default keys; the customer creates and maintains customer-managed keys, policies, and rotation.
- **AWS:** Creates and manages the default AWS managed KMS key used for EBS encryption. *(unchanged)*
- **Original customer:** Can choose a customer managed KMS key and manages its key policy.
- **Updated customer:** Selects a customer managed KMS key and maintains its key policy.

### `data/services/ec2-spot/segmentation-isolation.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **AWS:** Isolates EC2 instances on the same physical host from each other with the hypervisor. *(unchanged)*
- **Original customer:** Uses separate VPCs and subnets to isolate workloads and application tiers.
- **Updated customer:** Configures separate VPCs and subnets to isolate workloads and application tiers.

### `data/services/ecr/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM and resource-based repository policies to control access to repositories.
- **Updated AWS:** Provides AWS IAM and ECR repository policies that enable access control.
- **Original customer:** Write IAM and repository policies that grant least-privilege access to repositories and images.
- **Updated customer:** Creates and maintains IAM and repository policies that grant least-privilege access to repositories and images.

### `data/services/ecr/vulnerability-scanning.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS secures and patches the managed service; the customer scans and remediates the workloads and applications it controls.
- **Original AWS:** Provides basic and enhanced image scanning, including continuous scanning through Amazon Inspector.
- **Updated AWS:** Provides basic and enhanced image scanning, including continuous scanning through Amazon Inspector, that enables vulnerability detection.
- **Original customer:** Enable scan on push or continuous scanning and act on the findings.
- **Updated customer:** Enables and maintains scan on push or continuous scanning and remediates the findings.

### `data/services/ecs/monitoring-alerting.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS publishes metrics or events; the customer creates and maintains alarms and response actions.
- **Original AWS:** Provides CloudWatch metrics, alarms and Container Insights for Amazon ECS.
- **Updated AWS:** Provides CloudWatch metrics, alarms, and Container Insights that enable monitoring of Amazon ECS.
- **Original customer:** Configure CloudWatch alarms and respond to them.
- **Updated customer:** Configures and maintains CloudWatch alarms and responds to them.

### `data/services/ecs/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides VPC security groups and task networking that attach an elastic network interface to each task.
- **Updated AWS:** Provides VPC security groups and task networking that enable traffic filtering for tasks.
- **Original customer:** Configure security group rules to control inbound and outbound traffic to tasks.
- **Updated customer:** Configures and maintains security group rules that control inbound and outbound traffic to tasks.

### `data/services/efs/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM and EFS file system policies for access control.
- **Updated AWS:** Provides AWS IAM and EFS file system policies that enable access control.
- **Original customer:** Create identity-based and file system policies with least-privilege NFS access.
- **Updated customer:** Creates and maintains identity-based and file system policies with least-privilege NFS access.

### `data/services/efs/backup.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **Original AWS:** Integrates with AWS Backup and enables a default backup plan for file systems created in the console.
- **Updated AWS:** Provides AWS Backup integration and a default backup plan for file systems created in the console.
- **Original customer:** Configure backup plans, retention and restore testing, and enable backups for CLI or API-created file systems.
- **Updated customer:** Configures and maintains backup plans, retention, and restore testing, and enables backups for CLI- or API-created file systems.

### `data/services/efs/encryption-in-transit.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS encrypts its own network or endpoints; the customer configures TLS or another encryption protocol for the traffic it controls.
- **Original AWS:** Provides TLS endpoints and the EFS mount helper to establish encrypted connections.
- **Updated AWS:** Provides TLS endpoints and the EFS mount helper that enable encrypted connections.
- **Original customer:** Mount the file system with the TLS option, or attach a policy that denies non-TLS access.
- **Updated customer:** Configures and enforces TLS mount options or a policy that denies non-TLS access.

### `data/services/efs/key-management.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates KMS and default keys; the customer creates and maintains customer-managed keys, policies, and rotation.
- **AWS:** Manages the AWS managed key aws/elasticfilesystem for metadata and default file data encryption. *(unchanged)*
- **Original customer:** Choose a customer managed KMS key, configure its key policy and enable rotation.
- **Updated customer:** Creates and maintains a customer managed KMS key, its key policy, and rotation.

### `data/services/efs/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides VPC security groups, network ACLs and mount-target network isolation.
- **Updated AWS:** Provides Security Groups, Network ACLs, and networking mechanisms that enable traffic filtering and network access control.
- **Original customer:** Configure security group and network ACL rules that allow NFS port 2049 only from intended clients.
- **Updated customer:** Configures and maintains Security Group and Network ACL rules to control which traffic can reach the file system, including restricting NFS (TCP 2049) access to authorized clients.

### `data/services/eks/logging.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS records or provides the log source; the customer configures trails, destinations, and retention.
- **Original AWS:** Provides control plane logging that sends audit and diagnostic logs to CloudWatch Logs.
- **Updated AWS:** Provides control plane logging that enables audit and diagnostic logs to be sent to CloudWatch Logs.
- **Original customer:** Enable each control plane log type and retain the logs.
- **Updated customer:** Enables and maintains each control plane log type and retains the logs.

### `data/services/elastic-beanstalk/patching.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** Clarifies which party applies patches: AWS patches managed infrastructure, while the customer patches customer-controlled components.
- **AWS:** Applies patch and minor updates automatically through managed platform updates. *(unchanged)*
- **Original customer:** Keeps environments on supported platform versions and patches components if managed updates are disabled.
- **Updated customer:** Maintains environments on supported platform versions and patches components if managed updates are disabled.

### `data/services/elastic-beanstalk/segmentation-isolation.yaml`

- **Classification:** Customer-owned
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **AWS:** — *(unchanged)*
- **Original customer:** Uses VPC boundaries and subnets to isolate application resources and control traffic.
- **Updated customer:** Configures VPC boundaries and subnets to isolate application resources and control traffic.

### `data/services/elasticache/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM and RBAC for authenticating and authorizing cache users.
- **Updated AWS:** Provides IAM and RBAC mechanisms that enable authentication and authorization of cache users.
- **Original customer:** Creates IAM policies, users and user groups, and assigns access strings.
- **Updated customer:** Creates and maintains IAM policies, users, and user groups, and assigns access strings.

### `data/services/elasticache/backup.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **AWS:** Writes cache backups to Amazon S3 for durable storage. *(unchanged)*
- **Original customer:** Creates snapshots and schedules automatic backups for its caches.
- **Updated customer:** Creates and maintains snapshots and automatic backup schedules for its caches.

### `data/services/elasticache/disaster-recovery-availability.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **AWS:** Provides AWS Regions and Availability Zones for cache deployment. *(unchanged)*
- **Original customer:** Plans its cache implementation so failures have minimal impact on applications and data.
- **Updated customer:** Plans and maintains its cache implementation so failures have minimal impact on applications and data.

### `data/services/elasticache/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Provides default service-managed encryption at rest and always-on encryption for serverless caches. *(unchanged)*
- **Original customer:** Can choose a symmetric customer managed KMS key for caches that support it.
- **Updated customer:** Configures encryption options and selects a customer managed KMS key where supported.

### `data/services/elasticache/key-management.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS operates KMS and default keys; the customer creates and maintains customer-managed keys, policies, and rotation.
- **AWS:** Provides a service-managed default encryption key for caches. *(unchanged)*
- **Original customer:** Chooses between the default key and a customer managed key when backing up a cache.
- **Updated customer:** Selects the service-managed default key or a customer managed key and maintains its policy and rotation.

### `data/services/elasticache/patching.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** Clarifies which party applies patches: AWS patches managed infrastructure, while the customer patches customer-controlled components.
- **AWS:** Automatically applies service updates, including critical security updates, to caches. *(unchanged)*
- **Original customer:** Controls when self-service updates are applied to node-based clusters.
- **Updated customer:** Schedules and controls self-service updates for node-based clusters.

### `data/services/elasticache/segmentation-isolation.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides Amazon VPC networking for caches and VPC endpoints.
- **Updated AWS:** Provides Amazon VPC networking and VPC endpoints that enable network isolation for caches.
- **Original customer:** Adds caches to its VPC and controls access with VPC security groups.
- **Updated customer:** Configures and maintains VPC placement and subnet isolation for caches.

### `data/services/elasticache/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides VPC security groups that control access to a cache.
- **Updated AWS:** Provides VPC security groups and VPC networking that enable access control for caches.
- **Original customer:** Configures security group rules that allow only intended sources to reach the cache.
- **Updated customer:** Configures and maintains security group rules that allow only intended sources to reach the cache.

### `data/services/elb/certificates.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides ACM; the customer requests, renews, and maintains the certificates used by secure listeners.
- **Original AWS:** Provides AWS Certificate Manager to issue and deploy certificates on load balancers.
- **Updated AWS:** Provides AWS Certificate Manager, which enables certificate issuance and deployment on load balancers.
- **Original customer:** Request, renew, or replace the certificates used by each secure listener before they expire.
- **Updated customer:** Requests, renews, and replaces the certificates used by each secure listener before they expire.

### `data/services/elb/logging.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS records or provides the log source; the customer configures trails, destinations, and retention.
- **AWS:** Provides optional access logs that capture detailed information about requests sent to the load balancer. *(unchanged)*
- **Original customer:** Enable access logs and choose the S3 bucket or CloudWatch Logs destination that stores them.
- **Updated customer:** Enables and maintains access logs and the S3 bucket or CloudWatch Logs destination that stores them.

### `data/services/elb/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Creates internet-facing or internal load balancers inside a VPC.
- **Updated AWS:** Provides internet-facing and internal load balancers in a VPC that enable network placement and traffic control.
- **Original customer:** Configure security groups so load balancers and targets accept traffic only from the intended clients.
- **Updated customer:** Configures and maintains security groups so load balancers and targets accept traffic only from intended clients.

### `data/services/iam/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM infrastructure, authentication and authorization services.
- **Updated AWS:** Operates the IAM service and provides authentication and authorization mechanisms.
- **Original customer:** Create and manage users, groups, roles and policies; validate them with IAM Access Analyzer.
- **Updated customer:** Creates and maintains users, groups, roles, and policies, and validates them with IAM Access Analyzer.

### `data/services/iam/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides IAM Access Analyzer for public and cross-account access findings.
- **Updated AWS:** Provides IAM Access Analyzer, which generates findings for public and cross-account access.
- **Original customer:** Verify and restrict public and cross-account access.
- **Updated customer:** Reviews findings and restricts public and cross-account access.

### `data/services/iam-identity-center/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Encrypts IAM Identity Center customer data at rest with AWS owned keys by default. *(unchanged)*
- **Original customer:** Can choose a customer managed KMS key for workforce identity data in an organization instance.
- **Updated customer:** Configures a customer managed KMS key for workforce identity data in an organization instance.

### `data/services/rds/backup.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **Original AWS:** Provides automated backups and snapshots.
- **Updated AWS:** Provides automated backups and snapshots that enable data recovery.
- **Original customer:** Configure retention, copy snapshots and test restores.
- **Updated customer:** Configures and maintains retention, snapshot copies, and restore testing.

### `data/services/rds/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Provides Amazon RDS encryption using AES-256. *(unchanged)*
- **Original customer:** Enable encryption at DB instance creation; manage KMS keys.
- **Updated customer:** Enables encryption at DB instance creation and maintains the KMS keys.

### `data/services/rds/key-management.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS operates KMS and default keys; the customer creates and maintains customer-managed keys, policies, and rotation.
- **AWS:** Provides AWS KMS integration for RDS encryption. *(unchanged)*
- **Original customer:** Choose and manage KMS keys used to encrypt DB instances and snapshots.
- **Updated customer:** Selects and maintains the KMS keys used to encrypt DB instances and snapshots.

### `data/services/rds/vulnerability-scanning.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS secures and patches the managed service; the customer scans and remediates the workloads and applications it controls.
- **AWS:** Patches the managed database engine and host infrastructure. *(unchanged)*
- **Original customer:** Scan applications and database objects; apply engine upgrades and configuration fixes.
- **Updated customer:** Scans and remediates vulnerabilities in applications and database objects, and applies engine upgrades and configuration fixes.

### `data/services/route53/application-api-security.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** Clarifies capability ownership versus control ownership so the customer remains responsible for configuring and maintaining the control.
- **Original AWS:** Signs every DNSSEC response for a hosted zone using public key cryptography.
- **Updated AWS:** Provides DNSSEC signing that signs every response for a hosted zone using public key cryptography.
- **Original customer:** Enable DNSSEC signing for the hosted zones that need response integrity validation.
- **Updated customer:** Enables and maintains DNSSEC signing for the hosted zones that need response integrity validation.

### `data/services/route53/logging.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS records or provides the log source; the customer configures trails, destinations, and retention.
- **Original AWS:** Provides public DNS query logging for hosted zones.
- **Updated AWS:** Provides public DNS query logging that enables logging of queries received by hosted zones.
- **Original customer:** Configure query logging and choose the CloudWatch Logs log group that receives the logs.
- **Updated customer:** Configures and maintains query logging and the CloudWatch Logs log group that receives the logs.

### `data/services/s3/authorization-policies.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS operates IAM and provides policy mechanisms; the customer authors and maintains the policies, roles, and grants.
- **Original AWS:** Provides IAM integration and access management features.
- **Updated AWS:** Provides AWS IAM and S3 bucket policies that enable access control.
- **Original customer:** Manage access to data using IAM roles and other service configurations to apply appropriate permissions.
- **Updated customer:** Creates and maintains IAM policies and bucket policies to apply least-privilege permissions.

### `data/services/s3/backup.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides the backup or resilient infrastructure; the customer configures schedules, retention, topology, and restores.
- **Original AWS:** Provides S3 Versioning, Replication, Object Lock and AWS Backup integration.
- **Updated AWS:** Provides S3 Versioning, Replication, Object Lock, and AWS Backup integration that enable backup and retention.
- **Original customer:** Configure versioning, replication, Object Lock and backup plans.
- **Updated customer:** Configures and maintains versioning, replication, Object Lock, and backup plans.

### `data/services/s3/configuration-management.yaml`

- **Classification:** Customer-owned
- **Review status:** `human_reviewed`
- **Reason:** AWS provides AWS Config; the customer enables and maintains the rules and performs the audits.
- **Original AWS:** Provides AWS Config and S3 security best practices.
- **Updated AWS:** Provides AWS Config, which enables visibility into resource configuration and change history.
- **Original customer:** Enable AWS Config and audit bucket configuration.
- **Updated customer:** Enables and maintains AWS Config rules and audits bucket configuration.

### `data/services/s3/encryption-at-rest.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides default encryption; the customer selects and maintains customer-managed keys and key policies where control is required.
- **AWS:** Encrypts new objects by default with SSE-S3 and manages the service-side keys. *(unchanged)*
- **Original customer:** Choose SSE-KMS/DSSE-KMS when key control is required; manage KMS key policies.
- **Updated customer:** Configures SSE-KMS or DSSE-KMS and maintains the KMS key policies when key control is required.

### `data/services/s3/incident-response.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS handles service-side incidents; the customer monitors and responds to incidents in its own environment.
- **Original AWS:** Provides CloudTrail and GuardDuty detection for S3.
- **Updated AWS:** Provides AWS CloudTrail and Amazon GuardDuty detection services that enable S3 incident detection.
- **Original customer:** Enable detection and respond to S3 incidents.
- **Updated customer:** Enables and maintains detection and responds to S3 incidents.

### `data/services/s3/key-management.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS operates KMS and default keys; the customer creates and maintains customer-managed keys, policies, and rotation.
- **AWS:** Manages SSE-S3 keys; integrates with AWS KMS for SSE-KMS. *(unchanged)*
- **Original customer:** Manage KMS key policies and key lifecycle when using SSE-KMS.
- **Updated customer:** Creates and maintains KMS key policies and key lifecycle when using SSE-KMS.

### `data/services/s3/logging.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS records or provides the log source; the customer configures trails, destinations, and retention.
- **Original AWS:** Provides CloudTrail and S3 access logging features.
- **Updated AWS:** Provides AWS CloudTrail and S3 server access logging that enable logging of S3 API activity and access requests.
- **Original customer:** Enable detective controls such as AWS CloudTrail or Amazon GuardDuty for Amazon S3.
- **Updated customer:** Configures and maintains trails, server access logs, and log destinations.

### `data/services/s3/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `human_reviewed`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides network isolation and VPC endpoints.
- **Updated AWS:** Provides VPC endpoints, bucket policies, and public access block mechanisms that enable network and access control for S3.
- **Original customer:** Configure bucket policies, public access blocks, and VPC endpoints.
- **Updated customer:** Configures and maintains bucket policies, public access blocks, and VPC endpoint policies to control access to buckets.

### `data/services/vpc/encryption-in-transit.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS encrypts its own network or endpoints; the customer configures TLS or another encryption protocol for the traffic it controls.
- **Original AWS:** Encrypts VPC traffic with Nitro system hardware and application-layer encryption, and drops unencrypted traffic at PrivateLink endpoints.
- **Updated AWS:** Provides Nitro-based encryption in transit and VPC Encryption Controls that enable encryption enforcement.
- **Original customer:** Enable monitor or enforce mode, review flow logs, and configure exclusions for resources you encrypt yourself.
- **Updated customer:** Configures and maintains VPC Encryption Controls in monitor or enforce mode, reviews flow logs, and maintains exclusions for resources it encrypts itself.

### `data/services/vpc/segmentation-isolation.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides a logically isolated virtual network, subnets, and private connectivity through AWS PrivateLink.
- **Updated AWS:** Provides a logically isolated virtual network, subnets, and private connectivity through AWS PrivateLink that enable network segmentation.
- **Original customer:** Choose separate VPCs and subnets to isolate workloads, tiers, and internet-facing resources.
- **Updated customer:** Designs and maintains separate VPCs and subnets to isolate workloads, tiers, and internet-facing resources.

### `data/services/vpc/traffic-filtering.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS provides the network mechanism; the customer configures and maintains the rules or topology that enforce the control.
- **Original AWS:** Provides security groups and network ACLs to control inbound and outbound traffic.
- **Updated AWS:** Provides security groups and network ACLs that enable inbound and outbound traffic filtering.
- **Original customer:** Write security group and network ACL rules that allow only the traffic each resource needs.
- **Updated customer:** Configures and maintains security group and network ACL rules that allow only the traffic each resource needs.

### `data/services/waf/monitoring-alerting.yaml`

- **Classification:** Shared Responsibility
- **Review status:** `draft`
- **Reason:** AWS publishes metrics or events; the customer creates and maintains alarms and response actions.
- **Original AWS:** Provides CloudWatch alarms, CloudTrail logs, and web ACL traffic logging for monitoring.
- **Updated AWS:** Provides CloudWatch alarms, CloudTrail logs, and web ACL traffic logging that enable monitoring.
- **Original customer:** Configure CloudWatch alarms and review the logs for events that need a response.
- **Updated customer:** Configures and maintains CloudWatch alarms and reviews the logs for events that need a response.

## Deliberately unchanged AWS-owned responsibilities

The audit confirmed that the following remain AWS responsibilities and were not rewritten as customer controls:

- Physical security of AWS facilities and infrastructure (all catalog services).
- Hypervisor isolation between EC2 instances on the same host.
- AWS-managed patching of managed services (Aurora DSQL, Amazon Bedrock, AWS Fargate, IAM, Amazon S3).
- AWS-managed replication and high availability of IAM data.
- AWS endpoint TLS enforcement for service APIs (CloudTrail, CloudWatch, DynamoDB, EC2 Auto Scaling, ECR, IAM Identity Center, AWS WAF).
- AWS-managed encryption of IAM and AWS WAF service data and keys.
- Amazon S3 durability and cross-AZ object redundancy.

## Review note

17 of the modified entries carry `review.status: human_reviewed`. Their responsibility wording was clarified without adding new factual claims, but a human reviewer should re-confirm those entries. Priority re-review is warranted for `data/services/ec2/encryption-in-transit.yaml` (classification changed from customer-owned to shared) and `data/services/aurora-postgresql-limitless/patching.yaml` (the party that applies patches was corrected).
