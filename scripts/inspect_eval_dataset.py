from src.eval.dataset import load_eval_dataset


def main():
    ds = load_eval_dataset()

    print("Loaded evaluation dataset:")
    print(ds)

    print("\nFirst 3 rows:")
    n = min(3, len(ds))
    for i in range(n):
        row = ds[i]
        print(f"\nRow {i}:")
        print(row)


if __name__ == "__main__":
    main()
