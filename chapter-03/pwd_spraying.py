# Lista över användare och deras lösenord
user_credentials = {"user1": "Welcome123", "user2": "qwerty!", "user3": "Password2025"}


# Lista med lösenord som ska testas
password_list = ["123456", "password", "Welcome123", "letmein", "Password2025"]
# Börja härfor
for user in user_credentials:
    for password in password_list:
        if password == user_credentials[user]:
            print(f"{user}: {password} -> success")
        else:
            print(f"{user}: {password} -> failed")

