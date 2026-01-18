# Simple authentication + role-based access control demo

# Hardcoded users with roles
users = {
    "alice": "admin",
    "bob": "user"
}

def admin_action():
    print("Admin action: Viewing system settings.")

def user_action():
    print("User action: Viewing personal dashboard.")

def login(username):
    if username in users:
        role = users[username]
        print(f"Logged in as {username} ({role})")

        # Authorization based on role
        if role == "admin":
            admin_action()
        elif role == "user":
            user_action()
    else:
        print("Access denied: Unknown user")

# Simulate login
login("alice")
login("bob")
