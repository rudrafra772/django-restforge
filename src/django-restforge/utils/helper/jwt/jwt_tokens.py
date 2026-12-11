from rest_framework_simplejwt.tokens import AccessToken, RefreshToken


def get_user_access_and_refresh_token(user):
    token = RefreshToken.for_user(user)
    return {
        'refresh':str(token),
        'access':str(token.access_token),
    }
    
def get_user_access_token(user):
    token = AccessToken.for_user(user)
    return {
        'access':str(token),
    }
    