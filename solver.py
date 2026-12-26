from typing import Callable, List, Optional

class QueensSolver:
    """وضعیت صفحه و تنظیمات جستجو را کنار هم نگه می‌دارد."""

    def __init__(self, size: int = 8) -> None:
        if size < 1:
            raise ValueError("اندازه صفحه باید بزرگ‌تر از صفر باشه.")
        self.size = size
        self.on_step: Optional[Callable[[str], None]] = None
        self.on_solution: Optional[Callable[[List[int]], None]] = None
        self.find_all = False
        self.reset_board()

    def reset_board(self) -> None:
        """چون صفر شماره اولین ستون است، سطر خالی را با منفی یک نشان می‌دهیم."""
        self.queens = [-1] * self.size
        self.count = 0

    def is_safe(self, row: int, col: int) -> bool:
        """بررسی می‌کند که آیا خانه انتخابی از حمله وزیرهای سطرهای قبلی در امان است."""
        for i in range(row):
            if self.queens[i] == col:
                return False
            # در حرکت قطری، فاصله افقی و عمودی برابر است.
            # با گرفتن قدر مطلق، هر دو جهت قطر را بررسی می‌کنیم.
            if abs(self.queens[i] - col) == abs(i - row):
                return False
        return True

    def solve_n_queens(
        self,
        find_all: bool = False,
        on_step: Optional[Callable[[str], None]] = None,
        on_solution: Optional[Callable[[List[int]], None]] = None,
    ) -> int:
        """جستجو را از نو شروع می‌کند و تعداد جواب‌ها را برمی‌گرداند.

        در حالت پیش‌فرض، جستجو با پیدا شدن اولین جواب متوقف می‌شود.
        """
        self.reset_board()
        self.find_all = find_all
        self.on_step = on_step
        self.on_solution = on_solution
        self.backtrack(0)
        return self.count

    def backtrack(self, row: int) -> bool:
        """فقط وقتی کل جستجو باید متوقف شود، مقدار True برمی‌گرداند."""
        # هر سطر قبلی دقیقاً یک وزیر دارد و هیچ دو وزیری همدیگر را تهدید نمی‌کنند.
        if row == self.size:
            self.count += 1
            if self.on_solution:
                self.on_solution(self.queens.copy())
            return not self.find_all

        for col in range(self.size):
            if self.on_step:
                self.on_step(f"داریم ستون {col + 1} رو در سطر {row + 1} امتحان می‌کنیم.")

            if not self.is_safe(row, col):
                if self.on_step:
                    self.on_step("این خونه امن نیست. یک وزیر از همون ستون یا قطر تهدیدش می‌کنه.")
                continue

            self.queens[row] = col
            if self.on_step:
                self.on_step("این خونه امنه. وزیر رو اینجا گذاشتیم.")

            if self.backtrack(row + 1):
                return True  # اولین جواب را روی صفحه نگه می‌داریم.

            # قبل از امتحان کردن ستون بعدی، وزیر این سطر را برمی‌داریم.
            self.queens[row] = -1
            if self.on_step:
                self.on_step(f"عقب‌گرد کردیم و وزیر رو از سطر {row + 1}، "
                             f"ستون {col + 1} برداشتیم.")

        if self.on_step:
            self.on_step(f"توی سطر {row + 1} دیگه خونه‌ای برای امتحان کردن نمونده.")
        return False
