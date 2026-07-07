from typing import List, Optional, TYPE_CHECKING
from datetime import date
from sqlalchemy import String, Date, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base, UUIDMixin, TimestampMixin

if TYPE_CHECKING:
    from app.models.appointment import Appointment
    from app.models.visit import Visit
    from app.models.uploaded_file import UploadedFile
    from app.models.notification import Notification
    from app.models.conversation_log import ConversationLog

class Patient(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "patients"

    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    phone_number: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    whatsapp_number: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    gender: Mapped[str] = mapped_column(String(50), nullable=False)
    date_of_birth: Mapped[date] = mapped_column(Date, nullable=False)
    blood_group: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    emergency_contact: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    allergies: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    chronic_conditions: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Relationships
    appointments: Mapped[List["Appointment"]] = relationship(back_populates="patient")
    visits: Mapped[List["Visit"]] = relationship(back_populates="patient")
    uploaded_files: Mapped[List["UploadedFile"]] = relationship(back_populates="patient")
    notifications: Mapped[List["Notification"]] = relationship(back_populates="patient")
    conversation_logs: Mapped[List["ConversationLog"]] = relationship(back_populates="patient")
