from app.models.user import User


def get_user():

    user = User(id=1, name="demo-user")

    return user.id