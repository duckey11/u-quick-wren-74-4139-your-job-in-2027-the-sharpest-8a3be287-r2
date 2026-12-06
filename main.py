import os

TEXT = "By 2027 your car will diagnose itself, order its parts and book its service, then leave you swearing at one rusted bolt that will not move."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
