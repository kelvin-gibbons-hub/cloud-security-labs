# Day 30 — Object-Level Authorization Security Lab

## Project Overview

This project implements a Python-based object-level authorization function that controls access to documents based on user account status, document ownership, and administrator privileges.

The lab demonstrates how incorrect authorization logic can deny legitimate users access and potentially grant elevated access to unauthorized users.

The exercise focuses on Broken Object Level Authorization (BOLA), role-based authorization, secure Python implementation, debugging, and regression testing.

**Environment:** Offline Python simulation using synthetic user accounts and document records.

## 1. Objective

The objectives of this lab were to:

- Implement document-level authorization checks.
- Distinguish authentication status from authorization.
- Restrict document access to authorized users.
- Identify an authorization defect caused by a hardcoded administrator username.
- Correct the defect without weakening existing access controls.
- Verify the corrected authorization decisions through regression testing.

## 2. Test Environment

The simulated application contains four original user accounts and three documents.

### User Accounts

| Username | Active | Role |
|---|---|---|
| alice | True | user |
| bob | True | user |
| charlie | False | user |
| admin | True | admin |
| security_lead | True | admin |

The `security_lead` account was added during adversarial testing.

### Documents

| Document ID | Owner | Title |
|---|---|---|
| 101 | alice | Project Notes |
| 102 | bob | Financial Report |
| 103 | alice | Private Research |

## 3. Authorization Requirements

The `authorize_document()` function evaluates access using the following rules:

1. Unknown users are denied.
2. Inactive users are denied.
3. Requests for nonexistent documents return `NOT_FOUND`.
4. Active users may access documents they own.
5. Active administrators may access documents regardless of ownership.
6. Active ordinary users may not access documents owned by another user.

The function returns one of three authorization outcomes:

- `ALLOW`
- `DENY`
- `NOT_FOUND`

## 4. Security Finding

### Finding: Hardcoded Administrator Username in Authorization Logic

**Observation**

The original authorization function granted administrator privileges by comparing the supplied username to the literal string `"admin"`.

When a second legitimate administrator, `security_lead`, was introduced, the function incorrectly denied access to documents belonging to other users.

**Root Cause**

The authorization logic relied on a specific username rather than the account's assigned role.

The original condition included:

```python
username == "admin"
```

This incorrectly treated a username as evidence of administrator privileges.

**Security Impact**

The defect created two potential authorization problems:

- Legitimate administrators with different usernames could be denied access to documents they were authorized to view.
- An active account named `"admin"` with a non-administrator role could potentially receive elevated document access.

The second condition represents a potential authorization-bypass risk. It was identified through code analysis but was not separately demonstrated in the executed test cases.

**Remediation**

The authorization condition was modified to evaluate the user's trusted role:

```python
if (
    document["owner"] == username
    or user["role"] == "admin"
):
    return "ALLOW"
```

The function continues to deny unknown and inactive users before evaluating document ownership or administrator privileges.

This correction removes the hardcoded username dependency while preserving the original document-access restrictions.

## 5. Testing and Verification

The corrected authorization function was tested against the original five cases and the additional administrator scenario.

| Test | Scenario | Expected | Observed |
|---|---|---|---|
| 1 | Alice accesses her own document | ALLOW | ALLOW |
| 2 | Alice accesses Bob's document | DENY | DENY |
| 3 | Inactive Charlie accesses a document | DENY | DENY |
| 4 | Original administrator accesses Bob's document | ALLOW | ALLOW |
| 5 | Bob requests nonexistent document | NOT_FOUND | NOT_FOUND |
| 6 | security_lead accesses Bob's document | ALLOW | ALLOW |

**Result:** All six reported regression tests passed.

The results demonstrate that the corrected function satisfies the specified authorization rules for the tested synthetic accounts and documents.

They do not establish that every possible authorization-bypass scenario has been eliminated.

## 6. Security Principles Demonstrated

### Authentication vs. Authorization

Authentication establishes a caller's identity. Authorization determines whether that identity is permitted to access a particular resource.

### Object-Level Authorization

Applications must verify authorization for each requested object rather than assuming that a signed-in user may access any object identifier.

### Role-Based Access Control

Administrator privileges should be determined using trusted role information rather than hardcoded usernames.

### Deny-by-Default Behavior

Unknown users, inactive users, and unauthorized document requests must not receive access.

### Regression Testing

Security fixes should restore legitimate functionality while ensuring existing restrictions remain effective.

## 7. Limitations

This project is an educational Python implementation, not a production API authorization system.

The simulation does not include:

- Actual user authentication or verified session identities.
- JWT validation or OAuth/OIDC integration.
- A running HTTP API or database.
- Server-side enforcement against real client requests.
- A complete role-based or attribute-based access-control model.
- Persistent audit logs or security monitoring.
- Concurrency, database-level access controls, or production error handling.

The function assumes that usernames, roles, account status, and document ownership come from trusted server-side data.

In a production application, callers must not be allowed to select arbitrary identities or modify their own trusted authorization attributes.

## 8. Lessons Learned

This lab reinforced the importance of separating user identity from authorization privileges.

The original implementation worked for the initial administrator account but failed when another legitimate administrator was introduced. Testing with an additional authorized identity exposed the hardcoded-username assumption.

The correction demonstrated how to use trusted role information while preserving document ownership restrictions and inactive-account denial.

The exercise also reinforced Python control flow, dictionaries, Boolean expressions, function returns, and the importance of running regression tests after security changes.

## 9. Future Improvements

Potential extensions include:

- Automated unit tests using assertions.
- Additional negative tests for mismatched usernames and roles.
- Integration with a real API framework.
- Authentication using verified identity tokens.
- Centralized authorization enforcement.
- Structured authorization-decision logging.
- Integration into the AI Security Gateway's document-retrieval controls.

---

**Curriculum:** AI Security Engineer / Architect Training  
**Session:** Day 30  
**Focus:** API Security, Python Authorization, BOLA, and Secure Application Design  
**Status:** Offline authorization function completed and tested with synthetic data.
