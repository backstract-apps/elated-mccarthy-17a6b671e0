from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_rewards_id(db: Session, id: int):

    query = db.query(models.Rewards)
    query = query.filter(and_(models.Rewards.id == id))

    rewards_one = query.first()

    rewards_one = (
        (
            rewards_one.to_dict()
            if hasattr(rewards_one, "to_dict")
            else vars(rewards_one)
        )
        if rewards_one
        else rewards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_one": rewards_one},
    }
    return res


async def post_rewards(db: Session, raw_data: schemas.PostRewards):
    campaign_id: int = raw_data.campaign_id
    title: str = raw_data.title
    description: str = raw_data.description
    minimum_donation_usd: float = raw_data.minimum_donation_usd
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "campaign_id": campaign_id,
        "description": description,
        "created_at_dt": created_at_dt,
        "minimum_donation_usd": minimum_donation_usd,
    }
    new_rewards = models.Rewards(**record_to_be_added)
    db.add(new_rewards)
    db.commit()
    db.refresh(new_rewards)
    rewards_inserted_record = new_rewards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_inserted_record": rewards_inserted_record},
    }
    return res


async def get_donations(db: Session):

    query = db.query(models.Donations)

    donations_all = query.all()
    donations_all = (
        [new_data.to_dict() for new_data in donations_all]
        if donations_all
        else donations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donations_all": donations_all},
    }
    return res


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def get_updates(db: Session):

    query = db.query(models.Updates)

    updates_all = query.all()
    updates_all = (
        [new_data.to_dict() for new_data in updates_all] if updates_all else updates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"updates_all": updates_all},
    }
    return res


async def get_donations_id(db: Session, id: int):

    query = db.query(models.Donations)
    query = query.filter(and_(models.Donations.id == id))

    donations_one = query.first()

    donations_one = (
        (
            donations_one.to_dict()
            if hasattr(donations_one, "to_dict")
            else vars(donations_one)
        )
        if donations_one
        else donations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donations_one": donations_one},
    }
    return res


async def post_donations(db: Session, raw_data: schemas.PostDonations):
    campaign_id: int = raw_data.campaign_id
    amount_usd: float = raw_data.amount_usd
    platform_fee_usd: float = raw_data.platform_fee_usd
    transaction_id: str = raw_data.transaction_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount_usd": amount_usd,
        "campaign_id": campaign_id,
        "created_at_dt": created_at_dt,
        "transaction_id": transaction_id,
        "platform_fee_usd": platform_fee_usd,
    }
    new_donations = models.Donations(**record_to_be_added)
    db.add(new_donations)
    db.commit()
    db.refresh(new_donations)
    donations_inserted_record = new_donations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donations_inserted_record": donations_inserted_record},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    child_user_id: int = raw_data.child_user_id
    title: str = raw_data.title
    funding_goal_usd: float = raw_data.funding_goal_usd
    current_raised_usd: float = raw_data.current_raised_usd
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "child_user_id": child_user_id,
        "created_at_dt": created_at_dt,
        "funding_goal_usd": funding_goal_usd,
        "current_raised_usd": current_raised_usd,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def get_updates_id(db: Session, id: int):

    query = db.query(models.Updates)
    query = query.filter(and_(models.Updates.id == id))

    updates_one = query.first()

    updates_one = (
        (
            updates_one.to_dict()
            if hasattr(updates_one, "to_dict")
            else vars(updates_one)
        )
        if updates_one
        else updates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"updates_one": updates_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_rewards_id(db: Session, id: int):

    query = db.query(models.Rewards)
    query = query.filter(and_(models.Rewards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rewards_deleted = record_to_delete.to_dict()
    else:
        rewards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_deleted": rewards_deleted},
    }
    return res


async def get_rewards(db: Session):

    query = db.query(models.Rewards)

    rewards_all = query.all()
    rewards_all = (
        [new_data.to_dict() for new_data in rewards_all] if rewards_all else rewards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_all": rewards_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_updates(db: Session, raw_data: schemas.PostUpdates):
    campaign_id: int = raw_data.campaign_id
    child_user_id: int = raw_data.child_user_id
    content: str = raw_data.content
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "content": content,
        "campaign_id": campaign_id,
        "child_user_id": child_user_id,
        "created_at_dt": created_at_dt,
    }
    new_updates = models.Updates(**record_to_be_added)
    db.add(new_updates)
    db.commit()
    db.refresh(new_updates)
    updates_inserted_record = new_updates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"updates_inserted_record": updates_inserted_record},
    }
    return res


async def put_updates_id(db: Session, raw_data: schemas.PutUpdatesId):
    id: int = raw_data.id
    campaign_id: int = raw_data.campaign_id
    child_user_id: int = raw_data.child_user_id
    content: str = raw_data.content
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Updates)
    query = query.filter(and_(models.Updates.id == id))
    updates_edited_record = query.first()

    if updates_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "content": content,
            "campaign_id": campaign_id,
            "child_user_id": child_user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(updates_edited_record, key, value)

        db.commit()
        db.refresh(updates_edited_record)

        updates_edited_record = (
            updates_edited_record.to_dict()
            if hasattr(updates_edited_record, "to_dict")
            else vars(updates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"updates_edited_record": updates_edited_record},
    }
    return res


async def delete_updates_id(db: Session, id: int):

    query = db.query(models.Updates)
    query = query.filter(and_(models.Updates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        updates_deleted = record_to_delete.to_dict()
    else:
        updates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"updates_deleted": updates_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    parent_id: int = raw_data.parent_id
    email: str = raw_data.email
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "parent_id": parent_id,
            "is_verified": is_verified,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    child_user_id: int = raw_data.child_user_id
    title: str = raw_data.title
    funding_goal_usd: float = raw_data.funding_goal_usd
    current_raised_usd: float = raw_data.current_raised_usd
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "child_user_id": child_user_id,
            "created_at_dt": created_at_dt,
            "funding_goal_usd": funding_goal_usd,
            "current_raised_usd": current_raised_usd,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def delete_donations_id(db: Session, id: int):

    query = db.query(models.Donations)
    query = query.filter(and_(models.Donations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        donations_deleted = record_to_delete.to_dict()
    else:
        donations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donations_deleted": donations_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    parent_id: int = raw_data.parent_id
    email: str = raw_data.email
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "parent_id": parent_id,
        "is_verified": is_verified,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_rewards_id(db: Session, raw_data: schemas.PutRewardsId):
    id: int = raw_data.id
    campaign_id: int = raw_data.campaign_id
    title: str = raw_data.title
    description: str = raw_data.description
    minimum_donation_usd: float = raw_data.minimum_donation_usd
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Rewards)
    query = query.filter(and_(models.Rewards.id == id))
    rewards_edited_record = query.first()

    if rewards_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "campaign_id": campaign_id,
            "description": description,
            "created_at_dt": created_at_dt,
            "minimum_donation_usd": minimum_donation_usd,
        }.items():
            setattr(rewards_edited_record, key, value)

        db.commit()
        db.refresh(rewards_edited_record)

        rewards_edited_record = (
            rewards_edited_record.to_dict()
            if hasattr(rewards_edited_record, "to_dict")
            else vars(rewards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_edited_record": rewards_edited_record},
    }
    return res


async def put_donations_id(db: Session, raw_data: schemas.PutDonationsId):
    id: int = raw_data.id
    campaign_id: int = raw_data.campaign_id
    amount_usd: float = raw_data.amount_usd
    platform_fee_usd: float = raw_data.platform_fee_usd
    transaction_id: str = raw_data.transaction_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Donations)
    query = query.filter(and_(models.Donations.id == id))
    donations_edited_record = query.first()

    if donations_edited_record:
        for key, value in {
            "id": id,
            "amount_usd": amount_usd,
            "campaign_id": campaign_id,
            "created_at_dt": created_at_dt,
            "transaction_id": transaction_id,
            "platform_fee_usd": platform_fee_usd,
        }.items():
            setattr(donations_edited_record, key, value)

        db.commit()
        db.refresh(donations_edited_record)

        donations_edited_record = (
            donations_edited_record.to_dict()
            if hasattr(donations_edited_record, "to_dict")
            else vars(donations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"donations_edited_record": donations_edited_record},
    }
    return res
