"""Integer certificates for exact-one-defect colouring recurrences."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys


RECURRENCES = {
    1: (5, (4, -4)),
    2: (5, (6, -9)),
    3: (7, (10, -29, 20, -4)),
    4: (13, (18, -111, 282, -333, 180, -36)),
    5: (19, (32, -384, 2200, -6494, 9016, -816, -14888, 18879, -5464,
             -7472, 8336, -3648, 768, -64)),
    6: (27, (60, -1466, 19056, -143515, 608478, -957350, -3924114,
             27201539, -68079378, 46537423, 212613240, -785654632,
             1389943104, -1544105168, 1125401088, -524553472, 142135296,
             -17040384)),
    7: (61, (
        110, -5157, 135190, -2162062, 20837878, -93686973, -362215534,
        8729357816, -60530565322, 165212400473, 561087289414,
        -7430226974955, 33424155695416, -71880836582734, -16613789414756,
        592788637848809, -1701323760395806, 1492066214308157,
        3951612316082062, -14167359577674980, 14723157123339322,
        13499765547358951, -56194088276175822, 51581154235869731,
        34990027138622320, -121876173533426904, 81291829878054008,
        68463460431073812, -147436809061851040, 56410083150511240,
        79414510840124032, -96517867521307760, 11132873182190176,
        48269553623009872, -32624998223004448, -4306757865002320,
        14859990812695936, -5404070374710784, -2113614938112768,
        2304215007740288, -425254430100992, -300052783975680, 182610982696448,
        -19333800083712, -16651957848064, 7577290233856, -937292193792,
        -271440736256, 141852786688, -30353162240, 3847946240, -299958272,
        13369344, -262144)),
}

COLUMN_RECURRENCES = {
    2: (4, (8, -16)),
    3: (3, (12, -36)),
    4: (4, (18, -81)),
    5: (5, (30, -261, 540, -324)),
    6: (7, (50, -805, 4662, -12150, 14580, -6561)),
    7: (9, (84, -2466, 31428, -206469, 750384, -1513404, 1574640, -656100)),
}


def pattern(column):
    labels = {}
    return tuple(labels.setdefault(colour, len(labels)) for colour in column)


def defects(left, right):
    return sum(a == b for a, b in zip(left, right)) + sum(
        a == b for a, b in zip(left[1:], right[:-1])
    )


def weight(used):
    return 3 if used == 1 else 6


def adjacent_equals(row):
    return sum(left == right for left, right in zip(row, row[1:]))


def next_row_defects(upper, lower):
    return adjacent_equals(lower) + sum(
        top == bottom for top, bottom in zip(upper[1:], lower[:-1])
    )


def transfer(height, initial_cost=lambda column: 0, transition_cost=defects):
    columns = [(col, pattern(col)) for col in product(range(3), repeat=height)]
    reps = sorted({canon for _, canon in columns})
    indices = {rep: index for index, rep in enumerate(reps)}
    size = len(reps)
    edges = []
    for rep in reps:
        counts = [Counter(), Counter()]
        for col, canon in columns:
            cost = transition_cost(rep, col)
            if cost <= 1:
                counts[cost][indices[canon]] += 1
        edges.append(counts)
    initial = [0] * (2 * size)
    for index, rep in enumerate(reps):
        cost = initial_cost(rep)
        if cost <= 1:
            initial[cost * size + index] = weight(1 + max(rep))
    return reps, initial, edges


def step(row, edges):
    size = len(edges)
    next_row = [0] * (2 * size)
    for index, (zero, one) in enumerate(edges):
        for dest, count in zero.items():
            next_row[dest] += row[index] * count
            next_row[size + dest] += row[size + index] * count
        for dest, count in one.items():
            next_row[size + dest] += row[index] * count
    return next_row


def canonical_count(row, size):
    count, rem = divmod(sum(row[size:]), 6)
    if rem:
        raise ArithmeticError('Colour orbit size is not six')
    return count


def residuals(rows, first, coeffs):
    selected = [rows[first - 1 - delay] for delay in range(len(coeffs) + 1)]
    return [last - sum(coef * value for coef, value in zip(coeffs, previous))
            for last, *previous in zip(*selected)]


def direct_counts(height, max_width):
    columns = list(product(range(3), repeat=height))
    costs = [[defects(left, right) for right in columns] for left in columns]
    return [sum(sum(costs[left][right] for left, right in zip(strip, strip[1:])) == 1
                for strip in product(range(len(columns)), repeat=width)) // 6
            for width in range(1, max_width + 1)]


def product_coefficients(prefix, coeffs, length):
    denominator = (1,) + tuple(-coef for coef in coeffs)
    return [sum(coef * prefix[index - delay]
                for delay, coef in enumerate(denominator) if delay <= index)
            for index in range(length)]


def polynomial_remainder(numerator, divisor):
    remainder = list(map(Fraction, numerator))
    for index in range(len(remainder) - 1, len(divisor) - 2, -1):
        factor = remainder[index] / divisor[-1]
        offset = index - len(divisor) + 1
        for position, value in enumerate(divisor):
            remainder[offset + position] -= factor * value
    return remainder[:len(divisor) - 1]


def modular_gcd(left, right, prime):
    def trim(poly):
        poly = [coefficient % prime for coefficient in poly]
        while poly and poly[-1] == 0:
            poly.pop()
        return poly

    left, right = trim(left), trim(right)
    while right:
        inverse = pow(right[-1], -1, prime)
        while len(left) >= len(right):
            offset = len(left) - len(right)
            ratio = left[-1] * inverse % prime
            for index, coefficient in enumerate(right):
                left[offset + index] = (left[offset + index] - ratio * coefficient) % prime
            left = trim(left)
        left, right = right, left
    return len(left) - 1


def projected_identity(label, edges, residual, start):
    dimension = len(residual)
    for shift in range(dimension):
        assert sum(residual[dimension // 2:]) == 0, (label, shift)
        residual = step(residual, edges)
    print(f'{label}, indices {start}–{start + dimension - 1}: '
          f'{dimension} zero projected residuals.')


def check_columns():
    for width, (start, coeffs) in COLUMN_RECURRENCES.items():
        reps, initial, edges = transfer(width, adjacent_equals, next_row_defects)
        rows = [initial]
        for _ in range(start - 1):
            rows.append(step(rows[-1], edges))
        assert len(reps) == (3**width + 3) // 6
        projected_identity(f'Width {width}', edges, residuals(rows, start, coeffs), start)
        if width == 2:
            assert sum(rows[0][len(reps):]) == 3
        if width == 7:
            prefix = [canonical_count(vector, len(reps)) for vector in rows]
            numerator = product_coefficients(prefix, coeffs, start - 1)
            assert numerator == [96, -2340, 20220, -67860, 73980, -226152, 1351080, -1749600]
            denominator = (1,) + tuple(-coef for coef in coeffs)
            prime = 101
            assert denominator[-1] % prime and modular_gcd(numerator, denominator, prime) == 0
            print(f'Width 7, numerator coefficients from degree 0: {numerator}')
            print(f'Width 7, numerator and denominator are coprime modulo {prime}.')


def compare_b_file(path, height):
    table = [tuple(map(int, line.split())) for line in Path(path).read_text().splitlines()
             if line.strip() and not line.startswith('#')]
    assert [width for width, _ in table] == list(range(1, 211))
    reps, row, edges = transfer(height)
    for width, value in table:
        assert canonical_count(row, len(reps)) == value, (height, width)
        row = step(row, edges)
    print(f'Height {height}, widths 1–210: OEIS A{229585 + height} b-file agrees.')


def main():
    for height, (start, coeffs) in RECURRENCES.items():
        reps, row, edges = transfer(height)
        rows = [row]
        for _ in range(start - 1):
            rows.append(step(rows[-1], edges))
        residual = residuals(rows, start, coeffs)
        size = len(reps)
        assert len(residual) == 2 * size
        if height == 7:
            last_failure, remainder = divmod(sum(residuals(rows, 60, coeffs)[size:]), 6)
            assert remainder == 0 and last_failure == 200901622235136
            print(f'Height 7, residual at width 60: {last_failure}.')
            prefix = [canonical_count(vector, size) for vector in rows]
            numerator = product_coefficients(prefix, coeffs, start - 1)
            denominator = (1,) + tuple(-coef for coef in coeffs)
            prime = 103
            assert denominator[-1] % prime and modular_gcd(numerator, denominator, prime) == 0
            print(f'Height 7, numerator and denominator are coprime modulo {prime}.')
        if height >= 6:
            assert size == (3**height + 3) // 6
            projected_identity(f'Height {height}', edges, residual, start)
        else:
            assert not any(residual), height
            print(f'Height {height}, width {start}: {len(residual)} zero residual coordinates.')
        if height not in (2, 3, 4):
            continue
        prefix = [canonical_count(vector, size) for vector in rows]
        numerator = product_coefficients(prefix, coeffs, start - 1)
        if height == 2:
            assert numerator == [0, 6, -8, 2]
        if height == 3:
            assert numerator == [0, 40, -136, 140, -188, 148]
        if height == 4:
            assert prefix[:3] == direct_counts(4, 3)
            print(f'Height 4, widths 1–13: {prefix}')
            print('Height 4, widths 1–3: full labelled enumeration agrees.')
            assert numerator == [0, 224, -1872, 5748, -11796, 21876, -34776,
                                 55368, -48204, 10764, 6480, -2592]
            print(f'Height 4, numerator coefficients from degree 0: {numerator}')
            remainder = polynomial_remainder(numerator, (1, -9, 15, -6))
            assert any(remainder)
            print(f'Height 4, numerator modulo 1−9x+15x²−6x³: {", ".join(map(str, remainder))}.')
            assert sum(residuals(rows, 12, coeffs)[size:]) == -6 * 2592
            print('Height 4, residual at width 12: −2592.')
    check_columns()
    for path, height in zip(sys.argv[1:], (4, 7)):
        compare_b_file(path, height)


if __name__ == '__main__':
    main()
