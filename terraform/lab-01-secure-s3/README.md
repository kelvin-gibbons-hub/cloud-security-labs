# Day 31 — Secure Amazon S3 with Terraform

## Project Overview

This project demonstrates how Terraform can be used to define Amazon S3 infrastructure with explicit public-access protections.

The lab focuses on infrastructure as code (IaC), preventive cloud security, secure configuration practices, and local Terraform validation.

**Environment:** Windows PowerShell, Terraform v1.17.3, AWS provider configuration.

**Deployment status:** Not deployed to AWS.

## 1. Objective

- Define an Amazon S3 bucket using Terraform.
- Identify missing explicit public-access protections.
- Implement the four S3 Block Public Access settings.
- Correct Terraform configuration errors.
- Validate the configuration locally.
- Document the security risk, remediation, and verification limitations.

## 2. Terraform Configuration

The project contains a `main.tf` file defining:

- The Terraform version and HashiCorp AWS provider requirements.
- An AWS provider configured for `us-east-1`.
- An S3 bucket resource using a generated bucket-name prefix.
- A separate S3 Block Public Access resource referencing the bucket.

### Public Access Protection

```hcl
resource "aws_s3_bucket_public_access_block" "security_lab" {
  bucket = aws_s3_bucket.security_lab.id

  block_public_acls       = true
  ignore_public_acls      = true
  block_public_policy     = true
  restrict_public_buckets = true
}
```

All four protections are explicitly enabled.

## 3. Security Finding

### Missing Explicit S3 Block Public Access Configuration

**Finding:** The initial Terraform configuration defined an S3 bucket without explicitly declaring bucket-level public-access protections.

**Root Cause:** The configuration lacked an `aws_s3_bucket_public_access_block` resource.

**Security Impact:** The absence of explicit bucket-level protections could allow future changes to introduce unwanted public access, depending on other AWS controls. The lab did not establish that the bucket was publicly accessible.

**Remediation:** Added the public-access-block resource with all four settings enabled.

**Verification:** Ran `terraform fmt` and `terraform validate`. The corrected configuration passed validation.

## 4. Troubleshooting

During implementation, Terraform returned `Invalid reference` errors because the Boolean values were written using Python syntax:

```hcl
block_public_acls = True
```

Terraform HCL requires lowercase Boolean literals:

```hcl
block_public_acls = true
```

After correcting all four values, validation succeeded.

## 5. Verification Results

| Check | Result |
|---|---|
| Terraform CLI installation | Passed — v1.17.3 |
| Provider initialization | Passed |
| Terraform formatting | Executed |
| Terraform configuration validation | Passed |
| Four explicit Block Public Access settings | Configured |
| AWS deployment | Not performed |
| Live AWS security verification | Not performed |

Successful configuration validation does not guarantee that an infrastructure deployment is secure.

## 6. Security Principles

**Infrastructure as Code:** Infrastructure settings can be version-controlled, reviewed, and reproduced.

**Preventive Security:** Explicit security controls help reduce misconfiguration risks before deployment.

**Public Access Restriction:** S3 Block Public Access reduces the risk of unintended exposure through public ACLs and bucket policies.

**Defense in Depth:** Public-access protection does not replace IAM permissions, encryption, logging, or other appropriate controls.

**Verification:** Configuration validity and deployed security must be evaluated separately.

## 7. Limitations

This project does not:

- Deploy an S3 bucket.
- Inspect live AWS resources.
- Test actual public access.
- Evaluate organizational policies or IAM effective permissions.
- Enable or verify encryption and logging controls.
- Run an independent IaC security scanner.
- Execute a CI/CD security pipeline.

The lab demonstrates foundational secure Terraform configuration, not a complete production-ready S3 deployment.

## 8. Future Improvements

- Add automated IaC security scanning.
- Introduce Terraform CI checks in GitHub Actions.
- Test policy-as-code requirements.
- Add explicit encryption and logging configurations as appropriate.
- Perform controlled deployment and AWS verification in a future lab.

---

**Curriculum:** AI Security Engineer / Architect  
**Session:** Day 31  
**Focus:** Terraform, DevSecOps, AWS S3 Security  
**Status:** Configuration locally validated; no AWS deployment.

---

## Day 32 — Automated Terraform Security Scanning

### Objective

Extend the secure S3 Terraform lab with automated infrastructure-as-code security scanning using GitHub Actions and Checkov.

The objective was to detect configuration weaknesses before deployment, remediate one verified finding, and document remaining risks.

### Implementation

Created the GitHub Actions workflow:

`.github/workflows/terraform-security.yml`

The workflow:

- Runs when matching Terraform files or the workflow configuration change.
- Supports manual execution.
- Uses read-only repository permissions.
- Checks out the repository on a GitHub-hosted runner.
- Executes Checkov against the Terraform S3 lab.
- Reports security-policy failures without deploying resources.

### Initial Security Scan

Checkov reported six findings:

| Check ID | Issue |
|---|---|
| CKV_AWS_21 | S3 versioning not enabled |
| CKV_AWS_18 | Access logging not configured |
| CKV_AWS_145 | KMS encryption not configured |
| CKV2_AWS_61 | Lifecycle configuration missing |
| CKV_AWS_144 | Cross-region replication missing |
| CKV2_AWS_62 | Event notifications missing |

### Remediation

The versioning finding was selected for remediation.

Added a dedicated Terraform resource:

```hcl
resource "aws_s3_bucket_versioning" "security_lab" {
  bucket = aws_s3_bucket.security_lab.id

  versioning_configuration {
    status = "Enabled"
  }
}
```

An initial incorrect placement of `versioning_configuration` inside the public-access-block resource was identified and corrected.

### Verification

After the corrected configuration was committed, Checkov was executed again through GitHub Actions.

**Observed results:**

- Initial reported findings: 6
- `CKV_AWS_21`: Passed after remediation
- Remaining reported findings: 5
- Overall security scan: Remaining failures reported
- AWS deployment: Not performed

The results support the conclusion that the targeted source-code remediation satisfied the scanner's versioning check.

### Residual Findings

The following checks remain open:

- `CKV_AWS_18` — Access logging
- `CKV_AWS_145` — KMS encryption
- `CKV2_AWS_61` — Lifecycle configuration
- `CKV_AWS_144` — Cross-region replication
- `CKV2_AWS_62` — Event notifications

These findings require additional risk assessment or remediation. They have not been accepted as production risks or suppressed.

### Lessons Learned

This lab demonstrated the difference between Terraform configuration validation and infrastructure security scanning.

It reinforced the importance of examining scanner evidence, verifying resource structure, correcting root causes, and re-running automated checks after changes.

A failed CI security check can provide valuable evidence even when the targeted remediation is successful.

### Limitations and Future Improvements

- The scan inspected Terraform source code, not deployed AWS resources.
- No live S3 configuration or data-access controls were tested.
- The remaining findings require contextual assessment.
- Future work should introduce pull-request checks, automated Terraform validation, and risk-based security gates.
- Third-party GitHub Actions should ultimately be pinned to reviewed commit hashes for supply-chain integrity.

**Day 32 Status:** Automated scanner operational; one targeted finding remediated and verified; five findings remain open.

