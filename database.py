from models import User
class Database:
    def __init__(self):
        self.__users = {}
 
    def register(self, username: str, pin: str) -> bool:
        """Register a new user. Returns False if username already exists."""
        if username in self.__users:
            return False
        self.__users[username] = User(username, pin, initial_balance=0.0)
        return True
 
    def login(self, username: str, pin: str):
        """Return User object if credentials are correct, else None."""
        user = self.__users.get(username)
        if user and user.verify_pin(pin):
            return user
        return None
 
    def get_user(self, username: str):
        """Find a user by username (for transfers)."""
        return self.__users.get(username)
 
    def user_exists(self, username: str) -> bool:
        return username in self.__users