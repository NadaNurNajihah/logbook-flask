from src.Models.Users import Users

def get_len_user():
    users = Users()
    return len(users.getUsers())