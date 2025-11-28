def sum_numbers(start, end):
  """
  1 から end まで加算する関数ですです
  """
  total = 0  # 変数 total を初期化
  for i in range(start, end + 1):  # 1 から end までの値をループで処理
    total += i  # 各値を加算し、total に保存
    print(i)
  return total  # total の値を返す

print(sum_numbers(1, 10))  # 1 から 10 まで加算した結果を表示
