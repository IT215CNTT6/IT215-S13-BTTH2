from fastapi import FastAPI, Request, Depends, status
from database import get_db, Base, engine
from sqlalchemy.orm import Session
from sqlalchemy import text
from model import BoardingSlot, BoardingSlotSchema, BoardingSlotUpdate
import pet_boarding_services

from responses import success_response, fail_response


app = FastAPI()
Base.metadata.create_all(bind= engine)


@app.get("/test_connection")
def test_connection(request: Request, db: Session= Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return success_response (status.HTTP_200_OK, "KẾT NỐI THÀNH CÔNG.", None, request)
    except Exception:
        fail_response (status.HTTP_500_INTERNAL_SERVER_ERROR, "KHÔNG THỂ KẾT NỐI!", "INTERNAL_SERVER_ERROR", request)


@app.post("/boarding_slots")
def add_boarding_slot(boarding_slot: BoardingSlotSchema, request: Request, db: Session= Depends(get_db)):
    result = pet_boarding_services.create_pet_boarding(db, boarding_slot, request)
    return result


@app.get("/boarding_slot")
def get_list(request: Request, db: Session= Depends(get_db)):
    result = pet_boarding_services.show_list(db)
    if not result:
        return success_response (status.HTTP_200_OK, "HIỆN TẠI DANH SÁCH ĐẶT CHỖ RỖNG.", None, request)
    return success_response (status.HTTP_200_OK, "LẤY DANH SÁCH THÀNH CÔNG.", result, request)


@app.get("/boarding_slot/{id}")
def get_by_id (id: int, request: Request, db: Session= Depends(get_db)):
    check_list = pet_boarding_services.show_list(db)
    if not check_list:
        return success_response (status.HTTP_200_OK, "HIỆN TẠI DANH SÁCH ĐẶT CHỖ RỖNG.", None, request)
    result = pet_boarding_services.show_by_id(db, id)
    if not result:
        fail_response (status.HTTP_404_NOT_FOUND, "ID KHÔNG TỒN TẠI!", "NOT FOUND", request)
    return success_response (status.HTTP_200_OK, "LẤY CHỖ ĐẶT THÀNH CÔNG.", result, request)


@app.put("/boarding_slots/{id}")
def update_slot(id: int, slot_update: BoardingSlotUpdate, request: Request, db: Session= Depends(get_db)):
    check_list = pet_boarding_services.show_list(db)
    if not check_list:
        return success_response (status.HTTP_200_OK, "HIỆN TẠI DANH SÁCH ĐẶT CHỖ RỖNG.", None, request)
    result = pet_boarding_services.update_boarding_slot(db, id, slot_update, request)
    if not result:
        fail_response (status.HTTP_404_NOT_FOUND, "ID KHÔNG TỒN TẠI!", "NOT FOUND", request)
    return success_response (status.HTTP_200_OK, "CẬP NHẬT THÀNH CÔNG", result, request)


@app.delete("/boarding_slots/{id}")
def slot_delete(id: int, request: Request, db: Session= Depends(get_db)):
    check_list = pet_boarding_services.show_list(db)
    if not check_list:
        return success_response (status.HTTP_200_OK, "HIỆN TẠI DANH SÁCH ĐẶT CHỖ RỖNG.", None, request)
    result = pet_boarding_services.delete_slot(db, id, request)
    if not result:
        fail_response (status.HTTP_404_NOT_FOUND, "ID KHÔNG TỒN TẠI!", "NOT FOUND", request)
    return success_response (status.HTTP_200_OK, "XÓA THÀNH CÔNG", None, request)