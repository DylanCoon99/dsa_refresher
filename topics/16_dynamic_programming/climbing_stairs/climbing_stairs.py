# Number of distinct ways to climb n steps taking 1 or 2 at a time.
def climbStairs(n: int) -> int:
    # TODO: implement

    # to get to step n you could have come from step n - 1 or n - 2
    # result_n = result_n-2 + result_n-1

    result = [0 for i in range(n)]

    for i in range(n):
        if i == 0 or i == 1:
            result[i] = i + 1
        else:
            result[i] = result[i - 1] + result[i - 2]


    return result[n - 1]
