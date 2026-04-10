# nhansu.py
import sqlite3
from sqlite3 import Error
import datetime

DB_FILE = "nhansu.db"

def create_connection(db_file):
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except Error as e:
        print("Lỗi kết nối DB:", e)
        return None

def create_table(conn):
    sql = """
    CREATE TABLE IF NOT EXISTS nhansu (
        cccd TEXT PRIMARY KEY,
        hoten TEXT NOT NULL,
        ngaysinh TEXT,
        gioitinh TEXT,
        diachi TEXT
    );
    """
    try:
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
    except Error as e:
        print("Lỗi tạo bảng:", e)

def valid_date(date_text):
    if not date_text:
        return True
    try:
        datetime.datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def add_person(conn):
    cccd = input("Nhập số CCCD: ").strip()
    if not cccd:
        print("CCCD không được để trống.")
        return
    hoten = input("Họ và tên: ").strip()
    ngaysinh = input("Ngày sinh (YYYY-MM-DD) hoặc để trống: ").strip()
    if not valid_date(ngaysinh):
        print("Ngày sinh không đúng định dạng.")
        return
    gioitinh = input("Giới tính: ").strip()
    diachi = input("Địa chỉ thường trú: ").strip()

    try:
        sql = "INSERT INTO nhansu(cccd, hoten, ngaysinh, gioitinh, diachi) VALUES (?, ?, ?, ?, ?)"
        cur = conn.cursor()
        cur.execute(sql, (cccd, hoten, ngaysinh, gioitinh, diachi))
        conn.commit()
        print("Thêm nhân sự thành công.")
    except sqlite3.IntegrityError:
        print("Lỗi: CCCD đã tồn tại.")
    except Error as e:
        print("Lỗi khi thêm:", e)

def edit_person(conn):
    cccd = input("Nhập số CCCD của nhân sự cần sửa: ").strip()
    cur = conn.cursor()
    cur.execute("SELECT * FROM nhansu WHERE cccd = ?", (cccd,))
    row = cur.fetchone()
    if not row:
        print("Không tìm thấy nhân sự với CCCD này.")
        return

    print("Để trống nếu không muốn thay đổi trường đó.")
    hoten = input(f"Họ và tên [{row[1]}]: ").strip() or row[1]
    ngaysinh = input(f"Ngày sinh [{row[2]}] (YYYY-MM-DD): ").strip() or row[2]
    if not valid_date(ngaysinh):
        print("Ngày sinh không đúng định dạng.")
        return
    gioitinh = input(f"Giới tính [{row[3]}]: ").strip() or row[3]
    diachi = input(f"Địa chỉ [{row[4]}]: ").strip() or row[4]

    try:
        sql = "UPDATE nhansu SET hoten = ?, ngaysinh = ?, gioitinh = ?, diachi = ? WHERE cccd = ?"
        cur.execute(sql, (hoten, ngaysinh, gioitinh, diachi, cccd))
        conn.commit()
        print("Cập nhật thành công.")
    except Error as e:
        print("Lỗi khi cập nhật:", e)

def delete_person(conn):
    cccd = input("Nhập số CCCD của nhân sự cần xóa: ").strip()
    confirm = input(f"Bạn có chắc muốn xóa nhân sự CCCD={cccd}? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Hủy xóa.")
        return
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM nhansu WHERE cccd = ?", (cccd,))
        conn.commit()
        if cur.rowcount == 0:
            print("Không tìm thấy nhân sự để xóa.")
        else:
            print("Xóa thành công.")
    except Error as e:
        print("Lỗi khi xóa:", e)

def list_people(conn):
    cur = conn.cursor()
    cur.execute("SELECT cccd, hoten, ngaysinh, gioitinh, diachi FROM nhansu ORDER BY hoten")
    rows = cur.fetchall()
    if not rows:
        print("Danh sách nhân sự trống.")
        return
    print("-" * 80)
    print(f"{'CCCD':15}{'Họ và tên':25}{'Ngày sinh':12}{'Giới tính':10}{'Địa chỉ'}")
    print("-" * 80)
    for r in rows:
        print(f"{r[0]:15}{r[1]:25}{(r[2] or ''):12}{(r[3] or ''):10}{(r[4] or '')}")
    print("-" * 80)

def search_people(conn):
    print("Tìm kiếm theo: 1. CCCD  2. Tên  3. Địa chỉ")
    choice = input("Chọn 1/2/3: ").strip()
    cur = conn.cursor()
    if choice == '1':
        key = input("Nhập số CCCD cần tìm: ").strip()
        cur.execute("SELECT * FROM nhansu WHERE cccd = ?", (key,))
    elif choice == '2':
        key = input("Nhập tên hoặc một phần tên: ").strip()
        cur.execute("SELECT * FROM nhansu WHERE hoten LIKE ?", ('%'+key+'%',))
    elif choice == '3':
        key = input("Nhập địa chỉ hoặc một phần địa chỉ: ").strip()
        cur.execute("SELECT * FROM nhansu WHERE diachi LIKE ?", ('%'+key+'%',))
    else:
        print("Lựa chọn không hợp lệ.")
        return

    rows = cur.fetchall()
    if not rows:
        print("Không tìm thấy kết quả.")
        return
    print("-" * 80)
    for r in rows:
        print(f"CCCD: {r[0]}")
        print(f"Họ và tên: {r[1]}")
        print(f"Ngày sinh: {r[2]}")
        print(f"Giới tính: {r[3]}")
        print(f"Địa chỉ: {r[4]}")
        print("-" * 80)

def main():
    conn = create_connection(DB_FILE)
    if conn is None:
        print("Không thể kết nối tới database.")
        return
    create_table(conn)

    while True:
        print("\n=== QUẢN LÝ NHÂN SỰ ===")
        print("1. Thêm mới nhân sự")
        print("2. Sửa thông tin nhân sự")
        print("3. Xóa nhân sự")
        print("4. Xem danh sách nhân sự")
        print("5. Tìm kiếm nhân sự")
        print("0. Thoát")
        choice = input("Chọn chức năng: ").strip()
        if choice == '1':
            add_person(conn)
        elif choice == '2':
            edit_person(conn)
        elif choice == '3':
            delete_person(conn)
        elif choice == '4':
            list_people(conn)
        elif choice == '5':
            search_people(conn)
        elif choice == '0':
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

    conn.close()

if __name__ == "__main__":
    main()
