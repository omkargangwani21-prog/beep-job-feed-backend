City aliases used case-sensitive keys. Normalize spacing and case before lookup.
Experience ranges used the last number. Use the minimum so 0–2 and 1–3 qualify.
Raw company, title and city keys missed duplicates. Compare normalized keys and keep the first row with its URL.
Search applies city and title filters together and sorts the bundled ISO dates newest first.
GET /jobs passes city and q to search with fresher eligibility enabled.
Later duplicate rows are discarded from results. The source dataset is preserved.
