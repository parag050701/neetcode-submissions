class Solution:
    def rob(self, nums: List[int]) -> int:
        Aone, Atwo = 0, 0
        Bone, Btwo = 0, 0
        if len(nums) < 2:
            return nums[0]
        A = nums[:len(nums)-1]
        B = nums[1:]
        for i in range(len(A) - 1, -1, -1):
            temp = Aone
            Aone = max(A[i]+Atwo, Aone)
            Atwo = temp
        for i in range(len(B) - 1, -1, -1):
            temp = Bone
            Bone = max(B[i]+Btwo, Bone)
            Btwo = temp
        return max(Aone,Bone)