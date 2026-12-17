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
