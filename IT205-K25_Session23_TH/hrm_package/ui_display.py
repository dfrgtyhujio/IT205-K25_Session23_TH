def display_records(attendance_book):
    print("\n--- BẢNG CHẤM CÔNG ---")
    
    row_format = "{:<8} | {:<22} | {:<9} | {:<15}"
    
    print(row_format.format("Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"))
    print("-" * 62)
    
    for record in attendance_book:
        clock_in, clock_out = record["times"]
        display_out = clock_out if clock_out is not None else "[Đang làm việc]"
        print(row_format.format(record["id"], record["name"], clock_in, display_out))
        
    print("-" * 62)
