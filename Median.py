def find_median_sorted_arrays(arr1, arr2):
   
    if len(arr1) > len(arr2):
        arr1, arr2 = arr2, arr1
    x, y = len(arr1), len(arr2)
    low, high = 0, x

    while low <= high:
        
        partition_x = (low + high) // 2
        partition_y = (x + y + 1) // 2 - partition_x

        max_left_x = float('-inf') if partition_x == 0 else arr1[partition_x - 1]
        min_right_x = float('inf') if partition_x == x else arr1[partition_x]
        max_left_y = float('-inf') if partition_y == 0 else arr2[partition_y - 1]
        min_right_y = float('inf') if partition_y == y else arr2[partition_y]

        if max_left_x <= min_right_y and max_left_y <= min_right_x:
            if (x + y) % 2 == 0:
                left_max = max(max_left_x, max_left_y)
                right_min = min(min_right_x, min_right_y)
                return (left_max + right_min) / 2
            else:
                return max(max_left_x, max_left_y)
        elif max_left_x > min_right_y:
            high = partition_x - 1
        else:
            low = partition_x + 1

nums1 = [1, 3]
nums2 = [2]
print(find_median_sorted_arrays(nums1, nums2)) 
