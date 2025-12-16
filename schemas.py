from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    parent_id: Optional[int]=None
    email: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    parent_id: Optional[int]=None
    email: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    child_user_id: Optional[int]=None
    title: Optional[str]=None
    funding_goal_usd: Optional[float]=None
    current_raised_usd: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCampaigns(BaseModel):
    child_user_id: Optional[int]=None
    title: Optional[str]=None
    funding_goal_usd: Optional[float]=None
    current_raised_usd: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Donations(BaseModel):
    campaign_id: Optional[int]=None
    amount_usd: Optional[float]=None
    platform_fee_usd: Optional[float]=None
    transaction_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDonations(BaseModel):
    campaign_id: Optional[int]=None
    amount_usd: Optional[float]=None
    platform_fee_usd: Optional[float]=None
    transaction_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Updates(BaseModel):
    campaign_id: Optional[int]=None
    child_user_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUpdates(BaseModel):
    campaign_id: Optional[int]=None
    child_user_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Rewards(BaseModel):
    campaign_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    minimum_donation_usd: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadRewards(BaseModel):
    campaign_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    minimum_donation_usd: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRewards(BaseModel):
    campaign_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    minimum_donation_usd: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDonations(BaseModel):
    campaign_id: Optional[int]=None
    amount_usd: Optional[Any]=None
    platform_fee_usd: Optional[Any]=None
    transaction_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    child_user_id: Optional[int]=None
    title: Optional[str]=None
    funding_goal_usd: Optional[Any]=None
    current_raised_usd: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUpdates(BaseModel):
    campaign_id: Optional[int]=None
    child_user_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUpdatesId(BaseModel):
    id: int = Field(...)
    campaign_id: Optional[int]=None
    child_user_id: Optional[int]=None
    content: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    parent_id: Optional[int]=None
    email: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: int = Field(...)
    child_user_id: Optional[int]=None
    title: Optional[str]=None
    funding_goal_usd: Optional[Any]=None
    current_raised_usd: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    parent_id: Optional[int]=None
    email: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRewardsId(BaseModel):
    id: int = Field(...)
    campaign_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    minimum_donation_usd: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDonationsId(BaseModel):
    id: int = Field(...)
    campaign_id: Optional[int]=None
    amount_usd: Optional[Any]=None
    platform_fee_usd: Optional[Any]=None
    transaction_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRewardsIdQueryParams(BaseModel):
    """Query parameter validation for get_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDonationsIdQueryParams(BaseModel):
    """Query parameter validation for get_donations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for get_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUpdatesIdQueryParams(BaseModel):
    """Query parameter validation for get_updates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRewardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUpdatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_updates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for delete_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDonationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_donations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
