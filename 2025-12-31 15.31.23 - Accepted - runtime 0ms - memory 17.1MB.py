class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        # Round purchaseAmount to nearest multiple of 10
        # When digit is 5, round up (e.g., 5->10, 15->20)
        # This means we add 5 and then floor divide by 10, then multiply by 10
        rounded = ((purchaseAmount + 5) // 10) * 10
        return 100 - rounded