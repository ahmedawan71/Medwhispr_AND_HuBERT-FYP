from datetime import date, datetime

from sqlalchemy import CheckConstraint, ForeignKey, Index, Integer, UniqueConstraint, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import expression
import sqlalchemy.dialects.postgresql as pg


class Base(DeclarativeBase):
    pass


# class RoleModel(Base):
#     __tablename__ = "role"
#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
#     name: Mapped[str] = mapped_column(
#         pg.VARCHAR(50), nullable=False, unique=True)
#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#     )
#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )
#     __table_args__ = (
#         {"schema": "public"}
#     )


# class UserRoleLinkModel(Base):
#     __tablename__ = "user_role_link"

#     user_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="CASCADE"),
#         primary_key=True,
#     )

#     role_id: Mapped[int] = mapped_column(
#         ForeignKey("public.role.id", ondelete="CASCADE"),
#         primary_key=True,
#     )

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )

#     __table_args__ = (
#         {"schema": "public"}
#     )


# class UserModel(Base):
#     __tablename__ = "user"
#     __table_args__ = (
#         Index("ix_user_email_is_active", "email", "is_active"),
#         {"schema": "public"}
#     )

#     id: Mapped[int] = mapped_column(
#         primary_key=True, autoincrement=True
#     )
#     email: Mapped[str] = mapped_column(
#         pg.VARCHAR(255), unique=True, index=True
#     )
#     full_name: Mapped[str] = mapped_column(pg.VARCHAR(255))
#     is_active: Mapped[bool] = mapped_column(
#         pg.BOOLEAN, server_default=expression.true()
#     )
#     # profile_pic_url: Mapped[Optional[str]] = mapped_column(
#     #     pg.VARCHAR(512),
#     #     nullable=True,
#     # )
#     password_hash: Mapped[str] = mapped_column(pg.TEXT)
#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )
#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )


# class AmbassadorProfileModel(Base):
#     __tablename__ = "ambassador_profile"

#     user_id: Mapped[int] = mapped_column(ForeignKey(
#         "public.user.id", ondelete="CASCADE"), primary_key=True)

#     college_id: Mapped[int] = mapped_column(ForeignKey(
#         "public.college.id", ondelete="RESTRICT"), nullable=True)

#     district_id: Mapped[int] = mapped_column(ForeignKey(
#         "public.district.id", ondelete="RESTRICT"), nullable=True)

#     contact_no: Mapped[int] = mapped_column(pg.BIGINT, nullable=True)

#     gender: Mapped[str] = mapped_column(
#         pg.VARCHAR(5), nullable=False)  # Male/Female

#     cnic_no: Mapped[int] = mapped_column(pg.BIGINT, nullable=True)

#     cnic_front_url: Mapped[str] = mapped_column(pg.VARCHAR(255), nullable=True)

#     cnic_back_url: Mapped[str] = mapped_column(pg.VARCHAR(255), nullable=True)

#     educational_status: Mapped[str] = mapped_column(
#         pg.VARCHAR(100), nullable=False)

#     contract_url: Mapped[str] = mapped_column(pg.VARCHAR(512), nullable=True)
#     accepted_contract_url: Mapped[str] = mapped_column(
#         pg.VARCHAR(512), nullable=True)
#     accepted_contract_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), nullable=True
#     )

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )

#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now()
#     )

#     __table_args__ = (
#         {"schema": "public"}
#     )


# class ProvinceModel(Base):
#     __tablename__ = "province"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     name: Mapped[str] = mapped_column(
#         pg.VARCHAR(100), nullable=False, unique=True)

#     abbreviation: Mapped[str] = mapped_column(pg.VARCHAR(20), nullable=True)

#     is_active: Mapped[bool] = mapped_column(pg.BOOLEAN, default=True)

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )
#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     __table_args__ = (
#         Index("ix_province_name", "name"),
#         {"schema": "public"}
#     )


# class DistrictModel(Base):
#     __tablename__ = "district"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     name: Mapped[str] = mapped_column(pg.VARCHAR(100), nullable=False)

#     abbreviation: Mapped[str] = mapped_column(pg.VARCHAR(20), nullable=True)

#     province_id: Mapped[str] = mapped_column(
#         ForeignKey("public.province.id", ondelete="RESTRICT"),
#         nullable=False
#     )

#     is_major_district: Mapped[bool] = mapped_column(pg.BOOLEAN, default=False)

#     is_active: Mapped[bool] = mapped_column(pg.BOOLEAN, default=True)

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )

#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     __table_args__ = (
#         Index("ix_district_name_province", "name", "province_id"),
#         UniqueConstraint("name", "province_id", name="uq_district_province"),
#         {"schema": "public"}
#     )


# class CollegeModel(Base):
#     __tablename__ = "college"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     name: Mapped[str] = mapped_column(pg.VARCHAR(255), nullable=False)

#     abbreviation: Mapped[str] = mapped_column(pg.VARCHAR(20), nullable=True)

#     district_id: Mapped[int] = mapped_column(ForeignKey(
#         "public.district.id", ondelete="RESTRICT"), nullable=False)

#     province_id: Mapped[int] = mapped_column(ForeignKey(
#         "public.province.id", ondelete="RESTRICT"), nullable=False)

#     logo_url: Mapped[str] = mapped_column(pg.VARCHAR(255), nullable=True)

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )

#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     __table_args__ = (
#         Index("ix_college_district_state", "district_id", "province_id"),
#         {"schema": "public"}
#     )


# ######################### AMBASSADORS MODELS BELOW #########################

# class AmbassadorApplicationModel(Base):
#     __tablename__ = "application"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     ambassador_id: Mapped[int] = mapped_column(ForeignKey(
#         "public.user.id",
#         ondelete="CASCADE"),
#         nullable=False)

#     application_status: Mapped[str] = mapped_column(
#         pg.VARCHAR(50), nullable=False)
#     form_data: Mapped[dict] = mapped_column(pg.JSON, nullable=False)

#     admin_id: Mapped[int] = mapped_column(
#         ForeignKey(
#             "public.user.id",
#             ondelete="SET NULL"),
#         nullable=False)

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )
#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     rejection_reason: Mapped[str] = mapped_column(pg.TEXT, nullable=True)
#     rejected_by_id: Mapped[int] = mapped_column(
#         ForeignKey(
#             "public.user.id",
#             ondelete="SET NULL"),
#         nullable=True)

#     rejected_at: Mapped[date] = mapped_column(pg.DATE, nullable=True)
#     accepted_by_id: Mapped[int] = mapped_column(
#         ForeignKey(
#             "public.user.id",
#             ondelete="SET NULL"),
#         nullable=True)

#     accepted_at: Mapped[date] = mapped_column(pg.DATE, nullable=True)
#     reapply_after: Mapped[date] = mapped_column(pg.DATE, nullable=True)
#     improvement_suggestions: Mapped[str] = mapped_column(
#         pg.TEXT, nullable=True)

#     __table_args__ = (
#         Index("ix_user_status_ambassador",
#               "ambassador_id", "application_status"),
#         # CheckConstraint("ambassador_id != director_id", name="ck_user_director_not_same"),
#         CheckConstraint("ambassador_id !=admin_id",
#                         name="ck_user_admin_not_same"),
#         CheckConstraint("rejected_by_id IS NULL OR rejected_by_id != ambassador_id",
#                         name="ck_rejected_by_not_user"),
#         {"schema": "public"}
#     )


# class PromoCodeModel(Base):

#     __tablename__ = "promo_code"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     code: Mapped[str] = mapped_column(
#         pg.VARCHAR(25), nullable=False, unique=True)

#     ambassador_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id",
#                    ondelete="CASCADE"),
#         nullable=False)

#     promocode_status: Mapped[str] = mapped_column(
#         pg.VARCHAR(50), nullable=False)
    
#     code_type: Mapped[str] = mapped_column(
#         pg.VARCHAR(50), nullable=True)

#     discount_ratio: Mapped[float] = mapped_column(pg.FLOAT, nullable=True)

#     commission_ratio: Mapped[float] = mapped_column(pg.FLOAT, nullable=True)

#     activation_checklist: Mapped[dict] = mapped_column(pg.JSON, nullable=True)

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )
#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     activated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         nullable=True
#     )
#     activated_by_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="SET NULL"),
#         nullable=True
#     )
#     deactivated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         nullable=True
#     )
#     deactivated_by_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="SET NULL"),
#         nullable=True
#     )
#     activation_category: Mapped[str] = mapped_column(
#         pg.VARCHAR(50), nullable=False)

#     __table_args__ = (
#         {"schema": "public"}
#     )


# class ActivationRequestModel(Base):
#     __tablename__ = "activation_request"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     promocode_id: Mapped[int] = mapped_column(
#         ForeignKey("public.promo_code.id", ondelete="CASCADE"), nullable=False, index=True)

#     request_status: Mapped[str] = mapped_column(
#         pg.VARCHAR(25),
#         nullable=False
#     )

#     evidence: Mapped[dict] = mapped_column(
#         pg.JSON, nullable=True
#     )

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )
#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     rejected_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         nullable=True
#     )
#     rejected_by_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="SET NULL"),
#         nullable=True

#     )

#     accepted_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         nullable=True
#     )
#     accepted_by_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="SET NULL"),
#         nullable=True

#     )

#     rejection_reason: Mapped[str] = mapped_column(
#         pg.TEXT,
#         nullable=True
#     )
#     activation_improvement: Mapped[str] = mapped_column(pg.TEXT, nullable=True)
#     request_after: Mapped[date] = mapped_column(pg.DATE, nullable=True)

#     __table_args__ = (

#         {"schema": "public"}
#     )


# class AmbassadorLogsModel(Base):

#     __tablename__ = "ambassador_log"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     activity: Mapped[str] = mapped_column(pg.TEXT, nullable=True)

#     status: Mapped[str] = mapped_column(pg.VARCHAR(50), nullable=True)

#     performed_by: Mapped[int] = mapped_column(ForeignKey(
#         "public.user.id", ondelete="CASCADE"), nullable=False)

#     __table_args__ = (
#         {"schema": "public"}
#     )


# class MdcatAcademySales(Base):
#     __tablename__ = "mdcat_academy_sales"

#     id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

#     user_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="NO ACTION"), nullable=False, index=True)

#     landing_page_url: Mapped[str] = mapped_column(
#         pg.VARCHAR(500), nullable=True)

#     customer_name: Mapped[str] = mapped_column(pg.VARCHAR(100), nullable=True)

#     customer_email: Mapped[str] = mapped_column(pg.VARCHAR(100), nullable=True)

#     package_bought: Mapped[str] = mapped_column(pg.VARCHAR(16), nullable=True)

#     purchase_type: Mapped[str] = mapped_column(pg.VARCHAR(16), nullable=True)

#     special_discount_ratio: Mapped[float] = mapped_column(
#         pg.FLOAT, nullable=True)

#     actual_fee: Mapped[int] = mapped_column(Integer, nullable=True)

#     paid_fee: Mapped[int] = mapped_column(Integer, nullable=True)

#     promo_discount_ratio: Mapped[float] = mapped_column(
#         pg.FLOAT, nullable=True)

#     promo_code: Mapped[str] = mapped_column(
#         pg.VARCHAR(20), nullable=False, index=True)

#     item_id: Mapped[int] = mapped_column(Integer, nullable=True)

#     item_name: Mapped[str] = mapped_column(pg.VARCHAR(255), nullable=True)

#     item_type: Mapped[str] = mapped_column(pg.VARCHAR(16), nullable=True)

#     promo_commission_ratio: Mapped[float] = mapped_column(
#         pg.FLOAT, nullable=True)

#     promo_commission_amount: Mapped[int] = mapped_column(
#         pg.INTEGER, nullable=True)

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True), server_default=func.now()
#     )

#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     __table_args__ = (
#         {"schema": "public"}
#     )


# class PayoutModel(Base):
#     __tablename__ = "payout"

#     id: Mapped[int] = mapped_column(
#         primary_key=True, autoincrement=True, index=True)

#     user_id: Mapped[int] = mapped_column(
#         ForeignKey("public.user.id", ondelete="NO ACTION"),
#         nullable=False
#     )

#     payment_method: Mapped[str] = mapped_column(pg.VARCHAR(20), nullable=False)

#     bank_name: Mapped[str] = mapped_column(pg.VARCHAR(100), nullable=True)

#     account_number: Mapped[str] = mapped_column(pg.VARCHAR(50), nullable=False)

#     account_holder_name: Mapped[str] = mapped_column(
#         pg.VARCHAR(100), nullable=False)

#     amount_requested: Mapped[int] = mapped_column(pg.INTEGER, nullable=False)

#     status: Mapped[str] = mapped_column(
#         pg.VARCHAR(16),
#         nullable=False,
#         server_default="pending"
#     )

#     created_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now()
#     )

#     updated_at: Mapped[datetime] = mapped_column(
#         pg.TIMESTAMP(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now()
#     )

#     __table_args__ = (
#         {"schema": "public"}
#     )
