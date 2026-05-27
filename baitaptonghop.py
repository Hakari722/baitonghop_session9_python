branch_names = ["Highlands Nha Tho", "Highlands Ba Trieu", "Highlands Nguyen Du", "Highlands Landmark 81", "Highlands TranHưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True:
    print('''
===============================================
HỆ THONG QUAN LY DOANH THU HIGHLANDS
===============================================
1. Hien thị bao cao doanh thu tổng hợp
2. Thong ke chi nhanh Cao nhat / Thap nhat
3. Loc danh sach co so kem (Khong đat chỉ tieu)
4. Thoat chuong trình
===============================================
''')
    choice = int(input('Nhập lựa chọn của bạn (1-4) : '))
    match choice:
        case 1:
            print ('--- BÁO CÁO DOANH THU TỔNG HỢP ---')
            print(f'{'tên cơ sở':<30}| {'doanh thu':<15}| {'trạng thái':<10}')
            print('-'*65)

            for i, branch in enumerate(branch_names):
                print(f'{branch: <30}| {daily_revenues[i]:< 15}| {'Đạt' if target_achieved[i] else 'Không đạt':<10}') 
            print('-'*65)
            print(f'=> tổng doanh thu toàn vùng: {sum(daily_revenues)} VND')
        case 2:
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            max_branch = branch_names[max_index]
            min_branch = branch_names[min_index]

            print(f'''--- THỐNG KÊ CƠ SỞ NỔI BẬT ---
- Cơ sở có doanh thu CAO NHẤT: {max_branch} ({max_revenue} VND)
- Cơ sở có doanh thu THẤP NHẤT: {min_branch} ({min_revenue} VND)
''')
        case 3:
            failed_branches = []
            for i, status in enumerate(target_achieved):
                if status == False:
                    failed_branches.append(branch_names[i])
            print('--- DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU ---')
            for branch in failed_branches:
                print(f'- {branch}')
            print(f'\nTổng số cơ sở kém: {len(failed_branches)}')
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print('lựa chọn không hợp lệ ')
