from srouce import devices
import logging

logging.basicConfig(
    level = logging.DEBUG,
    format = '%(asctime)s - %(levelname)s - %(message)s',
    datefmt = "%Y-%m-%d-%H:%M:%S"
)
logger = logging.getLogger(__name__)

check_the_list_is_empty = lambda the_list: True if not the_list else False
check_the_id_in_the_list = lambda the_list, id_to_find: any(item["id"] == id_to_find for item in the_list)
find_id_in_the_list = lambda the_list, id_to_find: next((i for i, value in enumerate(the_list) if value["id"] == id_to_find), -1)
calculate_electric_cost = lambda new_index, old_index: new_index - old_index

def check_the_number_input(number) -> int | None:
    try:
        number = int(number)
    except ValueError:
        logger.error("[Lỗi]: Dữ liệu nhập vào phải là số !")
        return None 
    else:
        if number < 0:
            logger.error("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
            return None 
        return number


def show_device_list(device_list):
    if check_the_list_is_empty(device_list):
        print("Hệ thống hiện chưa có thiết bị giám sát nào !")
        return 
    print(" DANH SÁCH THIẾT BỊ GIÁM SÁT ".center(98, "-"))
    print(
        f"{"MÃ TB":<10} | "
        f"{"VỊ TRÍ PHÂN XƯỞNG":<30} | "
        f"{"CHỈ SỐ CŨ":<15} | "
        f"{"CHỈ SỐ MỚI":<15} | "
        f"{"TRẠNG THÁI":<15}"
        )
    print("-"*98)
    for item in device_list:
        try:
            print(
                f"{item["id"]:<10} | "
                f"{item["location"]:<30} | "
                f"{item["old_index"]:<15} | "
                f"{item["new_index"]:<15} | "
                f"{item["status"]:<15}"
            )
        except KeyError as k:
            print("-"*98)
            logger.error(f"Có một trường dữ liệu còn thiếu: {k}")
            print("-"*98)

    print("-"*98)
    
def check_in_index(device_list):
    print(" CẬP NHẬT CHỈ SỐ ĐIỆN ".center(90, "="))
    while True:
        id_device_to_update = input("Nhập mã thiết bị: ").strip().upper()
        if not id_device_to_update:
            logger.warning("[Lỗi]: Mã thiết bị không được để trống !")
            continue 
        if not check_the_id_in_the_list(device_list, id_device_to_update):
            logger.error("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
            continue 
        break 
    find_index = find_id_in_the_list(device_list, id_device_to_update)
    while True:
        old_index = check_the_number_input(input("Nhập chỉ số cũ: "))
        if old_index is None:
            continue 
        break 
    while True:
        new_index = check_the_number_input(input("Nhập chỉ số mới: "))
        if new_index is None:
            continue 
        if new_index < old_index:
            logger.error("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
            continue 
        break 
    device_list[find_index].update(
        {
            "old_index": old_index,
            "new_index": new_index
        }
    )
    logger.info(f"[Thành công]: Thiết bị {id_device_to_update} đã được cập nhật số liệu mới")
    
def active_device(device_list):
    print(" KÍCH HOẠT TRẠNG THÁI CẢNH CÁO ".center(90, "="))
    while True:
        id_device_to_active = input("Nhập mã thiết bị cần duyệt: ").strip().upper()
        if not id_device_to_active:
            logger.warning("[Lỗi]: Mã thiết bị không được để trống !")
            continue 
        if not check_the_id_in_the_list(device_list, id_device_to_active):
            logger.error("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
            continue 
        break 
    find_index = find_id_in_the_list(device_list, id_device_to_active)
    electric_load = calculate_electric_cost(device_list[find_index]["new_index"], device_list[find_index]["old_index"])
    if(device_list[find_index]["status"] == "Overload"):
        logger.error("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return 
    print(f"Tìm thấy thiết bị tại {device_list[find_index]["location"]} (Lượng tiêu thụ: {electric_load} kWh)")
    if electric_load >= 5000:
        device_list[find_index]["status"] = "Overload"
        logger.warning(f"[Cảnh báo]: Thiết bị {id_device_to_active} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD")
        logger.info(f"[Thành công]: Thiết bị {id_device_to_active} đã được kích hoạt trạng thái OVERLOAD !")
    else:
        logger.info("Điện tiêu thụ bình thường ! vẫn giữ ở trạng thái Normal")

def calulate_total_price_and_sale(device_list):
    UNIT_PRICE = 3000
    total = 0
    for item in device_list:
        total += calculate_electric_cost(item["new_index"], item["old_index"])
        
    sale = 0.03 if total >= 50000 else 0
    return (total, sale, (total * UNIT_PRICE) - (total * UNIT_PRICE * sale))


def financial_reports(device_list):
    print(" BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ".center(60, "="))
    total, sale, total_money = calulate_total_price_and_sale(device_list)
     
    print(
        f"+ Tổng lượng điện tiêu thụ thực tế: {total:,} kWh \n"
        f"+ Tỉ lệ chiết khâu áp dụng từ nhà nước: {sale*100} % \n"
        f"+ Tổng chi phí năng lượng phải trả sau chiết khâu: {total_money:,} VND \n"
    )
    
def show_menu() -> int:
    return int(input(
        f"{"="*60} \n"
        f"{" SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ".center(60, " ")}\n"
        f"{"="*60} \n"
        f"{"1. Xem danh sách thiết bị giám sát".ljust(60, " ")}\n"
        f"{"2. Cập nhật chỉ số điện tiêu thụ".ljust(60, " ")}\n"
        f"{"3. Kích hoạt trạng thái cảnh cáo quá tải".ljust(60, " ")}\n"
        f"{"4. Tính tổng lượng điện & chi phí năng lượng".ljust(60, " ")}\n"
        f"{"5. Thoát chương trình !".ljust(60, " ")}\n"
        f"{"="*60} \n"
        f">>> Mời chọn chức năng (1 - 5): "
    ))
    
def main() -> None:
    while True:
        try:
            choose = show_menu()
        except ValueError:
            logger.error(f"Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")
            print()
            continue 
        match choose:
            case 1:
                print()
                show_device_list(devices)
                print()
            case 2:
                print()
                check_in_index(devices)
                print()
            case 3:
                print()
                active_device(devices)
                print()
            case 4:
                print()
                financial_reports(devices)
                print()
            case 5:
                print()
                print("Cảm ơn bạn đã sử dụng phần mềm Samrt Energy Monitor !\n[Chương trình kết thúc]")
                print()
                break
            case _:
                print()
                logger.error(f"[Lỗi]: Chọn chức năng ngoài [1 -5] - {choose}")
                print()
                

if __name__ == "__main__":
    main()
    