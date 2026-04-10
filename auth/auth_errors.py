from werkzeug.exceptions import Unauthorized, Conflict, NotFound


class InvalidCredentialsError(Unauthorized):

    def __init__(self):
        super().__init__(description="Email ou mot de passe incorrect")


class EmailAlreadyExistsError(Conflict):
    def __init__(self):
        super().__init__(description="Un utilisateur avec cet email existe déjà")


class TokenMissingError(Unauthorized):
    def __init__(self):
        super().__init__(description="Token manquant")


class TokenExpiredError(Unauthorized):
    def __init__(self):
        super().__init__(description="Token expiré")


class TokenInvalidError(Unauthorized):
    def __init__(self):
        super().__init__(description="Token invalide")


class UserNotFoundError(NotFound):
    def __init__(self):
        super().__init__(description="Utilisateur non trouvé")
