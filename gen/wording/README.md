# Signs whose last line was cut off (waves V584 to V609, made Dec 3, 2026)

149 signs were drawn with the end of the message missing, for example "HOOD GREASE FILTERS / NEVER COOK WITHOUT".
The pictures here carry the full wording in the same layout as the originals.

- `newwords.txt`: SKU number, then the new message. A slash marks the line break.
- `p_files.json`: for each sign, the Shopify picture to replace, the new picture's address and its label.
- `p_products.json`: for each sign, the new title, description and search text.
- Redraw or add one with `gen/tools/relet.py`. It keeps the sign's own header and border and only writes new body lines.

- `before.json`: the old titles and texts of the 148, in case one has to go back.

Status on Dec 24, 2026: all 149 are live on cgapindustries.com with the full wording, read back and matching.
Not checked yet: whether the same SKUs are on Amazon with the old pictures.
