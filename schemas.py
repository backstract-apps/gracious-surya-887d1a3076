from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None


class ReadParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[float]=None


class ReadParkingSpots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[float]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    spot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    total_fee: Optional[float]=None


class ReadReservations(BaseModel):
    spot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    total_fee: Optional[float]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[Any]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Optional[Union[int, float]]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    hourly_rate: Optional[Any]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    spot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    total_fee: Optional[Any]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Union[int, float] = Field(...)
    spot_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    total_fee: Optional[Any]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Union[int, float] = Field(...)
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
