import uuid
from typing import Optional, TYPE_CHECKING
from datetime import datetime
from sqlalchemy import String, Text, ForeignKey, Enum as SQLEnum, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base, UUIDMixin, TimestampMixin
from app.models.enums import MessageType

if TYPE_CHECKING:
    from app.models.patient import Patient

class ConversationLog(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "conversation_logs"

    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("patients.id"), nullable=False)
    sender: Mapped[str] = mapped_column(String(50), nullable=False) # e.g., 'user', 'bot'
    message: Mapped[Text] = mapped_column(Text, nullable=False)
    message_type: Mapped[MessageType] = mapped_column(SQLEnum(MessageType), default=MessageType.TEXT, nullable=False)
    intent: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    # Relationships
    patient: Mapped["Patient"] = relationship(back_populates="conversation_logs")
