FILE = "data.json"
players = []


def parse_obj(s):
    s = s.strip()[1:-1]
    obj = {}
    i = 0
    while i < len(s):
        if s[i] == '"':
            j = s.index('"', i + 1)
            key = s[i + 1:j]
            i = j + 1
            while s[i] in ' \t\n:':
                i += 1
            if s[i] == '"':
                j = s.index('"', i + 1)
                val = s[i + 1:j]
                i = j + 1
            else:
                j = i
                while j < len(s) and s[j] not in ',\n}':
                    j += 1
                raw = s[i:j].strip()
                try:
                    val = int(raw) if '.' not in raw else float(raw)
                except:
                    val = raw
                i = j
            obj[key] = val
        else:
            i += 1
    return obj

def load_file():
    try:
        f = open(FILE, "r", encoding="utf-8")
        content = f.read().strip()
        f.close()
    except:
        return []

    content = content[1:-1].strip()
    lst = []
    depth = 0
    start = 0
    for i, ch in enumerate(content):
        if ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                lst.append(parse_obj(content[start:i + 1]))
    return lst

def save_file(lst):
    lines = []
    for p in lst:
        fields = []
        for k, v in p.items():
            if isinstance(v, str):
                fields.append(f'  "{k}": "{v}"')
            else:
                fields.append(f'  "{k}": {v}')
        lines.append("{\n" + ",\n".join(fields) + "\n}")
    f = open(FILE, "w", encoding="utf-8")
    f.write("[\n" + ",\n".join(lines) + "\n]")
    f.close()


def calc_score(goals, assists):
    return goals * 2 + assists

def get_title(score):
    if score > 40:
        return "Vang"
    elif score > 20:
        return "Bac"
    else:
        return "Dong"

def input_number(label):
    while True:
        raw = input(f"  {label}: ")
        try:
            val = int(raw)
            if val >= 0:
                return val
            print("  Gia tri phai >= 0, nhap lai!")
        except:
            print("  Vui long nhap so nguyen, nhap lai!")

def find_by_id(pid):
    for p in players:
        if p["ma_ct"].lower() == pid.lower():
            return p
    return None

def print_table(lst):
    if len(lst) == 0:
        print("  (Danh sach trong)")
        return
    print(f"\n  {'STT':<5} {'Ma CT':<8} {'Ten cau thu':<20} {'So tran':>8} {'Ban thang':>10} {'Kien tao':>9} {'Diem':>6}  Danh hieu")
    print("  " + "-" * 78)
    for i in range(len(lst)):
        p = lst[i]
        print(f"  {i+1:<5} {p['ma_ct']:<8} {p['ten_ct']:<20} {p['so_tran']:>8} {p['ban_thang']:>10} {p['kien_tao']:>9} {p['diem_thanh_tich']:>6}  {p['danh_hieu']}")
    print(f"\n  Tong: {len(lst)} cau thu")


def show():
    print("\n=== DANH SACH CAU THU ===")
    fresh = load_file()
    players.clear()
    players.extend(fresh)
    print(f"  Da doc {len(players)} cau thu tu '{FILE}'.")
    print_table(players)

def add():
    print("\n=== THEM CAU THU ===")
    while True:
        pid = input("  Ma CT: ").strip()
        if pid == "":
            print("  Ma CT khong duoc de trong!")
        elif find_by_id(pid) != None:
            print("  Ma CT da ton tai!")
        else:
            break

    name = input("  Ten cau thu: ").strip()
    while name == "":
        print("  Ten khong duoc de trong!")
        name = input("  Ten cau thu: ").strip()

    matches = input_number("So tran")
    goals   = input_number("Ban thang")
    assists = input_number("Kien tao")
    score   = calc_score(goals, assists)
    title   = get_title(score)

    p = {
        "ma_ct": pid,
        "ten_ct": name,
        "so_tran": matches,
        "ban_thang": goals,
        "kien_tao": assists,
        "diem_thanh_tich": score,
        "danh_hieu": title
    }
    players.append(p)
    save_file(players)
    print(f"  => Da them '{name}' | Diem: {score} | Danh hieu: {title}")

def update():
    print("\n=== CAP NHAT CAU THU ===")
    pid = input("  Nhap Ma CT can cap nhat: ").strip()
    p = find_by_id(pid)
    if p == None:
        print("  Khong tim thay!")
        return

    print(f"  Tim thay: {p['ten_ct']} | Diem: {p['diem_thanh_tich']} | Danh hieu: {p['danh_hieu']}")
    print("  Nhap chi so moi (Enter de giu nguyen):")

    raw = input(f"  Ban thang [{p['ban_thang']}]: ").strip()
    if raw != "":
        p["ban_thang"] = input_number("Ban thang (nhap lai)")

    raw = input(f"  Kien tao [{p['kien_tao']}]: ").strip()
    if raw != "":
        p["kien_tao"] = input_number("Kien tao (nhap lai)")

    p["diem_thanh_tich"] = calc_score(p["ban_thang"], p["kien_tao"])
    p["danh_hieu"]       = get_title(p["diem_thanh_tich"])
    save_file(players)
    print(f"  => Cap nhat xong! Diem moi: {p['diem_thanh_tich']} | Danh hieu: {p['danh_hieu']}")

def delete():
    print("\n=== XOA CAU THU ===")
    pid = input("  Nhap Ma CT can xoa: ").strip()
    p = find_by_id(pid)
    if p == None:
        print("  Khong tim thay!")
        return

    print(f"  Tim thay: {p['ten_ct']}")
    confirm = input("  Ban co chac muon xoa? (y/n): ").strip().lower()
    if confirm == "y":
        players.remove(p)
        save_file(players)
        print(f"  => Da xoa '{p['ten_ct']}'.")
    else:
        print("  Huy xoa.")

def search():
    print("\n=== TIM KIEM CAU THU ===")
    print("  1. Tim theo Ma CT")
    print("  2. Tim theo Ten (gan dung)")

    match input("  Chon: ").strip():
        case "1":
            pid = input("  Ma CT: ").strip()
            result = [p for p in players if p["ma_ct"].lower() == pid.lower()]
        case "2":
            kw = input("  Ten: ").strip().lower()
            result = [p for p in players if kw in p["ten_ct"].lower()]
        case _:
            print("  Lua chon khong hop le!")
            return

    print(f"\n  Tim thay {len(result)} ket qua:")
    print_table(result)

def sort_list():
    print("\n=== SAP XEP DANH SACH ===")
    print("  1. Theo Diem thanh tich (giam dan)")
    print("  2. Theo Ban thang (giam dan)")

    match input("  Chon: ").strip():
        case "1":
            players.sort(key=lambda p: p["diem_thanh_tich"], reverse=True)
            print("  => Da sap xep theo Diem thanh tich giam dan.")
        case "2":
            players.sort(key=lambda p: p["ban_thang"], reverse=True)
            print("  => Da sap xep theo Ban thang giam dan.")
        case _:
            print("  Lua chon khong hop le!")
            return

    print_table(players)

def stats():
    print("\n=== THONG KE DANH HIEU ===")
    if len(players) == 0:
        print("  Danh sach trong.")
        return

    vang = bac = dong = 0
    for p in players:
        if p["danh_hieu"] == "Vang":
            vang += 1
        elif p["danh_hieu"] == "Bac":
            bac += 1
        else:
            dong += 1

    total = len(players)
    print(f"\n  {'Danh hieu':<12} {'So luong':>9} {'Ti le':>8}")
    print("  " + "-" * 32)
    print(f"  {'Vang':<12} {vang:>9} {vang/total*100:>7.1f}%")
    print(f"  {'Bac':<12} {bac:>9} {bac/total*100:>7.1f}%")
    print(f"  {'Dong':<12} {dong:>9} {dong/total*100:>7.1f}%")
    print("  " + "-" * 32)
    print(f"  {'Tong':<12} {total:>9}")

def best_worst():
    print("\n=== NHIEU / IT THANH TICH NHAT ===")
    if len(players) == 0:
        print("  Danh sach trong.")
        return

    max_score = players[0]["diem_thanh_tich"]
    min_score = players[0]["diem_thanh_tich"]
    for p in players:
        if p["diem_thanh_tich"] > max_score:
            max_score = p["diem_thanh_tich"]
        if p["diem_thanh_tich"] < min_score:
            min_score = p["diem_thanh_tich"]

    top = [p for p in players if p["diem_thanh_tich"] == max_score]
    bot = [p for p in players if p["diem_thanh_tich"] == min_score]

    print(f"\n  NHIEU THANH TICH NHAT (Diem = {max_score}):")
    print_table(top)
    print(f"\n  IT THANH TICH NHAT (Diem = {min_score}):")
    print_table(bot)



def menu():
    print("\n" + "=" * 40)
    print("       QUAN LY CAU THU BONG DA")
    print("=" * 40)
    print("  1. Hien thi danh sach")
    print("  2. Them cau thu")
    print("  3. Cap nhat cau thu")
    print("  4. Xoa cau thu")
    print("  5. Tim kiem cau thu")
    print("  6. Sap xep danh sach")
    print("  7. Thong ke danh hieu")
    print("  8. So luong theo danh hieu")
    print("  9. Nhieu / it thanh tich nhat")
    print("  0. Thoat")
    print("=" * 40)

while True:
    menu()
    match input("  Chon: ").strip():
        case "1": show()
        case "2": add()
        case "3": update()
        case "4": delete()
        case "5": search()
        case "6": sort_list()
        case "7": stats()
        case "8": stats()
        case "9": best_worst()
        case "0":
            print("Tam biet!")
            break
        case _:
            print("  Lua chon khong hop le!")