import unittest
from fractions import Fraction

from jvt import metrics


def pairs(both_yes, label_only, verdict_only, both_no):
    return (
        [(True, True)] * both_yes + [(True, False)] * label_only
        + [(False, True)] * verdict_only + [(False, False)] * both_no
    )


class Majority(unittest.TestCase):
    def test_ignores_invalid_answers(self):
        self.assertIs(metrics.majority([True, None, True, False, None]), True)
        self.assertIs(metrics.majority([False]), False)

    def test_tie_or_nothing_is_no_verdict(self):
        self.assertIsNone(metrics.majority([True, False, None]))
        self.assertIsNone(metrics.majority([None, None]))
        self.assertIsNone(metrics.majority([]))


class Counts(unittest.TestCase):
    def test_each_rate_uses_its_own_denominator(self):
        data = pairs(both_yes=3, label_only=1, verdict_only=2, both_no=4)
        self.assertEqual(metrics.agreement(data), (7, 10))
        self.assertEqual(metrics.false_accepts(data), (2, 6))
        self.assertEqual(metrics.false_rejects(data), (1, 4))


class Kappa(unittest.TestCase):
    def test_worked_by_hand(self):
        # n = 50, p_o = 35/50 = 0.7, p_e = 0.5 * 0.6 + 0.5 * 0.4 = 0.5, kappa = 0.2 / 0.5
        self.assertAlmostEqual(metrics.cohen_kappa(pairs(20, 5, 10, 15)), 0.4)

    def test_same_agreement_but_other_marginals(self):
        # p_o = 0.6 in both. p_e = 0.6 * 0.7 + 0.4 * 0.3 = 0.54 and 0.6 * 0.3 + 0.4 * 0.7 = 0.46.
        self.assertAlmostEqual(metrics.cohen_kappa(pairs(45, 15, 25, 15)), 0.06 / 0.46)
        self.assertAlmostEqual(metrics.cohen_kappa(pairs(25, 35, 5, 35)), 0.14 / 0.54)

    def test_limits(self):
        self.assertEqual(metrics.cohen_kappa(pairs(4, 0, 0, 6)), 1)
        self.assertEqual(metrics.cohen_kappa(pairs(0, 5, 5, 0)), -1)

    def test_judge_that_accepts_everything_has_zero(self):
        self.assertEqual(metrics.cohen_kappa(pairs(4, 0, 6, 0)), 0)

    def test_not_defined(self):
        self.assertIsNone(metrics.cohen_kappa([]))
        self.assertIsNone(metrics.cohen_kappa(pairs(5, 0, 0, 0)))


class Wilson(unittest.TestCase):
    def test_solves_its_defining_equation(self):
        # The limits are the p for which (observed - p)^2 = z^2 p (1 - p) / n.
        z = 1.959963984540054
        for successes, n in ((1, 9), (6, 60), (15, 60), (59, 60)):
            for p in metrics.wilson(successes, n):
                self.assertAlmostEqual((successes / n - p) ** 2, z * z * p * (1 - p) / n)

    def test_zero_and_all(self):
        # For 0 of n the upper limit is z^2 / (n + z^2).
        low, high = metrics.wilson(0, 9)
        self.assertEqual(low, 0)
        self.assertAlmostEqual(high, 3.841458820694124 / 12.841458820694124)
        low, high = metrics.wilson(9, 9)
        self.assertAlmostEqual(low, 9 / 12.841458820694124)
        self.assertEqual(high, 1)

    def test_no_data(self):
        self.assertIsNone(metrics.wilson(0, 0))


class McNemar(unittest.TestCase):
    def test_by_hand(self):
        self.assertEqual(metrics.mcnemar_exact(0, 6), 2 / 64)
        self.assertEqual(metrics.mcnemar_exact(5, 0), 2 / 32)
        # n = 5, at most 1: (1 + 5) / 32, doubled
        self.assertEqual(metrics.mcnemar_exact(1, 4), float(Fraction(12, 32)))

    def test_no_difference(self):
        self.assertEqual(metrics.mcnemar_exact(0, 0), 1)
        self.assertEqual(metrics.mcnemar_exact(3, 3), 1)


class PairDisagreement(unittest.TestCase):
    def test_share_of_differing_pairs(self):
        # 3 accepts and 2 rejects: 6 of the 10 pairs differ.
        self.assertAlmostEqual(metrics.pair_disagreement([True, True, False, True, False]), 0.6)
        self.assertEqual(metrics.pair_disagreement([True, True, None]), 0)
        self.assertIsNone(metrics.pair_disagreement([True, None]))


class SingleAnswer(unittest.TestCase):
    def test_every_solution_counts_the_same(self):
        # 1 of 2 valid answers wrong, 0 of 4 wrong, none valid: the mean of 1/2 and 0.
        answers = [[True, False, None], [False] * 4, [None]]
        self.assertEqual(metrics.single_answer_error(False, answers), 0.25)
        self.assertEqual(metrics.single_answer_error(True, answers), 0.75)
        self.assertIsNone(metrics.single_answer_error(True, [[None], []]))


class Bootstrap(unittest.TestCase):
    @staticmethod
    def share(sample):
        successes, n = metrics.agreement(sample)
        return successes / n

    def test_same_seed_same_interval(self):
        clusters = [pairs(1, 1, 0, 1), pairs(2, 0, 1, 2), pairs(1, 0, 0, 3)] * 4
        first = metrics.cluster_bootstrap(clusters, self.share, draws=500)
        self.assertEqual(first, metrics.cluster_bootstrap(clusters, self.share, draws=500))
        self.assertLess(first[0], self.share([p for c in clusters for p in c]))
        self.assertGreater(first[1], self.share([p for c in clusters for p in c]))

    def test_whole_problems_are_resampled(self):
        # Ten problems, each all right or all wrong. The interval must be wider than Wilson on 50 "independent" pairs.
        clusters = [pairs(5, 0, 0, 0)] * 5 + [pairs(0, 5, 0, 0)] * 5
        low, high = metrics.cluster_bootstrap(clusters, self.share, draws=2000)
        wilson_low, wilson_high = metrics.wilson(25, 50)
        self.assertGreater(high - low, 1.5 * (wilson_high - wilson_low))

    def test_mostly_undefined_statistic(self):
        self.assertIsNone(metrics.cluster_bootstrap([pairs(5, 0, 0, 0)] * 10, metrics.cohen_kappa, draws=50))


if __name__ == "__main__":
    unittest.main()
