
from main import read_task, do_task

COUNT = 12


def run_test(n):
    name = "test_" + str(n).zfill(2) + ".txt"
    cipher, mode, key, text = read_task("tests/input/" + name)
    try:
        result = do_task(cipher, mode, key, text)
    except ValueError as e:
        result = "ERROR: " + str(e)

    f = open("tests/output/" + name, "r", encoding="utf-8")
    expected = f.read()
    f.close()

    if result == expected:
        print(name, "OK")
        return True
    print(name, "FAIL")
    print("  expected:", expected)
    print("  got:     ", result)
    return False


passed = 0
for n in range(1, COUNT + 1):
    if run_test(n):
        passed += 1
print("Passed:", passed, "/", COUNT)
