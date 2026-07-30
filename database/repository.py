from sqlalchemy.orm import Session
from database.models import User, Conversation, Message, UserMemory
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Repository:
    @staticmethod
    def get_user_by_username(db: Session, username: str):
        return db.query(User).filter(User.username == username).first()

    @staticmethod
    def create_user(db: Session, username: str, email: str, password: str):
        hashed_password = pwd_context.hash(password)
        db_user = User(username=username, email=email, hashed_password=hashed_password)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def create_conversation(db: Session, user_id: int, title: str = "New Chat"):
        db_conv = Conversation(user_id=user_id, title=title)
        db.add(db_conv)
        db.commit()
        db.refresh(db_conv)
        return db_conv

    @staticmethod
    def add_message(db: Session, conversation_id: int, role: str, content: str):
        db_msg = Message(conversation_id=conversation_id, role=role, content=content)
        db.add(db_msg)
        db.commit()
        db.refresh(db_msg)
        return db_msg

    @staticmethod
    def set_memory(db: Session, user_id: int, key: str, value: str):
        memory = db.query(UserMemory).filter(UserMemory.user_id == user_id, UserMemory.key == key).first()
        if memory:
            memory.value = value
        else:
            memory = UserMemory(user_id=user_id, key=key, value=value)
            db.add(memory)
        db.commit()
        return memory

    @staticmethod
    def get_memories(db: Session, user_id: int):
        return db.query(UserMemory).filter(UserMemory.user_id == user_id).all()
