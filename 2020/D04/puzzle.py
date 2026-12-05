# Advent of Code - 2020 - Day 4

from pathlib import Path


def load_passports1() -> list[dict[str, str]]:
    """Load passport records as a list of dictionaries."""
    data = Path(__file__).with_name("input.txt").read_text().strip()

    passports: list[dict[str, str]] = []

    for record in data.split("\n\n"):
        passport = dict(
            field.split(":")
            for field in record.split()
        )
        passports.append(passport)

    return passports

def load_passports2() -> list[dict[str, str]]:
    """Load passport records as a list of dictionaries."""
    data = Path(__file__).with_name("input.txt").read_text().strip()

    return [
        dict(field.split(":") for field in record.split())
        for record in data.split("\n\n")
    ]









# Advent of Code - 2020 - Day 4



def parse_passports(data: str) -> list[dict[str, str]]:
    """Parse passport records into a list of dictionaries."""
    return [
        dict(field.split(":") for field in record.split())
        for record in data.strip().split("\n\n")
    ]


def load_passports() -> list[dict[str, str]]:
    """Load passports from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_passports(data)


REQUIRED_FIELDS: frozenset[str] = frozenset({
    "byr",  # Birth Year
    "iyr",  # Issue Year
    "eyr",  # Expiration Year
    "hgt",  # Height
    "hcl",  # Hair Color
    "ecl",  # Eye Color
    "pid",  # Passport ID
})  # "cid" skipped by intention

VALID_BYR_RANGE = (1920, 2002)
VALID_IYR_RANGE = (2010, 2020)
VALID_EYR_RANGE = (2020, 2030)
VALID_HGT_CM_RANGE = (150, 193)
VALID_HGT_IN_RANGE = (59, 76)
VALID_ECL_SET: frozenset[str] = frozenset({
    "amb", "blu", "brn", "gry", "grn", "hzl", "oth"
})


def validate_passport_A(passport: dict[str, str]) -> bool:
    """Validate a passport according to Part A requirements."""
    return REQUIRED_FIELDS.issubset(passport)
    return all(field in passport for field in REQUIRED_FIELDS)


def validate_passport_B(passport: dict[str, str]) -> bool:
    """Validate a passport according to Part B requirements."""
    """byr (Birth Year) - four digits; at least 1920 and at most 2002.
    iyr (Issue Year) - four digits; at least 2010 and at most 2020.
    eyr (Expiration Year) - four digits; at least 2020 and at most 2030.
    hgt (Height) - a number followed by either cm or in:
    If cm, the number must be at least 150 and at most 193.
    If in, the number must be at least 59 and at most 76.
    hcl (Hair Color) - a # followed by exactly six characters 0-9 or a-f.
    ecl (Eye Color) - exactly one of: amb blu brn gry grn hzl oth.
    pid (Passport ID) - a nine-digit number, including leading zeroes."""

    # Welcome to double-negative land

    # First, validate all required fields present
    if not validate_passport_A(passport):
        return False
    
    # Then, validate each field
    def validate_height(height: str) -> bool:
        """Validate height and its associated unit."""
        value, unit = height[:-2], height[-2:]

        if unit == "cm":
            minimum, maximum = VALID_HGT_CM_RANGE
        elif unit == "in":
            minimum, maximum = VALID_HGT_IN_RANGE
        else:
            return False

        return minimum <= int(value) <= maximum

    # Numerics

    # Years
    def validate_year(
        value: str,
        allowed_range: tuple[int, int]
    ) -> bool:
        """Validate a four-digit year within an inclusive range."""
        minimum, maximum = allowed_range
        return minimum <= int(value) <= maximum

    year_ranges = {
        "byr": VALID_BYR_RANGE,
        "iyr": VALID_IYR_RANGE,
        "eyr": VALID_EYR_RANGE,
    }

    if not all(
        validate_year(passport[field], allowed_range)
        for field, allowed_range in year_ranges.items()
    ):
        return False

    # Height
    if not validate_height(passport["hgt"]):
        return False

    # Eyes
    if passport["ecl"] not in VALID_ECL_SET:
        return False

    # Hair - must be valid rbg hex (6digits)
    hair = passport["hcl"]

    if not (
        len(hair) == 7
        and hair.startswith("#")
        and all(c in "0123456789abcdef" for c in hair[1:])
    ):
        return False

    # Passport ID
    if not (len(passport["pid"])==9
            and passport["pid"].isdecimal()
    ):
        return False

    # All validation checks passed
    return True





def run_tests_A() -> None:
    """Test Part A against the official puzzle examples."""
    data = """ecl:gry pid:860033327 eyr:2020 hcl:#fffffd
byr:1937 iyr:2017 cid:147 hgt:183cm

iyr:2013 ecl:amb cid:350 eyr:2023 pid:028048884
hcl:#cfa07d byr:1929

hcl:#ae17e1 iyr:2013
eyr:2024
ecl:brn pid:760753108 byr:1931
hgt:179cm

hcl:#cfa07d eyr:2025 pid:166559648
iyr:2011 ecl:brn hgt:59in"""

    passports = parse_passports(data)
    expected = [True, False, True, False]

    assert len(passports) == len(expected)

    for i, (passport, valid) in enumerate(
        zip(passports, expected), start=1
    ):
        actual = validate_passport_A(passport)
        assert actual == valid, (
            f"Passport {i}: Expected {valid}, got {actual}"
        )

    assert sum(validate_passport_A(p) for p in passports) == 2

    print("Part A tests passed!")


def run_tests_B() -> None:
    """Test Part B against the official puzzle examples."""
    invalid_data = """eyr:1972 cid:100
hcl:#18171d ecl:amb hgt:170 pid:186cm iyr:2018 byr:1926

iyr:2019
hcl:#602927 eyr:1967 hgt:170cm
ecl:grn pid:012533040 byr:1946

hcl:dab227 iyr:2012
ecl:brn hgt:182cm byr:2002 pid:021572410 eyr:2020

hgt:59cm ecl:zzz
eyr:2038 hcl:74454a iyr:2023
pid:3556412378 byr:2007"""

    valid_data = """pid:087499704 hgt:74in ecl:grn iyr:2012 eyr:2030 byr:1980
hcl:#623a2f

eyr:2029 ecl:blu cid:129 byr:1989
iyr:2014 pid:896056539 hcl:#a97842 hgt:165cm

hcl:#888785
hgt:164cm byr:2001 iyr:2015 cid:88
pid:545766238 ecl:hzl
eyr:2022

iyr:2010 hgt:158cm hcl:#b6652a ecl:blu byr:1944
eyr:2021 pid:093154719"""

    invalid_passports = parse_passports(invalid_data)
    valid_passports = parse_passports(valid_data)

    assert len(invalid_passports) == 4
    assert len(valid_passports) == 4

    for passport in invalid_passports:
        assert not validate_passport_B(passport), (
            f"Incorrectly accepted passport: {passport}"
        )

    for passport in valid_passports:
        assert validate_passport_B(passport), (
            f"Incorrectly rejected passport: {passport}"
        )

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D04")

    passports = load_passports()
    print(f"Loaded {len(passports)} passports.")

    # Part A
    run_tests_A()
    reportA = sum(validate_passport_A(p) for p in passports)
    print(f"Valid passports for part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = sum(validate_passport_B(p) for p in passports)
    print(f"Valid passports for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###