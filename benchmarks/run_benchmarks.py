"""In các bảng kiểm chứng số học cho abstract arXiv:2612.44540."""
from fractions import Fraction
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tsfm_precision_lab import *  # noqa: F401,F403
from tsfm_precision_lab import (
    PUBLIC_MODELS, PUBLIC_FAIL_BEFORE, PUBLIC_FAIL_AFTER,
    OWN_TRANSFORMER_BEFORE, OWN_TRANSFORMER_AFTER,
    PREDICTED_IMPROVE, SELECTIVE_SAFE, TOTO_SELECTIVE_FAIL,
    TOTO_ALWAYS_FAIL, SIGNAL_TYPES, range_width, mean_bounds,
    min_relative_cut, failure_ratio, relative_cut, wilson,
    prob_at_least, rounding_interval, extra_failures_per,
)


def pct(fr):
    return f"{float(fr):.2f}%"


print("== 1. Khoảng thất bại 18 foundation model công khai ==")
for label, rng in (("trước lọc", PUBLIC_FAIL_BEFORE),
                   ("sau lọc  ", PUBLIC_FAIL_AFTER)):
    lo, hi = mean_bounds(PUBLIC_MODELS, *rng)
    print(f"{label}: {rng[0]}-{rng[1]}% (rộng {range_width(rng)} điểm), "
          f"trung bình qua 18 model trong [{pct(lo)}, {pct(hi)}]")

print("\n== 2. Đầu mút không ghép cặp: mức cắt tối thiểu chắc chắn ==")
print("model còn 27% sau lọc:", pct(min_relative_cut(Fraction(50), Fraction(27)) * 100))
print("model đạt 1% sau lọc :", pct(min_relative_cut(Fraction(50), Fraction(1)) * 100))
print("model 95% trước lọc  :", pct(min_relative_cut(Fraction(95), Fraction(27)) * 100))

print("\n== 3. Transformer tự huấn luyện ==")
print(f"{OWN_TRANSFORMER_BEFORE}% -> {float(OWN_TRANSFORMER_AFTER)}%: "
      f"giảm {failure_ratio(OWN_TRANSFORMER_BEFORE, OWN_TRANSFORMER_AFTER)}x, "
      f"cắt {pct(relative_cut(OWN_TRANSFORMER_BEFORE, OWN_TRANSFORMER_AFTER) * 100)}")
lo_b, hi_b = rounding_interval(Fraction(24), Fraction(1))
lo_a, hi_a = rounding_interval(Fraction(1, 10), Fraction(1, 10))
print(f"tính cả làm tròn, tỉ lệ trong [{float(lo_b / hi_a):.1f}x, {float(hi_b / lo_a):.0f}x)")

print("\n== 4. Đếm nhỏ: 48/49 và 89/90 ==")
for k, n in (PREDICTED_IMPROVE, SELECTIVE_SAFE):
    lo, hi = wilson(k, n)
    print(f"{k}/{n} = {pct(Fraction(k, n) * 100)}, Wilson 95% "
          f"[{lo * 100:.1f}%, {hi * 100:.1f}%]")
for p in (Fraction(4, 5), Fraction(9, 10), Fraction(19, 20)):
    print(f"đồ chơi nhị thức p={float(p):.2f}: P(>=48/49)="
          f"{float(prob_at_least(48, 49, p)) * 100:.2f}%, "
          f"P(>=89/90)={float(prob_at_least(89, 90, p)) * 100:.2f}%")
print(f"49 ca / {SIGNAL_TYPES} loại tín hiệu = "
      f"{float(Fraction(49, SIGNAL_TYPES)):.1f} ca/loại (phân bổ không nêu)")

print("\n== 5. Toto 2.0: giá của chọn lọc ==")
print(f"luôn lọc {TOTO_ALWAYS_FAIL}% vs chọn lọc {TOTO_SELECTIVE_FAIL}%: "
      f"{failure_ratio(TOTO_SELECTIVE_FAIL, TOTO_ALWAYS_FAIL)}x thất bại, "
      f"+{extra_failures_per(TOTO_SELECTIVE_FAIL, TOTO_ALWAYS_FAIL)} "
      f"thất bại/1.000 chuỗi gần xác định")
