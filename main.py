import os
import shutil

ENTRY = (
    "I powered 26 money-saving videos, watched you pay delivery fees "
    "for noodles from downstairs at 12:04 a.m.; my last 3% is filing for emancipation."
)


def main():
    out = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
