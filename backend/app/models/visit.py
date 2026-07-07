import uuid
from typing import List, Optional, TYPE_CHECKING
from datetime import datetime
from sqlalchemy import String, Text, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base, UUIDMixin, TimestampMixin

if TYPE_CHECKING:
    from app.models.patient import Patient
    from app.models.doctor import Doctor
    from app.models.appointment import Appointment
    from app.models.prescription import Prescription
    from app.models.uploaded_file import UploadedFile

class Visit(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "visits"

    appointment_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("appointments.id"), nullable=False)
    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("patients.id"), nullable=False)
    doctor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("doctors.id"), nullable=False)
    chief_complaint: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    diagnosis: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    clinical_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    follow_up_date: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    visit_status: Mapped[str] = mapped_column(String(50), nullable=False)

    # Relationships
    appointment: Mapped["Appointment"] = relationship(back_populates="visit")
    patient: Mapped["Patient"] = relationship(back_populates="visits")
    doctor: Mapped["Doctor"] = relationship(back_populates="visits")
    prescriptions: Mapped[List["Prescription"]] = relationship(back_populates="visit")
    uploaded_files: Mapped[List["UploadedFile"]] = relationship(back_populates="visit")
