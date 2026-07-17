from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app import schemas, service

# Khởi tạo tự động các bảng cơ sở dữ liệu (Dành cho môi trường thực hành)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hospital Management API",
    description="Hệ thống quản lý dữ liệu Y tế chuẩn hóa thực thể - Clinics, Doctors & Licenses",
    version="1.0.0"
)

# 1. API Tạo mới Phòng khám
@app.post(
    "/clinics", 
    response_model=schemas.ClinicResponse, 
    status_code=status.HTTP_201_CREATED,
    tags=["Clinics"]
)
def create_clinic_endpoint(clinic: schemas.ClinicCreate, db: Session = Depends(get_db)):
    return service.create_clinic(db=db, clinic_data=clinic)


# 2. API Lấy chi tiết Phòng khám chứa liên kết 1-N
@app.get(
    "/clinics/{clinic_id}", 
    response_model=schemas.ClinicDetailResponse, 
    status_code=status.HTTP_200_OK,
    tags=["Clinics"]
)
def get_clinic_endpoint(clinic_id: int, db: Session = Depends(get_db)):
    return service.get_clinic_by_id(db=db, clinic_id=clinic_id)


# 3. API Cập nhật động thông tin Bác sĩ (PATCH)
@app.patch(
    "/doctors/{doctor_id}", 
    response_model=schemas.DoctorResponse, 
    status_code=status.HTTP_200_OK,
    tags=["Doctors"]
)
def update_doctor_endpoint(doctor_id: int, doctor_data: schemas.DoctorUpdate, db: Session = Depends(get_db)):
    return service.update_doctor(db=db, doctor_id=doctor_id, doctor_data=doctor_data)


# 4. API Xóa vĩnh viễn Chứng chỉ hành nghề (Hard Delete)
@app.delete(
    "/licenses/{license_id}", 
    status_code=status.HTTP_200_OK,
    tags=["Licenses"]
)
def delete_license_endpoint(license_id: int, db: Session = Depends(get_db)):
    return service.delete_license(db=db, license_id=license_id)