from model import BoardingSlotSchema, BoardingSlot, BoardingSlotUpdate
from sqlalchemy.orm import Session
from responses import APIResponse, success_response, fail_response
from fastapi import status, Request


def create_pet_boarding (db: Session, boarding_slot: BoardingSlotSchema, request: Request):
    new_slot_number = boarding_slot.slot_number
    existing_slot_number = db.query(BoardingSlot).filter(BoardingSlot.slot_number == new_slot_number.upper()).first()
    if existing_slot_number:
        fail_response (status.HTTP_400_BAD_REQUEST, "MÃ SỐ KHOANG CHUỒNG ĐÃ TỒN TẠI!", "BAD REQUEST", request)
    new_price_per_day = boarding_slot.price_per_day
    if new_price_per_day <= 0:
        fail_response (status.HTTP_400_BAD_REQUEST, "GIÁ TRỊ PHẢI LỚN HƠN 0!", "BAD REQUEST", request)
    new_room_size = boarding_slot.room_size.upper()
    if new_room_size not in ["SMALL", "MEDIUM", "LARGE"]:
        fail_response (status.HTTP_400_BAD_REQUEST, "KÍCH THƯỚC PHÒNG KHÔNG HỢP LỆ!", "BAD REQUEST", request)
    new_status = boarding_slot.status.upper()
    if new_status not in ["VACANT", "OCCUPIED"]:
        fail_response (status.HTTP_400_BAD_REQUEST, "TRẠNG THÁI KHÔNG HỢP LỆ!", "BAD REQUEST", request)
    try: 
        new_boarding_slot = BoardingSlot (
            slot_number = new_slot_number.upper(),
            room_size = new_room_size,
            price_per_day = new_price_per_day,
            status = new_status
        )
        db.add(new_boarding_slot)
        db.commit()
        db.refresh(new_boarding_slot)
        data_response = {
            "id": new_boarding_slot.id,
            "slot_number": new_boarding_slot.slot_number,
            "room_size": new_boarding_slot.room_size,
            "price_per_day": new_boarding_slot.price_per_day,
            "status": new_boarding_slot.status
        }
        return success_response (status.HTTP_201_CREATED, "ĐẶT CHỖ THÀNH CÔNG!", data_response, request)
    except Exception:
        db.rollback()
        fail_response (status.HTTP_500_INTERNAL_SERVER_ERROR, "ĐẶT CHỖ KHÔNG THÀNH CÔNG!", "INTERNAL_SERVER_ERROR", request)


def show_list(db: Session):
    list_boarding_slot = db.query(BoardingSlot).all()
    if not list_boarding_slot: 
        return None
    list_format = []
    for item in list_boarding_slot:
        list_format.append({
            "id": item.id,
            "slot_number": item.slot_number,
            "room_size": item.room_size,
            "price_per_day": item.price_per_day,
            "status": item.status
        })
    return list_format


def show_by_id(db: Session, id: int):
    curr_slot = db.query(BoardingSlot).filter(BoardingSlot.id == id).first()
    if not curr_slot:
        return None
    data_response = {
        "id": curr_slot.id,
        "slot_number": curr_slot.slot_number,
        "room_size": curr_slot.room_size,
        "price_per_day": curr_slot.price_per_day,
        "status": curr_slot.status
    }
    return data_response


def find_by_id(db: Session, id: int):
    curr_slot = db.query(BoardingSlot).filter(BoardingSlot.id == id).first()
    return curr_slot


def update_boarding_slot(db: Session, id: int, slot_update: BoardingSlotUpdate, request: Request):
    found_slot = find_by_id(db, id)
    if not found_slot:
        return None
    update_price_per_day = slot_update.price_per_day
    if update_price_per_day <= 0:
        fail_response (status.HTTP_400_BAD_REQUEST, "GIÁ TRỊ PHẢI LỚN HƠN 0!", "BAD REQUEST", request)
    update_status = slot_update.status
    if update_status not in ["VACANT", "OCCUPIED"]:
        fail_response (status.HTTP_400_BAD_REQUEST, "TRẠNG THÁI KHÔNG HỢP LỆ!", "BAD REQUEST", request)
    try:
        found_slot.price_per_day = update_price_per_day
        found_slot.status = update_status
        db.commit()
        db.refresh(found_slot) 
        data_response = {
            "id": found_slot.id,
            "slot_number": found_slot.slot_number,
            "room_size": found_slot.room_size,
            "price_per_day": found_slot.price_per_day,
            "status": found_slot.status
        }
        return data_response
    except Exception:
        db.rollback()
        fail_response (status.HTTP_500_INTERNAL_SERVER_ERROR, "CẬP NHẬT KHÔNG THÀNH CÔNG!", "INTERNAL_SERVER_ERROR", request)


def delete_slot (db: Session, id: int, request: Request):
    found_slot = find_by_id(db, id)
    if not found_slot:
        return False
    try:
        db.delete(found_slot)
        db.commit()
        return True
    except Exception:
        db.rollback()
        fail_response (status.HTTP_500_INTERNAL_SERVER_ERROR, "CẬP NHẬT KHÔNG THÀNH CÔNG!", "INTERNAL_SERVER_ERROR", request)