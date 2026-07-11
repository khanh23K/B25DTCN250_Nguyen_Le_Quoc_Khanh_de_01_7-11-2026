class Player:
    def __init__(self,id,name,speed_score,technique_score,goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score

        self.average_score = 0
        self.performance_type  = ""

        self.calculate_average()
        self.classify_performance()
    def calculate_average(self):
        self.average_score = (self.speed_score * (30/100) ) + (self.technique_score * (40/100)) + (self.goal_score * (30/100))
    def classify_performance(self):
        if self.average_score >= 8:
            self.performance_type = "Ngôi sao"
        elif self.average_score >= 6.5:
            self.performance_type = "Tốt"
        elif self.average_score >= 5:
            self.performance_type = "Trung bình"
        else:
            self.performance_type = "Dự bị yếu"
class PlayerManager:
    def __init__(self):
       self.players = []
    def add_player(self):
        print("\n===== THÊM NHÂN VIÊN =====")
        new_id = input("Bạn nhập vào id cần thêm vào ").strip().upper()
        check = False
        for player in self.players:
            if new_id == "":
                print("id ko được để trống")
                continue
            if new_id == player.id:
                print("id này đã có từ trước vui lòng nhập lại.")
                check = True
                break
        if not check:
            new_name = input("Nhập tên của bạn: ").strip().upper()
            while True:
                if new_name == "":
                    print("ko đc để trống!!!")
                    continue
                break
            while True:
                new_speed_score = float(input("Nhập điểm tốc độ của bạn: "))    
                if new_speed_score <0 or new_speed_score>10:
                    print("Điểm từ 0 đến 10 !!!")
                    continue
                break
            while True:
                new_technique_score = float(input("Nhập điểm kỹ thuật của bạn: "))
                if new_technique_score <0 or new_technique_score >10:
                    print("Điểm từ 0 đến 10 !!!")
                    continue
                break
            while True:
                new_goal_score = float(input("Nhập điểm ghi bàn của bạn:"))
                if new_goal_score <0 or new_goal_score >10:
                    print("Điểm từ 0 đến 10 !!!")
                    continue
                break
            players = Player(new_id,new_name,new_speed_score,new_technique_score,new_goal_score)
            self.players.append(players)
            print("Thêm mới thành công!!!")
    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ đang rỗng!")
        print("\n================ DANH SÁCH NHÂN VIÊN ================")
        for p in self.players:
            print(f"{p.id:<7} | {p.name:<10} | {p.speed_score:<5} | {p.technique_score:<5} | {p.goal_score:<5} | {p.average_score:<5} | {p.performance_type:<10} ")
    def update_player(self):
        update_id = input("Nhập vào ID cần cập nhật: ").strip().upper()
        check =False
        for up in self.players:
            if up.id != update_id:
                print("Không tìm thấy cầu thủ cần cập nhật!")
                check = False
                continue
            if not check :
                print("\n===== CẬP NHẬT NHÂN VIÊN =====")  
                up.speed_score = float(input("Cập nhật điểm tốc độ mới của bạn: "))
                up.technique_score  = float(input("Cập nhật điểm kĩ thuật mới của bạn: "))
                up.goal_score  = float(input("Cập nhật điểm ghi bàn mới của bạn: "))

                up.calculate_average()
                up.classify_performance()
                print("Cập nhật thành công!")
                return
        print("Không tìm thấy nhân viên!")
    def delete_player(self):
        delete_id = input("Nhập id cần xóa: ").strip().upper()
        check = False
        for delete in self.players:
            if delete.id != delete_id:
                print("Không tìm thấy cầu thủ cần xóa!")
                check = True
                continue
            if not check:
                choice = input("Bạn có muốn xóa nhân viên này ko(Y/N):").strip().upper()
                check = True
                if choice == "Y":
                    self.players.remove(delete)
                elif choice !="N":
                    print("hiển thị đã hủy thao tác!")
                return
        if not check:
            print("ko tìm thấy nhân viên!!!")
    def search_player(self):
        keyword = input("Nhập tên bạn muốn tìm: ").strip().upper()
        check = False
        for emp in self.players:
            if keyword in emp.name:
                print(f"{emp.id:<7} | {emp.name:<10} | {emp.speed_score:<5} | {emp.technique_score:<5} | {emp.goal_score:<5} | {emp.average_score:<5} | {emp.performance_type:<10} ")
                check = True
        if not check:
            print("Không tìm thấy cầu thủ phù hợp!")

def main():
    player = PlayerManager()
    while True:
        choice = input('''================ MENU ================
    1. Hiển thị danh sách cầu thủ
    2. Thêm cầu thủ mới
    3. Cập nhật thông tin cầu thủ
    4. Xóa cầu thủ
    5. Tìm kiếm cầu thủ
    6. Thoát
    =====================================
    Nhập lựa chọn của bạn: ''')
        match choice:
            case "1":
                player.show_all()
            case "2":
                player.add_player()
            case "3":
                player.update_player()
            case "4":
                player.delete_player()
            case "5":
                player.search_player()
            case "6":
                print("Cảm ơn đã sử dụng ứng dụng của chúng tôi")
                break
            case _:
                print("Lỗi yêu cầu nhập lại")
if __name__ == "__main__":
    main()
    