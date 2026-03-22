# Rust Marketable Items List

Automatically updated list of **all marketable and tradable items** in Rust (Steam Community Market).

The data is fetched daily from the [SCMM Rust API](https://rust.scmm.app/) and contains only the `market_hash_name` of each item — exactly what you need to work with the Steam Market.

## What is included

- `rust.json` — array of strings with all marketable item names  
  Example:
  ```json
  [
    "HellCore SMG",
    "Deep Ruby Tactical Gloves",
    "Some Other Skin Name",
    ...
  ]