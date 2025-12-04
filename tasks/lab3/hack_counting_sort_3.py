def counting_list(arr: list[int]) -> list[int]:
    counts = [0] * 100
    for i in arr:
        counts[i] += 1

    return counts


def main() -> None:
    n = int(input())
    arr = [int(input().split()[0]) for _ in range(n)]
    cnts = counting_list(arr)
    res_arr = [0] * 100

    for i in range(100):
        res_arr[i] = res_arr[i-1] + cnts[i]
    print(*res_arr)


if __name__ == '__main__':
    main()
