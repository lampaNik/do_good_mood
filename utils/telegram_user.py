def get_user_display_name(user) -> str:
    if user.username:
        return user.username
    if user.first_name:
        return user.first_name
    return "unknown_user"
