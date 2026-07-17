from sqlalchemy.orm import Session
from app.models import Clinic, Doctor, License
from app.schemas import ClinicCreate, DoctorUpdate
from fastapi import HTTPException, status

# 1. API Tạo mới Phòng khám
def create_clinic(db: Session, clinic_data: ClinicCreate) -> Clinic:
    # Giải nén dữ liệu bằng toán tử ** (unpacking)
    db_clinic = Clinic(**clinic_data.model_dump())
    try:
        db.add(db_clinic)
        db.commit()
        db.refresh(db_clinic)
        return db_clinic
    except Exception as e:
        db.rollback()  # Hủy toàn bộ thay đổi khi có lỗi phát sinh
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi thêm phòng khám: {str(e)}"
        )

# 2. Lấy chi tiết Phòng khám lồng ghép danh sách Bác sĩ (1-N)
def get_clinic_by_id(db: Session, clinic_id: int) -> Clinic:
    db_clinic = db.query(Clinic).filter(Clinic.id == clinic_id).first()
    if not db_clinic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy phòng khám với ID {clinic_id}"
        )
    return db_clinic

# 3. Cập nhật động thông tin Bác sĩ (PATCH)
def update_doctor(db: Session, doctor_id: int, doctor_data: DoctorUpdate) -> Doctor:
    db_doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not db_doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy bác sĩ với ID {doctor_id}"
        )

    # Chỉ lấy ra những trường thực sự được truyền lên từ client
    update_data = doctor_data.model_dump(exclude_unset=True)
    
    try:
        # Sử dụng cấu trúc lặp setattr để cập nhật động các thuộc tính
        for key, value in update_data.items():
            setattr(db_doctor, key, value)
        
        db.commit()
        db.refresh(db_doctor)
        return db_doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi cập nhật thông tin bác sĩ: {str(e)}"
        )

# 4. Xóa vĩnh viễn Chứng chỉ hành nghề (Hard Delete)
def delete_license(db: Session, license_id: int):
    db_license = db.query(License).filter(License.id == license_id).first()
    if not db_license:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy chứng chỉ hành nghề với ID {license_id}"
        )
    
    try:
        db.delete(db_license)
        db.commit()
        return {"message": f"Đã xóa vĩnh viễn chứng chỉ hành nghề ID {license_id} thành công"}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi xóa chứng chỉ: {str(e)}"
        )