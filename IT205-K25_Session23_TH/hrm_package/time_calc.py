from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- KẾT QUẢ ĐÁNH GIÁ VI PHẠM (FLEX-TIME) ---")
    limit_time = datetime.strptime("10:00", "%H:%M")
    
    for record in attendance_book:
        clock_in_str, clock_out_str = record["times"]
        
        if clock_in_str and clock_out_str:
            in_time = datetime.strptime(clock_in_str, "%H:%M")
            out_time = datetime.strptime(clock_out_str, "%H:%M")
            
            if in_time > limit_time:
                print(f"{record['id']} - {record['name']} -> Vi phạm: Đến muộn quá 90 phút.")
            else:
                duration = out_time - in_time
                total_hours = duration.total_seconds() / 3600
                
                if total_hours < 9.0:
                    print(f"{record['id']} - {record['name']} -> Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f"{record['id']} - {record['name']} -> Hợp lệ: Hoàn thành ca làm việc.")
        else:
            print(f"{record['id']} - {record['name']} -> [Đang làm việc] Chưa đủ dữ liệu đánh giá.")
