# Detail text field parser

Adds an offline text parser for common vacancy detail labels, including schedule,
contract type, workplace, work mode, published date, and expiration date.

Tests use a synthetic sample. The parser is not validated against live DOM
selectors and does not fetch pages. Fields may be absent and remain null.
