"""Mục 4.3 và 4.4: danh sách lịch tiêm trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichTiem:
    def __init__(self):
        self.ds_tiem = []              # mã tiêm chủng theo thứ tự đặt trong lịch tiêm
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_tiem(self, ma_tiem):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã tiêm chủng vào cuối danh sách, ghi ("dat", ma_tiem).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_tiem.append(ma_tiem)
        self._lich_su.push(("dat", ma_tiem))
        self._xoa_lam_lai()


    def huy_tiem(self, ma_tiem):
        """Huỷ lần xuất hiện đầu tiên của ma_tiem, ghi ("huy", ma_tiem, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        # HOAN_THIEN
        if ma_tiem not in self.ds_tiem:
            return False

        vi_tri = self.ds_tiem.index(ma_tiem)
        self.ds_tiem.pop(vi_tri)
        self._lich_su.push(("huy", ma_tiem, vi_tri))
        self._xoa_lam_lai()
        return True

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã tiêm chủng.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        # HOAN_THIEN
        if self._lich_su.is_empty():
            return None

        op = self._lich_su.pop()
        loai = op[0]

        if loai == "dat":
            _, ma_tiem = op
            # Xoá phần tử vừa đặt ở cuối danh sách
            if self.ds_tiem and self.ds_tiem[-1] == ma_tiem:
                self.ds_tiem.pop()
            elif ma_tiem in self.ds_tiem:
                self.ds_tiem.remove(ma_tiem)
        elif loai == "huy":
            _, ma_tiem, vi_tri = op
            # Chèn lại đúng vị trí cũ đã huỷ
            self.ds_tiem.insert(vi_tri, ma_tiem)
        else:
            return None

        self._lam_lai.push(op)
        return ma_tiem

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_tiem (không gọi dat_tiem, huy_tiem),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã tiêm chủng. _lam_lai rỗng thì trả None."""
        if self._lam_lai.is_empty():
            return None

        op = self._lam_lai.pop()
        loai = op[0]

        if loai == "dat":
            _, ma_tiem = op
            self.ds_tiem.append(ma_tiem)
        elif loai == "huy":
            _, ma_tiem, vi_tri = op
            if 0 <= vi_tri < len(self.ds_tiem) and self.ds_tiem[vi_tri] == ma_tiem:
                self.ds_tiem.pop(vi_tri)
            elif ma_tiem in self.ds_tiem:
                self.ds_tiem.remove(ma_tiem)
        else:
            return None

        self._lich_su.push(op)
        return ma_tiem
        
