# import de list users from data.py :
from data import users

# fonction qui permet d'ajouter un user :
def add_user(username, role):
    if not username or not role:
        return False

    for user in users:
        if user["username"] == username:
            return False

    users.append({
        "username": username,
        "role": role,
        "active": True
    })

    return True

# fonction qui déactive un user :
def deactivate_user(username):
    if not username:
        return None

    for user in users:
        if user["username"] == username:
            if user["active"] is False:
                return False  # déjà désactivé
            user["active"] = False
            return True

    return None

# avoir une liste des utilisateurs active :
def get_active_users ():
    return [user for user in users if user['active'] is True]

# verifier si l'utilisateur peur faire le login :
def can_login (username):
    if not username :
        return None

    for user in users :
        if user['username'] == username :
            if user in get_active_users() :
                return True

    return False

# return les stats des utilisateurs :
def stats ():
    return {
        'count' : len(users),
        'count_actives' : len(get_active_users()),
        'count_deactives' : len(users) - len(get_active_users()),
    }