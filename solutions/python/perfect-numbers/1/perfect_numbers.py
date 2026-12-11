def classify(number):
  """A perfect number equals the sum of its positive divisors.

  :param number: int a positive integer :return: str the classification of the
    input integer
  """
  n = number

  if n < 1:
    raise ValueError("Classification is only possible for positive integers.")

  count = 0
  for a in range(1, n):
    if n % a == 0:
      count += a
  if count == n:
    return "perfect"

  count = 0
  for a in range(1, n):
    if n % a == 0:
      count += a
  if count > n:
    return "abundant"

  count = 0
  for a in range(1, n):
    if n % a == 0:
      count += a
  if count < n:
    return "deficient"