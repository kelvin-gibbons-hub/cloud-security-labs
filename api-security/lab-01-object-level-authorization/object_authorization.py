users = {
    "alice": {"active": True, "role": "user"},
    "bob": {"active": True, "role": "user"},
    "charlie": {"active": False, "role": "user"},
    "admin": {"active": True, "role": "admin"}
}

documents = {
    101: {"owner": "alice", "title": "Project Notes"},
    102: {"owner": "bob", "title": "Financial Report"},
    103: {"owner": "alice", "title": "Private Research"}
}

users["security_lead"] = {
    "active": True,
    "role": "admin"
}

def authorize_document(users, documents, username, document_id):
    if username not in users:
        return "DENY"
    user = users.get(username)
    
    if not user["active"]:
        return "DENY" 
        
    if document_id not in documents:
        return "NOT_FOUND"

    document = documents.get(document_id)
	

    if document["owner"] == username or user["role"] == "admin":
        return "ALLOW"
    else:
        return "DENY"
    
print(authorize_document(users, documents, "alice", 101))
print(authorize_document(users, documents, "alice", 102))
print(authorize_document(users, documents, "charlie", 101))
print(authorize_document(users, documents, "admin", 102))
print(authorize_document(users, documents, "bob", 999))
print(authorize_document(users, documents, "security_lead", 102))
