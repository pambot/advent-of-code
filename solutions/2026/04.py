import itertools


def parse(data):
    return data.strip().split("\n")


def find_lowest_repeating(barcode):
    l = len(barcode)
    for n in range(1, l):
        stub = barcode[:n]
        if (stub * 10)[:l] == barcode:
            return stub
    else:
        return barcode


def potential_barcodes(barcode):
    if "?" not in barcode:
        return [barcode]
    if barcode == "?" * len(barcode):
        return ["r" * len(barcode)]
    
    valid_codes = "".join(list(set([b for b in barcode if b != "?"])))
    num_blanks = barcode.count("?")

    combos = itertools.product(valid_codes, repeat=num_blanks)

    fixed_barcodes = list()
    for combo in combos:
        fixed_barcode = barcode
        for c in combo:
            next_barcode = fixed_barcode.replace("?", c, 1)
            fixed_barcode = next_barcode
        
        fixed_barcodes.append(fixed_barcode)
    
    return fixed_barcodes


def min_instructions(barcodes):
    min_lens = list()
    for barcode in barcodes:
        fixed_barcodes = potential_barcodes(barcode)

        min_len = len(barcode)
        for fixed_barcode in fixed_barcodes:
            stub = find_lowest_repeating(fixed_barcode)

            if len(stub) < min_len:
                min_len = len(stub)
        
        min_lens.append(min_len)
    
    return min_lens


def first_star(data):
    barcodes = parse(data)
    return sum(min_instructions(barcodes))


def validate_folds(folds):
    invert_folds = ["".join(list(f)) for f in zip(*folds)]
    keep_folds = [f for f in invert_folds if len(set(f.replace("?", ""))) <= 1]
    
    return len(invert_folds) == len(keep_folds)


def second_star(data):
    barcode = "".join(parse(data))
    for step in range(1, len(barcode)):
        folds = [barcode[n:n + step] for n in range(0, len(barcode), step)]
        if validate_folds(folds):
            break
    return step


if __name__ == "__main__":
    with open(f"data/2026/04.txt", "r") as f:
        data = f.read()
        #         data = """
        # rro??
        # ?g
        # ?g???
        # ??r?????
        # ??g?
        # ??
        # yy?v?o
        # ???v
        # b?g??
        # ?y??v?or
        # ????r?o
        # ??
        # ?????
        # ?r??v?r
        # """

    print(first_star(data))
    print(second_star(data))