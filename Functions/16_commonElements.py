def commonElements(numbers1, numbers2):
    # common = []
    # for i in numbers1:
    #     for j in numbers2:
    #         if i == j and i not in common:
    #             common.append(i)
    # print("Common elements are: ", common)
    
    # Method 2 - Using Sets
    # common = set(numbers1).intersection(set(numbers2))
    # return list(common)
    
    # Method 3 - Using List Comprehension
    return list(set(i for i in numbers1 if i in numbers2))    

nums1 = list(map(int, input("Enter first list numbers: ").split()))
nums2 = list(map(int, input("Enter second list numbers: ").split()))

# commonElements(nums1, nums2)

print("Common Elements: ", commonElements(nums1, nums2))