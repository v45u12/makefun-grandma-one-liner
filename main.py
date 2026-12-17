import os

TEXT = (
    "Grandma doesn't Google; she just stares at the router "
    "until it confesses, apologizes, and fixes the Wi-Fi itself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
