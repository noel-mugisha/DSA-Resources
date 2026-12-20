# This question is about finding the maximum number of consecutive ones after fliping a zero. We are only allowed to flip a zero once
# Ex: Input: 1775 (or: 11 0 111 0 1111)  Output: 8  

# Here is the 2 main important logical steps of the algorithm:
# 1- Flipping a zero can connect the consecutive ones immediately to its left and immediately to its right. LLLL 0 RRR giving us the formulat to be L + 1 + R
# 2- A zero can merge two groups of consecutive ones only when it is the single zero separating those groups. because it wouldn't work for this example: 111 00 1111

def flip_bit_to_win(num: int) -> int:
  # If a number is 0 we can only flip one zero
  if num == 0:
    return 1

  prev_len = curr_len = max_len = 0

  # While our number is not zero
  while num:
    # Case 1: Current bit is 1
    if num & 1:
      curr_len += 1
      
    # Case 2: Current bit is 0
    else:
      # Check whether the next bit to the left is 1
      prev_len = curr_len if (num & 2) else 0
      curr_len = 0

    # Fli
    max_len = max(max_len, curr_len + 1 + prev_len)
    num >>= 1

  return max_len
