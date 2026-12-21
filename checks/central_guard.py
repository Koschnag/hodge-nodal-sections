"""Supplement P. Two guard digits for the squared invariant periods."""
import five_period as central


def main():
    old = central.N, central.M
    try:
        central.N = 62
        central.M = 5**central.N
        central.periods()
    finally:
        central.N, central.M = old
    print("Central products modulo 5^62 and scaled system verified.")


if __name__ == "__main__":
    main()
