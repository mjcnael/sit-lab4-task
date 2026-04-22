import pandas as pd


def main():
    data = {"name": ["Squidward", "Bob", "Patric"], "age": [14, 10, 8]}
    df = pd.DataFrame(data)
    print("DataFrame:")
    print(df)


if __name__ == "__main__":
    main()
