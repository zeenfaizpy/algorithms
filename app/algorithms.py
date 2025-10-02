

def first_algorithm(nums: list[int | float]):
    """
    Sorts a list of numbers (integers or floats).
    Args:
        nums (list[int | float]): A list of numbers to be sorted.
    Returns:
        list[int | float]: A new list containing the sorted elements in ascending order.
    """
    n = len(nums)
    for i in range(n-1):
        swap = False
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swap = True
        if not swap:
            break
    return nums


def second_algorithm(n: int):
    """
    Generates the first n terms of sequence.
    Args:
        n (int): The number of terms
    Returns:
        list[int]: A list contains a sequence of numbers
    """
    FIXED_NUMS = [0, 1]
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    else:
        while len(FIXED_NUMS) < n:
            FIXED_NUMS.append(FIXED_NUMS[-1] + FIXED_NUMS[-2])
    
        return FIXED_NUMS[:n]


if __name__ == "__main__":
    # nums = [100, 87, 12, 1, 12, 4, 10, 200, 300, 187]
    # print("nums = ", nums)
    # new_nums = first_algorithm(nums)
    # print("new_nums =", new_nums)

    # nums = second_algorithm(8)
    # print(nums)
    pass