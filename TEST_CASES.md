# Test cases

## Manual
- Layout and look of both pages (logo, title, Login/Register links, alignment)
- Responsive layout on mobile, tablet and desktop
- Looks right on Chrome, Firefox, Safari and Edge
- Usability: tab order, Enter key submits, placeholder text
- Accessibility: keyboard-only use, screen reader labels, contrast
- Exploratory: back/forward/refresh on the result page, opening the result URL directly
- Very long input, check for slowness
- Unicode, emoji and non-English text
- Script tags or SQL-like text should show as plain text and never run
- Login and Register links go to the right pages

## Automated
| Input | Expected |
|-------|----------|
| abcabcbb (smoke, also checks the "Output is:" label) | 3 |
| bbbbb | 1 |
| pwwkew | 3 |
| a | 1 |
| abcdef | 6 |
| abba | 2 |
| dvdf | 3 |
| a b c (spaces count) | 3 |
| aA (case sensitive) | 2 |
| 12!@12 | 4 |

Navigation:
- Submit opens the result page
- Back to Home returns to the input page with an empty field

Still to add:
- empty input (needs the spec: error or 0)
- whitespace-only and leading/trailing spaces
- 10,000-character string
- resubmit after Back to Home (no stale output)
- smoke test on Firefox and Edge
