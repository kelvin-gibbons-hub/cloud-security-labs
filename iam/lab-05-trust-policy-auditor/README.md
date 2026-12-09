# IAM Trust Policy Auditor — Day 28

Python-based AWS IAM trust-policy auditing lab that identifies account-level trust relationships requiring security review, with support for multiple principals and policy statements.

## Objective

To write a Python script capable of inspecting multiple IAM role trust policies and identifying potentially overbroad trust relationships.

## Detection Logic

The script iterates through IAM roles and trust-policy statements. Then, normalizes string and list representations as it pulls key values from the statements. Next, it checks for an Allow involving sts:AssumeRole. Finally, it flags an AWS account-root principal using .endswith(":root").

## Test Results

ProductionDeployRole NO_ACCOUNT_TRUST_FLAG
SharedOperationsRole REVIEW_ACCOUNT_TRUST
LambdaExecutionRole NO_ACCOUNT_TRUST_FLAG
MultipleTrustedPrincipals REVIEW_ACCOUNT_TRUST
FederatedActionMismatch NO_ACCOUNT_TRUST_FLAG
MultipleStatements NO_ACCOUNT_TRUST_FLAG
MultipleStatements REVIEW_ACCOUNT_TRUST

All seven reported test results are correct.

## Security Finding

The auditor returned REVIEW_ACCOUNT_TRUST for SharedOperationsRole (MultipleTrustedPrincipals, MultipleStatements). Potentially, account-level trust may permit more source-account principals to become eligible to assume the role than the application requires, subject to their own permissions and other applicable controls. I recommend reviewing the business requirement and restricting the trusted principal if account-level delegation isn't necessary.

## Limitations

The auditor examines individual Allow statements to identify potentially broad trust. It does not calculate effective authorization across all statements. Other limitations include unsupported IAM Conditions, wildcard principals, and malformed or unexpected policy structures.


## Lessons Learned

I learned the importance of normalization, how to use any() and the string method .endswith() .
