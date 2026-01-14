class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        # Round to nearest multiple of 10 (5 always rounds up)
        remainder = purchaseAmount % 10
        if remainder >= 5:
            rounded = purchaseAmount + (10 - remainder)
        else:
            rounded = purchaseAmount - remainder
        return 100 - rounded