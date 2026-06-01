while True:
    print('========Menu===========');
    print('1.Nhập và thông tích thông tin video.');
    print('2.Chuẩn hóa tên tài khoản.');
    print('3.Kiểm tra tính hợp lệ của hashtag.');
    print('4.Tìm kiếm và thay thế từ khóa trong mô tả.');
    print('5.Thoát chương trình.');

    choose = int(input('Bạn hãy nhập sự lựa chọn:'));
    
    match choose:

        case 1 :
            name_account = input('Nhập tên người đăng:');
            title_video = input('Nhập tiêu đề video:').strip().title();
            video_describle = input('Mô tả video:').strip();
            upper_describle = video_describle.upper();
            lower_describle = video_describle.lower();
            height_video_describle = len(video_describle);
            list_hashtag = input('Nhập danh sách hashtag:').strip();
            count_space = video_describle.count(" ")
            
            print('=====Đã qua xử lí=====');
            print('Tên tài khoản:',name_account.strip());
            print("Tên tiêu đề:",title_video);
            print('Mô tả:',video_describle);
            print("Dộ dài mô tả video:",height_video_describle);
            print("Số lượng từ mô tả video:",count_space+1);
            new_list_hashtag = list_hashtag.replace(",","#");
            print("Danh sách hashtag:",new_list_hashtag);
            print('Mô tả video dạng thường:',lower_describle);
            print('Mô tả video dạng hoa:',upper_describle);
            count_hashtag = new_list_hashtag.count("#");
            print("Số lượng hashtag:",count_hashtag+1);

        case 2:
            print('Tên tài khoản trước khi chuẩn hóa:',name_account);
            print('Tên tài khoản sau khi chuẩn hóa:',"@"+ name_account.lower());

        case 3:
            hash_tag = input('Nhập hashtag:');
            if hash_tag == "":
                print('Không được rỗng');
                
            elif (not hash_tag.startswith('#')):
                print('Phải bắt đầu bằng #');
                
            elif (" " in hash_tag):
                print('Không được chứa khoảng trắng.');
            elif (len(hash_tag)<2):
                print('Hashtag ít nhất phải có 2 kí tự :');
            else:
                print('Danh sách hợp lệ:');
                list_hashtag = list_hashtag=hash_tag;
                print('Danh sách hashtag:',list_hashtag);

        case 4:
            find_word = input("Nhập từ khóa cần tim kiếm:");
            update_word = input("Nhập từ khóa cần thay thế:");
            count_word = video_describle.count(find_word);
            if(find_word in video_describle):
                video_describle = video_describle.replace(find_word,update_word);
                print('Số lần xuất hiện trong mô tả:',count_word);
                print('Từ sau khi được thay thế:',video_describle);
            else:
                print('Không tìm thấy từ khóa phù hợp.')

