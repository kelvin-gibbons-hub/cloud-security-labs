terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "security_lab" {
  bucket_prefix = "day31-security-lab-"

  tags = {
    Project     = "CloudSecurityLabs"
    Environment = "Training"
  }
}
resource "aws_s3_bucket_public_access_block" "security_lab" {
  bucket = aws_s3_bucket.security_lab.id

  block_public_acls       = true
  ignore_public_acls      = true
  block_public_policy     = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "security_lab" {
  bucket = aws_s3_bucket.security_lab.id

  versioning_configuration {
    status = "Enabled"
  }
}
