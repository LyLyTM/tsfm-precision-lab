import unittest
from fractions import Fraction

from tsfm_precision_lab import (
    PUBLIC_MODELS, PUBLIC_FAIL_BEFORE, PUBLIC_FAIL_AFTER,
    OWN_TRANSFORMER_BEFORE, OWN_TRANSFORMER_AFTER,
    PREDICTED_IMPROVE, SELECTIVE_SAFE,
    TOTO_SELECTIVE_FAIL, TOTO_ALWAYS_FAIL, SIGNAL_TYPES,
    range_width, mean_bounds, min_relative_cut, failure_ratio,
    relative_cut, wilson, prob_at_least, rounding_interval,
    extra_failures_per,
)


class TestRanges(unittest.TestCase):
    def test_widths(self):
        self.assertEqual(range_width(PUBLIC_FAIL_BEFORE), 45)
        self.assertEqual(range_width(PUBLIC_FAIL_AFTER), 26)

    def test_mean_bounds_before(self):
        lo, hi = mean_bounds(PUBLIC_MODELS, *PUBLIC_FAIL_BEFORE)
        self.assertEqual(lo, Fraction(105, 2))   # 52,5%
        self.assertEqual(hi, Fraction(185, 2))   # 92,5%

    def test_mean_bounds_after(self):
        lo, hi = mean_bounds(PUBLIC_MODELS, *PUBLIC_FAIL_AFTER)
        self.assertEqual(lo, Fraction(22, 9))    # ~2,44%
        self.assertEqual(hi, Fraction(230, 9))   # ~25,56%

    def test_mean_bounds_overlap_free(self):
        # Ngay cả trung bình xấu nhất sau lọc vẫn dưới trung bình tốt
        # nhất trước lọc: cải thiện trung bình là chắc chắn.
        _, hi_after = mean_bounds(PUBLIC_MODELS, *PUBLIC_FAIL_AFTER)
        lo_before, _ = mean_bounds(PUBLIC_MODELS, *PUBLIC_FAIL_BEFORE)
        self.assertLess(hi_after, lo_before)


class TestUnpairedEndpoints(unittest.TestCase):
    def test_worst_after_model_min_cut(self):
        # Model còn 27% sau lọc từng ở >=50% trước: cắt >=46% tương đối.
        self.assertEqual(min_relative_cut(Fraction(50), Fraction(27)),
                         Fraction(23, 50))

    def test_best_after_model_min_cut(self):
        self.assertEqual(min_relative_cut(Fraction(50), Fraction(1)),
                         Fraction(49, 50))

    def test_worst_before_model_min_cut(self):
        # Model 95% trước lọc xuống <=27%: cắt >=68/95 ~71,6%.
        self.assertEqual(min_relative_cut(Fraction(95), Fraction(27)),
                         Fraction(68, 95))


class TestOwnTransformer(unittest.TestCase):
    def test_ratio_240x(self):
        self.assertEqual(failure_ratio(OWN_TRANSFORMER_BEFORE,
                                       OWN_TRANSFORMER_AFTER), 240)

    def test_relative_cut(self):
        self.assertEqual(relative_cut(OWN_TRANSFORMER_BEFORE,
                                      OWN_TRANSFORMER_AFTER),
                         Fraction(239, 240))

    def test_better_than_all_public_before(self):
        self.assertLess(OWN_TRANSFORMER_BEFORE, PUBLIC_FAIL_BEFORE[0])
        self.assertEqual(PUBLIC_FAIL_BEFORE[0] - OWN_TRANSFORMER_BEFORE, 26)

    def test_public_after_vs_own_after(self):
        self.assertEqual(failure_ratio(PUBLIC_FAIL_AFTER[0],
                                       OWN_TRANSFORMER_AFTER), 10)
        self.assertEqual(failure_ratio(PUBLIC_FAIL_AFTER[1],
                                       OWN_TRANSFORMER_AFTER), 270)

    def test_rounding_widens_ratio(self):
        # 24% làm tròn tới nguyên, 0,1% tới 0,1: tỉ lệ 240x thật ra nằm
        # trong [23,5/0,15 ; 24,5/0,05) ~ [156,7 ; 490).
        lo_b, hi_b = rounding_interval(Fraction(24), Fraction(1))
        lo_a, hi_a = rounding_interval(Fraction(1, 10), Fraction(1, 10))
        self.assertEqual(lo_b / hi_a, Fraction(470, 3))
        self.assertEqual(hi_b / lo_a, 490)


class TestSmallCounts(unittest.TestCase):
    def test_predicted_fraction(self):
        k, n = PREDICTED_IMPROVE
        self.assertEqual(Fraction(k, n), Fraction(48, 49))
        lo, hi = wilson(k, n)
        self.assertAlmostEqual(lo, 0.8931, places=3)
        self.assertAlmostEqual(hi, 0.9964, places=3)

    def test_predicted_toy_binomial(self):
        # Đồ chơi: độ chính xác thật 90% vẫn cho >=48/49 với P~3,7%;
        # 95% cho P~29,0%.
        self.assertAlmostEqual(float(prob_at_least(48, 49, Fraction(9, 10))),
                               0.0369, places=3)
        self.assertAlmostEqual(float(prob_at_least(48, 49, Fraction(19, 20))),
                               0.2899, places=3)

    def test_selective_fraction(self):
        k, n = SELECTIVE_SAFE
        self.assertEqual(Fraction(k, n), Fraction(89, 90))
        lo, hi = wilson(k, n)
        self.assertAlmostEqual(lo, 0.9397, places=3)
        self.assertAlmostEqual(hi, 0.9980, places=3)

    def test_selective_toy_binomial(self):
        self.assertAlmostEqual(float(prob_at_least(89, 90, Fraction(19, 20))),
                               0.0567, places=3)

    def test_cases_per_signal_type(self):
        self.assertEqual(Fraction(PREDICTED_IMPROVE[1], SIGNAL_TYPES),
                         Fraction(49, 5))


class TestTotoTradeoff(unittest.TestCase):
    def test_fourteen_x(self):
        self.assertEqual(failure_ratio(TOTO_SELECTIVE_FAIL,
                                       TOTO_ALWAYS_FAIL), 14)

    def test_extra_per_1000(self):
        self.assertEqual(extra_failures_per(TOTO_SELECTIVE_FAIL,
                                            TOTO_ALWAYS_FAIL), 130)


if __name__ == "__main__":
    unittest.main()
