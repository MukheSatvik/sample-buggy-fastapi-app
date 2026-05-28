from app.services.user_service import get_user


def test_get_user():

    result = get_user()

    assert result is not None
