# Author: Caitlyn Hawkins
# GitHub username: CHawkins123
# Date: 8/6/25
# Description: Function reverses the order
#              of elements in a list by
#              swapping values in place

def reverse_list(vals):
    """
    Reverses the elements of the list in place.

    :param vals: A list of values to reverse

    :return: none
    """
    left = 0
    right = len(vals) - 1

    while left < right:
# Swap elements at the left and right indexes
        temp = vals[left]
        vals[left] = vals[right]
        vals[right] = temp

        left += 1
        right -= 1