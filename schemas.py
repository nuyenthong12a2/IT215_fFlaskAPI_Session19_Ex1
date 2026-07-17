from pydantic import BaseModel, ConfigDict
from typing import List, Optional

# --- SCHEMAS CHO LICENSE ---
class LicenseBase(BaseModel):
    license_number: str
    issue_by: str
    doctor_id: int

class LicenseResponse(LicenseBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# --- SCHEMAS CHO DOCTOR ---
class DoctorBase(BaseModel):
    doctor_code: str
    salary: float
    clinic_id: int

class DoctorCreate(DoctorBase):
    pass

class DoctorResponse(DoctorBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Schema cập nhật động dạng PATCH (Các trường thông tin có thể truyền hoặc không)
class DoctorUpdate(BaseModel):
    doctor_code: Optional[str] = None
    salary: Optional[float] = None
    clinic_id: Optional[int] = None


# --- SCHEMAS CHO CLINIC ---
class ClinicBase(BaseModel):
    clinic_name: str
    specialty: str

class ClinicCreate(ClinicBase):
    pass

class ClinicResponse(ClinicBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Schema trả về chi tiết phòng khám tích hợp danh sách bác sĩ liên quan
class ClinicDetailResponse(ClinicResponse):
    doctors: List[DoctorResponse] = []

    model_config = ConfigDict(from_attributes=True)