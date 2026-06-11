from ldap3 import Server, Connection, ALL

# 1. Define server information and credentials
server = Server('ldap://your-ldap-server.com', get_info=ALL)
# Bind/Authenticate as an administrator with write access
conn = Connection(server, user='cn=admin,dc=example,dc=com', password='admin_password', auto_bind=True)

# 2. Define the new user's Distinguished Name (DN)
user_dn = 'uid=jdoe,ou=people,dc=example,dc=com'

# 3. Define the mandatory object classes and attributes
user_attributes = {
    'objectClass': ['top', 'person', 'organizationalPerson', 'inetOrgPerson'],
    'cn': 'John Doe',
    'sn': 'Doe',
    'uid': 'jdoe',
    'mail': 'jdoe@example.com',
    'userPassword': 'SecurePassword123'
}

# 4. Add the user to the LDAP directory
success = conn.add(user_dn, attributes=user_attributes)

if success:
    print("User registered successfully.")
else:
    print(f"Failed to register user: {conn.result}")

# 5. Close the connection
conn.unbind()