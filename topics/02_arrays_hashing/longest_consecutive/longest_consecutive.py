# Return the length of the longest run x, x+1, x+2, ... whose values all occur in nums.
# Duplicates count once; an empty list gives 0.
def longestConsecutive(nums: list[int]) -> int:
    # TODO: implement

    s = set(nums)

    # a value x can only start the run if x - 1 is not present

    longest_run = 0

    for n in nums:
        
        if n - 1 not in s:
            cur_run_length = 0
            # can start the run
            # check how long run is starting here
            # if it is longer than longest_run update it
            current = n
            while current in s:
                cur_run_length += 1
                current += 1
            
            longest_run = max(longest_run, cur_run_length)
        

    return longest_run
