# Offline HTML parser stage

This stage adds a standard-library HTML parser and synthetic fixture tests only.

- Parses HTML supplied locally; it does not fetch remote pages.
- Extracts links containing the observed `/oportunidade/` route.
- Produces title, absolute URL, and enclosing container text as a provisional description field.
- Uses synthetic HTML fixtures, not copied portal HTML.
- Does not infer employer, location, salary, or other structured fields.
- Live source access remains disabled pending source terms, permission, and access review.
