import unittest

from sales import total


class TotalTest(unittest.TestCase):
    # 空のリストを渡すと、合計は 0 になることを確認する
    def test_empty_list_returns_zero(self):
        self.assertEqual(total([]), 0)

    # 売り上げが1件だけのとき、その金額がそのまま返ることを確認する
    def test_single_sale_returns_its_amount(self):
        self.assertEqual(total([{"金額": 1000}]), 1000)

    # 複数件の金額が正しく足し合わされることを確認する (1000 + 2000 = 3000)
    def test_multiple_sales_are_summed(self):
        sales = [{"金額": 1000}, {"金額": 2000}]
        self.assertEqual(total(sales), 3000)

    # 件数が多い場合でも全件が合計に含まれることを確認する (100 × 10件 = 1000)
    def test_many_sales_are_summed(self):
        sales = [{"金額": 100} for _ in range(10)]
        self.assertEqual(total(sales), 1000)

    # 金額が 0 の売り上げが混ざっていても、合計に影響しないことを確認する
    def test_zero_amounts_do_not_affect_total(self):
        sales = [{"金額": 0}, {"金額": 500}, {"金額": 0}]
        self.assertEqual(total(sales), 500)

    # マイナスの金額をそのまま足すことを確認する (1000 + (-300) = 700)
    # ※返品などの業務ルールを検証するものではなく、現在の実装の単純な合計動作の確認
    def test_negative_amounts_are_summed_as_is(self):
        sales = [{"金額": 1000}, {"金額": -300}]
        self.assertEqual(total(sales), 700)

    # total() が引数のリストや辞書を書き換えないことを確認する
    def test_input_list_is_not_modified(self):
        sales = [{"金額": 1000}, {"金額": 2000}]
        total(sales)
        self.assertEqual(sales, [{"金額": 1000}, {"金額": 2000}])


if __name__ == "__main__":
    unittest.main()
