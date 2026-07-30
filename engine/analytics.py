class AnalyticsEngine:
    @staticmethod
    def get_stats(user_id: int, db_session):
        from database.models import Conversation, Message
        conv_count = db_session.query(Conversation).filter(Conversation.user_id == user_id).count()
        return {
            "user_id": user_id,
            "total_conversations": conv_count,
            "status": "operational"
        }
