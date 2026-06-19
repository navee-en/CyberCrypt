from master_auth import setup_master_password

password = input(
    "Create Master Password: "
)

setup_master_password(password)

print(
    "Master Password Created Successfully."
)