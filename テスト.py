# 素数判定関数
def is_prime(n):
  """
  nが素数かどうかを判定します。です。です。
  ブランチやってみます。
  いいですか？

  Args:
      n: 判定対象の自然数

  Returns:
      nが素数ならTrue, その他ならFalse
  """
  if n <= 1:
    return False
  for i in range(2, int(n**0.5) + 1):  # 2から√nまでの整数までをループ
    if n % i == 0:
      return False
  return True

# 100以下の素数を出力
print("100以下の素数は以下です:")
for num in range(2, 101):  # 2から100までの自然数
  if is_prime(num):
    print(num) 