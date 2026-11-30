"""Rebuild or compare the two ASCII tables embedded in ResidualIndex.lean."""
from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZipFile


def digits(value, width):
    if not 0 <= value < 64**width:
        raise ValueError(f"{value} does not fit in {width} digits")
    return bytes(48 + ((value >> (6 * i)) & 63) for i in range(width))


def packed_tables(numbers):
    numbers.sort()
    if not numbers or numbers[0] < 0:
        raise ValueError("Expected a nonempty list of nonnegative moduli")
    if any(a == b for a, b in zip(numbers, numbers[1:])):
        raise ValueError("Duplicate modulus")
    offsets = bytearray()
    position = 0
    for page in range(numbers[-1] // 2048 + 2):
        while position < len(numbers) and numbers[position] // 2048 < page:
            position += 1
        offsets.extend(digits(position, 4))
    residues = b"".join(digits(n % 2048, 2) for n in numbers)
    return {"page-offsets.txt": offsets, "page-residues.txt": residues}


def main():
    root = Path(__file__).resolve().parent
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=root / "zero-divisor-finite-certificate.zip")
    parser.add_argument("--directory", type=Path, default=root / "finite-proof-data")
    parser.add_argument("--write", action="store_true", help="Write regenerated tables instead of checking them")
    args = parser.parse_args()
    with ZipFile(args.archive) as archive, archive.open("moduli.txt") as stream:
        numbers = [int(line) for line in stream]
    data = packed_tables(numbers)
    if args.write:
        args.directory.mkdir(parents=True, exist_ok=True)
    for filename, contents in data.items():
        path = args.directory / filename
        if args.write:
            path.write_bytes(contents)
        elif path.read_bytes() != contents:
            raise SystemExit(f"Data mismatch in {path}")
    print(f"{len(numbers)} distinct moduli; {len(data['page-offsets.txt']) // 4 - 1} pages")


if __name__ == "__main__":
    main()
