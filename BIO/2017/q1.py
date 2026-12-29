def main(row):
    colours = {"R", "G", "B"}

    while len(row) > 1:
        new_row = []

        for p in range(len(row)-1):
            if row[p] == row[p + 1]:
                new_row.append(row[p])
            else:
                missing = "".join(colours.difference({row[p], row[p + 1]}))
                new_row.append(missing)

        row = new_row

    return row[0]

if __name__ == "__main__":
    print(main(input()))
