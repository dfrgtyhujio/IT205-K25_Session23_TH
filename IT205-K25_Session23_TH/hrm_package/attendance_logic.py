def clock_in(attendance_book, emp_id, name, clock_in_time):
    for record in attendance_book:
        if record["id"] == emp_id:
            print(f"Thất bại: Mã nhân viên {emp_id} đã tồn tại trong ngày!")
            return False
            
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (clock_in_time, None)
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {clock_in_time}!")
    return True

def clock_out(attendance_book, emp_id, clock_out_time):
    """Trích xuất giờ cũ, tạo Tuple hoàn toàn mới và ghi đè lại."""
    for record in attendance_book:
        if record["id"] == emp_id:
            clock_in_old, _ = record["times"]
            record["times"] = (clock_in_old, clock_out_time)
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {clock_out_time}!")
            return True
            
    print(f"Thất bại: Không tìm thấy nhân viên có mã {emp_id}!")
    return False
