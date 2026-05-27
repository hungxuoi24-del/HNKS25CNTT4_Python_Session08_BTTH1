choice = 0

while choice != 5:
    WIDTH = 45  
    print()
    print("+" + "=" * (WIDTH + 2) + "+")
    # Cú pháp :^{WIDTH} dùng để căn giữa tiêu đề
    print(f"| { 'HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK' : ^{WIDTH}} |")
    print("+" + "=" * (WIDTH + 2) + "+")
    print(f"| { '1. Nhập và phân tích thông tin video':<{WIDTH}} |")
    print(f"| { '2. Chuẩn hóa tên tài khoản':<{WIDTH}} |")
    print(f"| { '3. Kiểm tra tính hợp lệ của hashtag':<{WIDTH}} |")
    print(f"| { '4. Tìm kiếm và thay thế từ khóa trong mô tả':<{WIDTH}} |")
    print(f"| { '5. Thoát chương trình':<{WIDTH}} |")
    print("+" + "=" * (WIDTH + 2) + "+")
    choice = int(input("> Mời bạn chọn chức năng (1-5): "))

    # Chức năng 1:
    if choice == 1:
        while True:
            account_name = input("\nNhập tên tài khoản: ")
            description = input("Mô tả video: ")

            if not account_name.strip():
                print("Tên người dùng không được để trống")
            elif not description.strip():
                print("Mô tả video không được để trống")
            else:
                break
        video_title = input("Nhập tiêu đề video: ")
        hashtag = input("Danh sách hashtag, cách nhau bởi dấu phẩy: ")

        # Xử lý dữ liệu 
        clean_acount = account_name.strip()                 # Tài khoản sau khi loại bỏ khoảng trắng
        clean_title = video_title.strip().title()           # Tiêu đề loại bỏ khoảng trắng và viết hoa chữ cái đầu
        clean_description = description.strip()             # Mô tả sau khi loại bỏ khoảng trắng
        length_description = len(description)               # Độ dài mô tả video
        number_word_description = len(description.split())  # Số lượng từ trong mô tả video
        clean_hashtag = hashtag.strip()                     
        list_hashtag = clean_hashtag.split(",")             # Danh sách sau khi chuẩn hóa khoảng trắng
        number_hashtag = len(list_hashtag)                  # Số lượng hashtag
        upper_description = description.upper()             # Mô tả video chữ hoa
        lower_description = description.lower()             # Mô tả video chữ thường

        print("-"*55)
        print(f"Tên tài khoản: {clean_acount}")
        print(f"Tiều đề video: {clean_title}")
        print(f"mô tả video: {clean_description}")
        print((f"Độ dài mô tả video: {length_description}"))
        print(f"Số lượng từ trong mô tả: {number_word_description}")
        print(f"Danh sách hashtag: {clean_hashtag}")
        print(f"Số lượng hashtag: {number_hashtag}")
        print(f"Mô tả video được chuyển hóa sang chữ thường: {lower_description}")
        print(f"Mô tả video được chuyển hóa sang chữ hoa: {upper_description}")

    # Chức năng 2:
    elif choice == 2:
        print(f"Tài khoản ban đầu: {clean_acount}")
        final_acount = f"@{clean_acount}".lower()
        print(f"Tên tài khoản sau khi được chuẩn hóa: {final_acount}")

    # Chức năng 3:
    elif choice == 3:
        hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
        if not hashtag:
            print("hashtag không được để trống!")
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
        elif hashtag[1:].replace("-", "").isalnum():
            print("Hashtag chỉ được chứa chữ cái, số hoặc dấu ngoặc dưới")
        
        else:
            print("Hashtag hợp lệ")
            list_hashtag.append(hashtag)
            print("Đã thêm hashtag vào danh sách")
    
    # Chức năng 4:
    elif choice == 4:
        find_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ khóa thay thế: ")

        if find_word in clean_description:
            number_find_word = clean_description.count(find_word)
            new_description = clean_description.replace(find_word, replace_word)

            print('-'*55)
            print(f"Mô tả ban đầu: {clean_description}")
            print(f"Mô tả sau khi thay thế: {new_description}")
            print(f"Số lần từ khóa xuất hiện: {number_find_word}")   

        else:
            print("Không tìm thấy từ khóa trong mô tả!")
        
        # Chức năng 5:
    elif choice == 5:
        print("Thoát chương trình")
    else:
        print("Lựa chọn không hợp lệ!")

        


