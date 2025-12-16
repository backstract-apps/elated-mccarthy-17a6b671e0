from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    parent_id = Column(Integer, primary_key=False )
    email = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Campaigns(Base):
    __tablename__ = 'campaigns'
    id = Column(Integer, primary_key=True, autoincrement=True )
    child_user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    funding_goal_usd = Column(Float, primary_key=False )
    current_raised_usd = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Donations(Base):
    __tablename__ = 'donations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    campaign_id = Column(Integer, primary_key=False )
    amount_usd = Column(Float, primary_key=False )
    platform_fee_usd = Column(Float, primary_key=False )
    transaction_id = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Updates(Base):
    __tablename__ = 'updates'
    id = Column(Integer, primary_key=True, autoincrement=True )
    campaign_id = Column(Integer, primary_key=False )
    child_user_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Rewards(Base):
    __tablename__ = 'rewards'
    id = Column(Integer, primary_key=True, autoincrement=True )
    campaign_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    minimum_donation_usd = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


