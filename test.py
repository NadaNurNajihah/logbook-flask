from src.Models.Users import Users
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()
users = Users()

response = users.getUserByEmail("kafitra@gmail.com")

print(response[0]['id'])