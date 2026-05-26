branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    select = input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): """).strip()
    
    if select == "1":
        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        for i, name in enumerate(branch_names):
            revenue = daily_revenues[i]
            status_boolean = target_achieved[i]
            
            if status_boolean == True:
                status_text = "Đạt"
            else:
                status_text = "Không Đạt"
                
            print(f"{i + 1}. {name} - {revenue} VNĐ - {status_text}")
            
        total_revenue = sum(daily_revenues)
        print(f"\n=> Tổng doanh thu toàn hệ thống: {total_revenue} VNĐ\n")
        
    elif select == "2":
        max_rev = max(daily_revenues)
        min_rev = min(daily_revenues)
        
        max_index = 0
        min_index = 0
        for i, rev in enumerate(daily_revenues):
            if rev == max_rev:
                max_index = i
            if rev == min_rev:
                min_index = i
                
        print("\n--- THỐNG KÊ CHI NHÁNH ---")
        print(f"Cao nhất: {branch_names[max_index]} với {max_rev} VNĐ")
        print(f"Thấp nhất: {branch_names[min_index]} với {min_rev} VNĐ\n")
        
    elif select == "3":
        failed_branches = []
        for i, status in enumerate(target_achieved):
            if status == False:
                failed_branches.append(branch_names[i])
                
        print("\n--- DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU ---")
        print(failed_branches)
        print("\n")
        
    elif select == "4":
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break
        
    else:
        print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")