from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import date, time


class Address(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  city: str | None=Field(default=None)
  state: str | None=Field(default=None)
  country: str | None=Field(default=None)
  pincode: int | None=Field(default=None)
  latitude: float | None=Field(default=None)
  longitude: float | None=Field(default=None)


class Gym(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None=Relationship()


class Member(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  type: int | None=Field(default=None)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None=Relationship()


class Membership(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  duration: str | None=Field(default=None)
  fees: int | None=Field(default=None)


class Trainer(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone: str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None=Relationship()


class Salary(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  trainer_id: int | None=Field(default=None, foreign_key="trainer.id")
  trainer: Trainer | None=Relationship()


class Equipment(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  type: str | None=Field(default=None)
  purchase_date: date | None=Field(default=None)
  quantity: int | None=Field(default=None)
  status: str | None=Field(default=None)


class Attendence(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  member_id: int | None=Field(default=None, foreign_key="member.id")
  member: Member | None=Relationship()
  date: date | None=Field(default=None)
  coming_time: time | None=Field(default=None)
  going_time: time | None=Field(default=None)


class Personal_Training(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  member_id: int | None=Field(default=None, foreign_key="member.id")
  member: Member | None=Relationship()
  trainer_id: int | None=Field(default=None, foreign_key="trainer.id")
  trainer: Trainer | None=Relationship()
  start_date: date | None=Field(default=None)
  end_date: date | None=Field(default=None)
  status: int | None=Field(default=None)


class Payment(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  member_id: int | None=Field(default=None, foreign_key="member.id")
  member: Member | None=Relationship()
  membership_id: int | None=Field(default=None, foreign_key="membership.id")
  membership: Membership | None=Relationship()
  refrence_id: int | None=Field(default=None)
  amount: int | None=Field(default=None)
  date: date | None=Field(default=None)
  method: str | None=Field(default=None)
  status: str | None=Field(default=None)