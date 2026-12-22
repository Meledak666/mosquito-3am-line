"""The mosquito signs a lease."""

LINE = "3:07 a.m. You swatted the pillow twice. I live in your ear now; rent is one bite."


def mosquito_says():
    return LINE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(mosquito_says())
