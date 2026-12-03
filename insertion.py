def insertion_sort(nums):
    n = len(nums)
    counter = 0
    for i in range(1,n):
        key = nums[i]
        j = i-1
        while j >= 0 and nums[j] > key:
            nums[j+1] = nums[j]
            j -= 1
            counter += 1
        nums[j+1] = key
    print(counter)
    print(nums)
prices = [250, 100, 500, 75, 300, 150, 50]
insertion_sort(prices)