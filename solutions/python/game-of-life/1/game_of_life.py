def tick(matrix):
    
    if not matrix or not matrix[0]:
        return []

    rows = len(matrix)
    cols = len(matrix[0])
    offsets = (-1, 0, 1)

    next_grid = []
    count = 0

    while count < rows:
        row = []
        toplam = 0

        while toplam < cols:
            alive_neighbors = 0

            for dr in offsets:
                for dc in offsets:
                    if dr == 0 and dc == 0:
                        continue
                    nr = count + dr
                    nc = toplam + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        alive_neighbors += matrix[nr][nc]

            current = matrix[count][toplam]
            if current == 1 and alive_neighbors in (2, 3):
                row.append(1)
            elif current == 0 and alive_neighbors == 3:
                row.append(1)
            else:
                row.append(0)

            toplam += 1

        next_grid.append(row)
        count += 1

    return next_grid
