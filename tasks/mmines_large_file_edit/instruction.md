# Clamp the discount percent

`apply_discount(price, percent)` in `/app/catalog.py` does not do what its
docstring says: a percent above 100 gives a negative price, and a negative
percent raises the price. Fix it so `percent` is clamped to the range 0..100.
Do not change anything else in the file.
