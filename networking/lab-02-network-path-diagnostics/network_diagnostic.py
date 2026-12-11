network = {
    "source": "10.20.1.10",
    "destination": "10.20.2.20",
    "port": 5432,
    "route_exists": True,
    "app_sg_outbound": True,
    "db_sg_inbound": False,
    "app_nacl_outbound": True,
    "db_nacl_inbound": True,
    "db_nacl_outbound_return": True,
    "app_nacl_inbound_return": True
}



def diagnose_path(network):
    failures = []

    checks = [
    "route_exists",
    "app_sg_outbound",
    "db_sg_inbound",
    "app_nacl_outbound",
    "db_nacl_inbound",
    "db_nacl_outbound_return",
    "app_nacl_inbound_return"
    ]
    
    for item in checks:

        if not network[item]:
            failures.append(item)
    return failures

# Test 1 — Original failure
print("Test 1:", diagnose_path(network))

# Test 2 — Multiple failed controls
test2 = network.copy()
test2["route_exists"] = False
test2["app_sg_outbound"] = False
print("Test 2:", diagnose_path(test2))

# Test 3 — No failed controls
test3 = network.copy()
test3["db_sg_inbound"] = True
print("Test 3:", diagnose_path(test3))

broken_network = network.copy()

broken_network["route_exists"] = False
broken_network["db_sg_inbound"] = True
broken_network["db_nacl_outbound_return"] = False
broken_network["app_nacl_inbound_return"] = False

print("Detected failures:", diagnose_path(broken_network))

repaired_network = broken_network.copy()

repaired_network["route_exists"] = True
repaired_network["db_nacl_outbound_return"] = True
repaired_network["app_nacl_inbound_return"] = True

print("Detected failures:", diagnose_path(repaired_network))
