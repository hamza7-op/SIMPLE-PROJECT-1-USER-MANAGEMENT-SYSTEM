from users_services import *
from data import users

# les inputs : username / role
username = input("Entrer un username : ").strip()
role = input("Entrer un role : ").strip()

print(users)

# appelle des fonctions :
print(add_user(username, role))
print(deactivate_user(username))
print(get_active_users())
print(can_login(username))
print(stats())

