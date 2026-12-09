roles = [
    {
        "RoleName": "ProductionDeployRole",
        "TrustPolicy": {
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": "arn:aws:iam::111122223333:role/CI-CD-DeploymentRole"
                    },
                    "Action": "sts:AssumeRole"
                }
            ]
        }
    },
    {
        "RoleName": "SharedOperationsRole",
        "TrustPolicy": {
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": "arn:aws:iam::111122223333:root"
                    },
                    "Action": "sts:AssumeRole"
                }
            ]
        }
    },
    {
        "RoleName": "LambdaExecutionRole",
        "TrustPolicy": {
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "Service": "lambda.amazonaws.com"
                    },
                    "Action": "sts:AssumeRole"
                }
            ]
        }
    },
    {
        "RoleName": "MultipleTrustedPrincipals",
        "TrustPolicy": {
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": [
                            "arn:aws:iam::111122223333:role/BuildRole",
                            "arn:aws:iam::444455556666:root"
                        ]
                    },
                    "Action": ["sts:AssumeRole"]
                }
            ]
        }
    },
    {
        "RoleName": "FederatedActionMismatch",
        "TrustPolicy": {
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": "arn:aws:iam::111122223333:root"
                    },
                    "Action": "sts:AssumeRoleWithSAML"
                }
            ]
        }
    },
    {
        "RoleName": "MultipleStatements",
        "TrustPolicy": {
            "Statement": [
                {
                    "Effect": "Deny",
                    "Principal": {
                        "AWS": "arn:aws:iam::111122223333:root"
                    },
                    "Action": ["sts:AssumeRole"]
                },
                {
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": "arn:aws:iam::111122223333:root"
                    },
                    "Action": ["sts:AssumeRole"]
                }
            ]
        }
    }
]

def inspect_roles(roles):
    for role in roles:
        name = role.get("RoleName")
        trust_policy = role.get("TrustPolicy")
        statement = trust_policy.get("Statement")

        for item in statement:
            principal = item.get("Principal", {})
            aws_principals = principal.get("AWS", [])

            if isinstance(aws_principals, str):
                aws_principals = [aws_principals]

            effect = item.get("Effect")

            action = item.get("Action", [])
            if isinstance(action, str):
                action = [action]

            if effect == "Allow" and "sts:AssumeRole" in action and any(arn.endswith(":root") for arn in aws_principals):
                print(name, "REVIEW_ACCOUNT_TRUST")
            else:
                print(name, "NO_ACCOUNT_TRUST_FLAG")


inspect_roles(roles)
