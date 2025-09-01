from sqlalchemy import (
    Column, Integer, String, Date, Enum, Boolean, TIMESTAMP, TEXT,
    ForeignKey, CheckConstraint, UniqueConstraint, func
)
from sqlalchemy.orm import relationship, backref

from .database import Base


class Employee(Base):
    __tablename__ = 'employees'
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    department = Column(String(100), nullable=False, index=True)
    manager_id = Column(Integer, ForeignKey('employees.id'))
    hire_date = Column(Date, nullable=False)
    role = Column(String(100))
    is_deleted = Column(Boolean, default=False)

    reports = relationship(
        'Employee', backref=backref('manager', remote_side=[id]))


class ReviewCycle(Base):
    __tablename__ = 'review_cycles'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(Enum('active', 'closed'), nullable=False)


class Review(Base):
    __tablename__ = 'reviews'
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    reviewer_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    cycle_id = Column(Integer, ForeignKey('review_cycles.id'), nullable=False)
    review_type = Column(Enum('self', 'manager', 'peer'), nullable=False)
    status = Column(Enum('draft', 'submitted'),
                    nullable=False, default='draft')
    submitted_date = Column(TIMESTAMP, nullable=True)

    employee = relationship('Employee', foreign_keys=[employee_id])
    reviewer = relationship('Employee', foreign_keys=[reviewer_id])
    cycle = relationship('ReviewCycle')
    scores = relationship('Score', back_populates='review',
                          cascade="all, delete-orphan")

    __table_args__ = (UniqueConstraint(
        'employee_id', 'reviewer_id', 'cycle_id', 'review_type', name='uq_review'),)


class Score(Base):
    __tablename__ = 'scores'
    id = Column(Integer, primary_key=True)
    review_id = Column(Integer, ForeignKey('reviews.id'), nullable=False)
    criteria = Column(Enum('technical', 'communication',
                      'leadership', 'goals'), nullable=False)
    score = Column(Integer, nullable=False)
    comments = Column(TEXT)

    review = relationship('Review', back_populates='scores')
    __table_args__ = (CheckConstraint(
        'score BETWEEN 1 AND 10', name='check_score_range'),)


class Goal(Base):
    __tablename__ = 'goals'
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    cycle_id = Column(Integer, ForeignKey('review_cycles.id'), nullable=False)
    description = Column(TEXT, nullable=False)
    target_date = Column(Date)
    status = Column(Enum('not_started', 'in_progress', 'completed'),
                    nullable=False, default='not_started')
    progress = Column(Integer, default=0)

    __table_args__ = (CheckConstraint(
        'progress BETWEEN 0 AND 100', name='check_progress_range'),)


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    username = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum('employee', 'manager', 'hr'), nullable=False)


class ScoreAuditLog(Base):
    __tablename__ = 'score_audit_log'
    id = Column(Integer, primary_key=True)
    score_id = Column(Integer, ForeignKey('scores.id'), nullable=False)
    old_score = Column(Integer)
    new_score = Column(Integer)
    changed_by_user_id = Column(
        Integer, ForeignKey('users.id'), nullable=False)
    change_timestamp = Column(TIMESTAMP, server_default=func.now())
