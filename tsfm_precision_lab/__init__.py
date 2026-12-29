"""Kiểm chứng số học chính xác (Fraction) các con số trong abstract
arXiv:2612.44540 — "Limited Relative Precision in Time Series Foundation
Models" (Yusuf Talha Başak, Yusuf Faruk Güldemir, Yousef Alkhanafseh,
Ahmad Burak Ercan, nộp 28/12/2026).

Chỉ đọc abstract (bản tái đăng kèm mã arXiv); không tái lập 18 foundation
model, transformer tự huấn luyện hay phương pháp Burg. Mọi mô hình đồ chơi
đều ghi rõ là đồ chơi.
"""

from fractions import Fraction
import math

# --- Số liệu gốc từ abstract (phần trăm) ---
PUBLIC_MODELS = 18
PUBLIC_FAIL_BEFORE = (Fraction(50), Fraction(95))   # khoảng qua 18 model
PUBLIC_FAIL_AFTER = (Fraction(1), Fraction(27))     # sau bộ lọc tuyến tính ngắn
OWN_TRANSFORMER_BEFORE = Fraction(24)
OWN_TRANSFORMER_AFTER = Fraction(1, 10)            # 0,1%
PREDICTED_IMPROVE = (48, 49)                        # dự đoán đúng cải thiện bước đầu
SELECTIVE_SAFE = (89, 90)                           # loại trừ được tăng sai số 5%
TOTO_SELECTIVE_FAIL = Fraction(14)
TOTO_ALWAYS_FAIL = Fraction(1)
SIGNAL_TYPES = 5  # pulse, breathing, tides, ground motion, simulated chaos


def range_width(rng):
    return rng[1] - rng[0]


def mean_bounds(n, lo, hi):
    """Trung bình qua n model khi chỉ biết min=lo, max=hi (cả hai đều đạt).

    Cận dưới: n-1 model ở lo, 1 model ở hi. Cận trên: ngược lại.
    """
    low = ((n - 1) * lo + hi) / n
    high = (lo + (n - 1) * hi) / n
    return low, high


def min_relative_cut(before_min, after_value):
    """Mức cắt tương đối tối thiểu của một model đạt `after_value` sau lọc,
    khi tỉ lệ thất bại trước lọc của nó ít nhất `before_min` (ghép cặp
    trước/sau từng model không được abstract nêu)."""
    return (before_min - after_value) / before_min


def failure_ratio(before, after):
    """before/after: thất bại giảm bao nhiêu lần."""
    return before / after


def relative_cut(before, after):
    return (before - after) / before


def wilson(k, n, z=1.959964):
    """Khoảng Wilson 95% cho tỉ lệ k/n (đồ chơi thống kê, mẫu độc lập)."""
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def prob_at_least(k, n, p):
    """Đồ chơi nhị thức: P(X >= k) với X ~ Bin(n, p), tính chính xác bằng
    Fraction khi p là Fraction."""
    total = Fraction(0)
    for i in range(k, n + 1):
        total += Fraction(math.comb(n, i)) * p ** i * (1 - p) ** (n - i)
    return total


def rounding_interval(value, step):
    """Khoảng giá trị thật tương thích với số đã làm tròn tới bội của step
    (nửa mở [value-step/2, value+step/2))."""
    return value - step / 2, value + step / 2


def extra_failures_per(selective, always, per=1000):
    """Số thất bại thêm trên `per` chuỗi khi dùng chọn lọc thay vì luôn lọc."""
    return (selective - always) / 100 * per
