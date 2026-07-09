import time

# 講義資料のデータ (品物1〜18)
size = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
prices  = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]
capacity = 45

def solve_brute_force():
    start_time = time.perf_counter()
    n = len(size)
    best_value = 0
    best_select = []

    # 2^18 通りの組み合わせをビット全探索
    for i in range(1 << n):
        current_size = 0
        current_value = 0
        current_select = []
        
        for j in range(n):
            if (i >> j) & 1:
                current_size += size[j]
                current_value += prices[j]
                current_select.append(j + 1) # 品物番号は1始まり
        
        # 容量以下かつ、これまでの最大価値を超えていれば更新
        if current_size <= capacity and current_value > best_value:
            best_value = current_value
            best_select = current_select

    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    print(" 総当たり法 結果")
    print(f"最大値段: {best_value}")
    print(f"品物の組み合わせ: {best_select}")
    print(f"処理時間: {elapsed_time:.6f} 秒\n")

solve_brute_force()