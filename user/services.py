from .repositories import UserRepository

class UserService:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    def register(self, name: str, email: str, password: str) -> dict:
        if self.repo.get_by_email(email):
            return {"success": False, "message": "Email já cadastrado"}

        self.repo.create(name, email, password)
        return {"success": True, "message": "Usuário criado com sucesso"}

    def authenticate(self, email: str, password: str) -> dict:
        user = self.repo.get_by_email(email)
        if not user or not user.verify_password(password):
            return {"success": False, "message": "Email ou senha inválidos"}
        return {"success": True, "user": user}
