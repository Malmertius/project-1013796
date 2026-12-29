def rank_by_sales(items):
    n = len(items)
    for i in range(n - 1):
        best = i
        for x in range(i + 1, n):
            if items[x][1] > items[best][1]:
                best = x
        items[i], items[best] = items[best], items[i]
    return items