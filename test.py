danhsach = [
    {
        "ma" : "SV001",
        "ten" : "Nguyen Van A",
        "toan" : 8.5,
        "ly" : 7.0,
        "hoa" : 9.0,
        "dtb" : 8.17,
        "hocluc" : "Giỏi"
     }
] 


def hienthi(a) :
    print(f"{'Mã định danh sinh viên' :<25} | {'Họ và tên sinh viên' :<25} | {'Điểm môn Toán' :<20} | {'Điểm môn Lý' :<20} | {'Điểm môn Hóa' :<20} | {'Điểm trung bình' :<20} | {'Xếp loại học lực' :<25} ")
    print("*"*165)
    for i in a : 
        print(f"{i['ma'] :<25} | {i['ten'] :<25} | {i['toan'] :<20} | {i['ly'] :<20} | {i['hoa'] :<20} | {i['dtb'] :<20} | {i['hocluc'] :<25} ")

def kiemtramatrung(ma,a) :
    for i in a :
        if ma.upper() == i["ma"] :
            return True 
    return False 

def detrong(string) :
    if string.strip() == "" :
        return True
    return False 

def laso(so):
    so = so.strip()
    if so.count(".") > 1:
        return False
    if so == "." or so == "":
        return False
    chuoi_tam = so.replace(".", "")
    if chuoi_tam.isdigit():
        so_float = float(so)
        if 0 <= so_float <= 10:
            return True 
            
    return False

def phanloai(diem) :
    if diem < 5 :
        return "Yếu"
    elif diem <= 7 :
        return "Trung bình"
    elif diem <= 8 :
        return "Khá"
    else :
        return "Giỏi"
    
def them(a) :
    while True : 
        ma = input("Nhập mã sinh viên mới : ").upper()
        if detrong(ma) :
            print("Không được để trống ! Vui lòng nhập lại")
            continue
        if kiemtramatrung(ma,a):
            print("Mã sinh viên đã có ! Vui lòng nhập lại ")
            continue
        break 

    while True :
        ten = input("Nhập tên sinh viên mới :") .title()
        if detrong(ten) :
            print("Tên không để trôgs ! Vui lòng nhập lại")
            continue 
        break

    while True :
        toan = input("Nhập diểm toán : ") 
        if detrong(toan) :
            print("Không được để trống ! Vui lòng nhập lại")
            continue 
        if not laso(toan) :
            print("Nhập không hợp lệ ! Vui lòng nhập lại")
            continue 
        break
    while True :
        ly = input("Nhập diểm lý : ") 
        if detrong(ly) :
            print("Không được để trống ! Vui lòng nhập lại")
            continue 
        if not laso(ly) :
            print("Nhập không hợp lệ ! Vui lòng nhập lại")
            continue 
        break

    while True :
        hoa = input("Nhập diểm hóa : ") 
        if detrong(hoa) :
            print("Không được để trống ! Vui lòng nhập lại")
            continue 
        if not laso(hoa) :
            print("Nhập không hợp lệ ! Vui lòng nhập lại")
            continue 
        break

    toan = float(toan)
    ly = float(ly)
    hoa = float(hoa)
    dtb = round((toan + ly + hoa)/3,2)
    phanloaihocsinh = phanloai(dtb)
    new = {
        "ma" : ma,
        "ten" : ten,
        "toan" : toan,
        "ly" : ly,
        "hoa" : hoa,
        "dtb" : dtb,
        "hocluc" : phanloaihocsinh 
    }
    danhsach.append(new)

def capnhat(a) :
    ma = input("Nhập mã sinh viên cần cập nhật : ").upper()
    if not kiemtramatrung(ma,a)  :
        print("Không thấy mã sinh viên :")
    else : 
        while True :
            toan = input("Nhập diểm toán : ") 
            if detrong(toan) :
                print("Không được để trống ! Vui lòng nhập lại")
                continue 
            if not laso(toan) :
                print("Nhập không hợp lệ ! Vui lòng nhập lại")
                continue 
            break
        while True :
            ly = input("Nhập diểm lý : ") 
            if detrong(ly) :
                print("Không được để trống ! Vui lòng nhập lại")
                continue 
            if not laso(ly) :
                print("Nhập không hợp lệ ! Vui lòng nhập lại")
                continue 
            break

        while True :
            hoa = input("Nhập diểm hóa : ") 
            if detrong(hoa) :
                print("Không được để trống ! Vui lòng nhập lại")
                continue 
            if not laso(hoa) :
                print("Nhập không hợp lệ ! Vui lòng nhập lại")
                continue 
            break

        toan = float(toan)
        ly = float(ly)
        hoa = float(hoa)
        dtb = round((toan + ly + hoa) / 3, 2)
        phanloaihocsinh = phanloai(dtb)

        for i in a:
            if i["ma"] == ma:
                i["toan"] = toan
                i["ly"] = ly
                i["hoa"] = hoa
                i["dtb"] = dtb
                i["hocluc"] = phanloaihocsinh
                break  
        print("-> Cập nhật điểm thành công!")

def xoa(a) :
    ma = input("Nhập mã sinh viên cần xóa : ").upper()
    if kiemtramatrung(ma,a)  :
        hoi = input("Bạn có thật sự muốn xóa không : ").upper() 
        if hoi == "CO" :
            for i in a :
                if i['ma'] == ma :
                    a.remove(i)
                    print("Đã xóa thành công")
                    break 
        else :
            print("Okeee")
    else : 
        print("Không tìm thấy mã sinh viên")

def timtheoten(ten,a) :
    for i in a :
        if ten.lower() in i['ten'].lower(): 
            return True 
    
def timtheoma(ma,a) :
    for i in a :
        if i['ma'].upper() == ma.upper() :
            return True 

def tim(a) :
    while True : 
        hoi = input("Bạn muốn tìm sinh viên theo tên hay theo mã (1 là tên / 2 là mã)  : ")
        match hoi : 
            case "1" :
                while True :
                    ten = input("Nhập tên sinh viên mới :") 
                    if detrong(ten) :
                        print("Tên không để trôgs ! Vui lòng nhập lại")
                        continue 
                    break
                if timtheoten(ten,a) : 
                    for i in a :
                        if ten.lower() in i['ten'].lower() :
                            print(i)
                else :
                    print("khôgn tìm thấy tên sinh viên")
                return 

            case "2" :
                while True : 
                    ma = input("Nhập tên sinh viên mới :").upper()
                    if detrong(ma) :
                        print("Mã không để trôgs ! Vui lòng nhập lại")
                        continue 
                    break
                if timtheoma(ma,a) :
                    for i in a :
                        if i['ma'] == ma :
                            print(i)
                else : 
                    print("khôgn tìm thấy mã sinh viên")
                return 
            case _:
                print("Lựa chọn không hợp lệ ! Vui lòng nhập lại")

def thongke(a) :
    gioi = 0
    kha = 0
    Tb = 0
    yeu = 0
    for i in a : 
        if i["hocluc"] == "Giỏi" :
            gioi+=1
        elif i["hocluc"] == "Khá" :
            kha += 1
        elif i["hocluc"] == "Trung bình" :
            Tb += 1
        elif i["hocluc"] == "Yếu" :
            yeu += 1
    print(
    f"""
    === THỐNG KÊ HỌC SINH ===

    SỐ HỌC SINH GIỎI : {gioi}
    SỐ HỌC SINH KHÁ : {kha}
    SỐ HỌC SINH TRUNG BÌNH : {Tb}
    SỐ HỌC SINH YẾU : {yeu}
    """
    )

def thoat() :
    print("=== CHƯƠNG TRÌNH KẾT THÚC ===")


check = 0
while check != "8" :
    print(
    """=== MENU ===
    1. Hiển thị danh sách sinh viên
    2. Tiếp nhận sinh viên
    3. Cập nhật kết quả học tập
    4. Xoá sinh viên
    5. Tìm kiếm sinh viên
    6. Thống kê điểm TB
    7.Thoát
    """
    )
    check = input("Nhập lựa chọn của bạn : " )
    match check :
        case "1" :
            hienthi(danhsach)
        case "2" : 
            them(danhsach)
        case "3" :
            capnhat(danhsach)
        case "4" :
            xoa(danhsach)
        case "5" :
            tim(danhsach)
        case "6" :
            thongke(danhsach)
        case "7" :
            thoat()
            break
        case _:
            print("Lựa chọn không hợp lệ ! Vui lòng nhập lại ")
