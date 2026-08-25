# Ticket Booking

A dependency-free command-line fare calculator for the circular route `A -> B -> C -> D -> E -> A`.

## Run

```text
python ticket_booking.py
```

You can also pass source and destination directly:

```text
python ticket_booking.py A C
```

## Test

```text
python -m unittest -v
```

## Examples

- `A` to `C` -> `Fare: INR 25`
- `D` to `B` -> `Fare: INR 65` (wraps through `E -> A`)
- `B` to `C` -> `Fare: INR 15`
- `  a ` to ` c ` -> `Fare: INR 25`
- `A` to `X` -> `INVALID INPUT`
- `E` to `E` -> `INVALID OUTPUT`
