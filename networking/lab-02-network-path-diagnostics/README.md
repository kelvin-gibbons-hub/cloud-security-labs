# Day 29 — AWS Network Path Diagnostics

## 1. Project Overview

This project implements a Python-based network-path diagnostic tool designed to identify potential connectivity failures between an application and a PostgreSQL database in a simulated AWS environment.

The lab focuses on AWS routing, security groups, network access control lists (NACLs), and the importance of allowing legitimate network communication while preserving least-privilege security controls.

**Environment:** Offline Python simulation using synthetic AWS network configurations.

**Important:** This tool does not connect to AWS, inspect actual network resources, or perform live connectivity tests.

## 2. Objective

The objectives of this lab were to:

- Identify failed network connectivity controls.
- Diagnose multiple simultaneous configuration failures.
- Distinguish forward-path problems from return-traffic problems.
- Apply least-privilege principles when designing remediations.
- Validate configuration changes through repeatable diagnostic checks.

## 3. Network Architecture

The simulated environment contains:

| Component | Configuration |
|---|---|
| VPC | `10.20.0.0/16` |
| Application | `10.20.1.10` |
| Application subnet | `10.20.1.0/24` |
| Database | `10.20.2.20` |
| Database subnet | `10.20.2.0/24` |
| Database service | PostgreSQL |
| Destination port | TCP 5432 |

Network connectivity depends on the relevant route, application and database security-group rules, and subnet NACL rules permitting both request and response traffic.

## 4. Implementation

The Python function `diagnose_path(network)` examines seven predefined Boolean control checks:

- `route_exists`
- `app_sg_outbound`
- `db_sg_inbound`
- `app_nacl_outbound`
- `db_nacl_inbound`
- `db_nacl_outbound_return`
- `app_nacl_inbound_return`

The function iterates through these controls, appends the name of each failing check to a list, and returns the list.

An empty list indicates that every modeled control passed. It does not establish that a real database connection is successful.

## 5. Testing and Results

### Initial configuration

The original configuration contained a failed database security-group inbound check.

**Observed output:**

```text
['db_sg_inbound']
```

The diagnostic correctly identified the failing control.

### Multiple-failure detection

A second test introduced additional failed controls.

**Observed output:**

```text
['route_exists', 'app_sg_outbound', 'db_sg_inbound']
```

The function identified all three failed checks rather than stopping at the first failure.

### Successful configuration

After changing the original failed control to a passing state, the diagnostic returned:

```text
[]
```

### Adversarial configuration

A separate configuration introduced three failures:

```text
[
    'route_exists',
    'db_nacl_outbound_return',
    'app_nacl_inbound_return'
]
```

The failures included one forward-path routing check and two return-traffic NACL checks.

A corrected copy of the broken configuration was evaluated, and the diagnostic returned:

```text
[]
```

**Result:** All seven modeled network controls passed after the simulated remediation.

## 6. Security Finding

### Finding: Application-to-Database Connectivity Failure

**Observation**

A simulated application-to-database connection on TCP port 5432 failed multiple network-path checks.

**Root Cause**

The diagnostic identified three failed controls:

1. `route_exists` — The modeled route check failed.
2. `db_nacl_outbound_return` — The database subnet's outbound return-traffic check failed.
3. `app_nacl_inbound_return` — The application subnet's inbound return-traffic check failed.

These findings indicate potential routing and stateless network-filtering problems.

**Operational Impact**

If equivalent conditions existed in a live AWS environment, the application could experience failed database connections, service errors, or application downtime.

**Recommended Remediation**

Verify the intended internal VPC routing between the application and database subnets.

Review the database subnet's outbound NACL rules and the application subnet's inbound NACL rules to ensure that legitimate response traffic is permitted on the appropriate client ephemeral ports.

Restrict rules to the necessary source and destination CIDR ranges and required ports. Avoid broadly allowing all traffic merely to restore connectivity.

**Verification**

The corrected synthetic configuration was tested using `diagnose_path()` and returned an empty failure list.

In a real AWS environment, additional verification would require reviewing deployed route tables, security-group rules, NACL rules and rule ordering, and performing controlled application-to-database connectivity tests.

**Status:** Simulated configuration corrected; live AWS connectivity not tested.

## 7. Security Principles Demonstrated

**Least Privilege**

Network access should be limited to the minimum necessary traffic, ports, and sources. Troubleshooting should not automatically result in broad network access.

**Stateful Security Groups**

Security groups track permitted connections and generally allow corresponding return traffic automatically.

**Stateless Network ACLs**

Network ACLs evaluate traffic in each direction separately. Both outgoing requests and returning responses must satisfy the relevant rules.

**Multiple Failure Conditions**

A network connection can fail because of several simultaneous configuration problems. Correcting only one control may not restore connectivity.

**Evidence-Based Verification**

A passing synthetic diagnostic confirms only that the modeled checks succeeded. It does not prove that a real application can establish a database connection.

## 8. Limitations

This project uses predefined Boolean values rather than actual AWS configuration data.

The diagnostic does not:

- Retrieve AWS VPC, route-table, security-group, or NACL configurations.
- Calculate actual CIDR membership or route selection.
- Evaluate security-group rules or ordered NACL rules.
- Determine actual ephemeral-port requirements.
- Verify DNS resolution, database listener configuration, or application credentials.
- Establish TCP connections or inspect real network packets.
- Account for every possible AWS network control or connectivity failure.

The tool is intended for educational network troubleshooting and Python automation practice.

## 9. Lessons Learned

This lab reinforced the importance of systematically inspecting network controls rather than assuming every connectivity failure originates from a security group.

It also strengthened Python skills involving dictionaries, loops, lists, functions, and returning reusable diagnostic results.

An important debugging lesson was distinguishing the original configuration from the intentionally broken test configuration. A successful result does not prove a repair unless the intended failing configuration was actually tested.

Another important concept was understanding the direction of network traffic. For application-to-database connections, response traffic travels from the database subnet back to the application subnet, and stateless NACLs must permit the necessary return traffic.

## 10. Future Improvements

Potential enhancements include:

- Automated assertions for expected diagnostic results.
- Input validation for missing or incorrectly typed control values.
- More detailed diagnostic output describing each failed control.
- Integration with AWS APIs for inspecting actual networking configurations.
- CIDR, port-range, routing, and NACL rule evaluation.
- Integration with AWS VPC Reachability Analyzer for deeper connectivity investigations.

These improvements would require additional implementation and validation.

---

**Training:** AI Security Engineer / Architect Curriculum  
**Session:** Day 29  
**Primary Focus:** AWS Networking, Python Security Automation, Troubleshooting, and Technical Reporting  
**Project Status:** Offline diagnostic implemented and tested using synthetic configurations.
