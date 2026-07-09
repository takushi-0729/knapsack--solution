import time

# 講義資料のデータ (品物1〜18)
size = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
prices  = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]
capacity = 45

def solve_dp():
    start_time = time.perf_counter()
    n = len(size)
    
    # DPテーブルの初期化 (n+1) x (capacity+1)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    # DPテーブルの更新
    for i in range(n):
        for w in range(capacity + 1):
            if w >= size[i]:
                dp[i+1][w] = max(dp[i][w], dp[i][w-size[i]] + prices[i])
            else:
                dp[i+1][w] = dp[i][w]
                
    best_value = dp[n][capacity]
    
    # 選んだ品物の組み合わせを復元
    best_select = []
    w = capacity
    for i in range(n - 1, -1, -1):
        if w >= size[i] and dp[i+1][w] == dp[i][w-size[i]] + prices[i] and dp[i+1][w] != dp[i][w]:
            best_select.append(i + 1)
            w -= size[i]

    best_select.reverse()

    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    print(" 動的計画法 結果")
    print(f"最大値段: {best_value}")
    print(f"品物の組み合わせ: {best_select}")
    print(f"処理時間: {elapsed_time:.6f} 秒\n")
    return elapsed_time


solve_dp()
