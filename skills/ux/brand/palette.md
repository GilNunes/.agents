# Company colour palette

Use this palette for every page, deck, explorer and diagram that the ux skill builds, unless the project already ships its own design tokens. It replaces any palette in a copied theme.

The values were sampled from the company's tier chart. Each family has three tiers that nest inside each other: a saturated **Tier 01** fill, a light **Tier 02** tint inside it, and a white **Tier 03** surface inside that. The **ink** colour is the family's text colour on Tier 02 and Tier 03. The frame around all of it is **navy**.

## Tokens

| Family | Tier 01 fill | Tier 02 tint | Tier 03 surface | Ink |
| --- | --- | --- | --- | --- |
| Navy (base) | `#FFFFFF` | `#5A679B` | `#000067` | `#000067` |
| Teal | `#21D4A9` | `#75EACE` | `#FFFFFF` | `#106C5B` |
| Periwinkle | `#7980FF` | `#E4E6FF` | `#FFFFFF` | `#0212C1` |
| Lime | `#D4FB78` | `#EEFDC9` | `#FFFFFF` | `#5D7D00` |
| Amber | `#FFD478` | `#FFEEC9` | `#FFFFFF` | `#BB8000` |
| Coral | `#FF7D78` | `#FFCBC9` | `#FFFFFF` | `#BB0A0A` |
| Blue | `#263AEA` | `#A8B0F7` | `#FFFFFF` | `#1325BC` |

Page frame and dark background: `#00003A`. Page canvas around a light document: `#DFDFDF`, or white.

```css
:root {
  --navy-900: #00003A; --navy-800: #000067; --navy-500: #5A679B;
  --teal-1: #21D4A9;  --teal-2: #75EACE;  --teal-ink: #106C5B;
  --peri-1: #7980FF;  --peri-2: #E4E6FF;  --peri-ink: #0212C1;
  --lime-1: #D4FB78;  --lime-2: #EEFDC9;  --lime-ink: #5D7D00;
  --amber-1: #FFD478; --amber-2: #FFEEC9; --amber-ink: #BB8000;
  --coral-1: #FF7D78; --coral-2: #FFCBC9; --coral-ink: #BB0A0A;
  --blue-1: #263AEA;  --blue-2: #A8B0F7;  --blue-ink: #1325BC;
}
```

## Roles

- **Structure:** navy `#00003A` for headers, the slide frame and dark surfaces; white or `#DFDFDF` for reading surfaces. Long text sits on white, never on a saturated fill.
- **Primary action and links:** blue `#263AEA` as a fill, or blue ink `#1325BC` as text on white.
- **Status:** teal for positive, verified or accepted; amber for caution, pending or an assumption; coral for negative, rejected or a failure; lime for new or highlighted; periwinkle for neutral information, comparisons and secondary items.
- **Nesting:** a card uses Tier 01 as its band or border, Tier 02 as its inner panel and Tier 03 (white) for the value or code inside, exactly as the tier chart nests them. Do not invert the order.
- **Charts and diagrams:** series colours in the order blue, teal, coral, amber, periwinkle, lime, with navy for axes and labels. Never let colour be the only carrier of meaning; add a label, pattern or icon.

## Contrast rules

Text needs 4.5:1, or 3:1 for large text (24px, or 18.66px bold), under WCAG 2.x. These ratios were computed from the tokens above.

| Text on | Use | Ratio | Avoid | Ratio |
| --- | --- | --- | --- | --- |
| Navy `#00003A` | white, any Tier 01 except blue, any Tier 02 | 6.0 to 19.8 | blue `#263AEA` as text | 2.7 |
| Teal Tier 01 | navy `#00003A` | 10.4 | white, as in the chart | 1.9 |
| Periwinkle Tier 01 | navy | 6.0 | white | 3.3 |
| Lime Tier 01 | navy | 16.8 | white | 1.2 |
| Amber Tier 01 | navy | 14.1 | white | 1.4 |
| Coral Tier 01 | navy | 8.0 | white | 2.5 |
| Blue Tier 01 | white | 7.3 | navy | 2.7 |
| Tier 02 tint | the family ink (periwinkle 9.2, blue 5.1, coral 4.6, lime 4.4), or navy | 4.4 to 18.4 | teal ink 4.3 and amber ink 3.0 below large size | - |
| White | every family ink, navy-500 `#5A679B` (5.5) | 4.8 to 17.6 | amber ink 3.4 below large size; Tier 01 fills as text | - |
| Navy-500 `#5A679B` | white | 5.5 | `#D1CEF8`, as in the chart | 3.6 |

So the chart's white Tier 01 labels are decoration only. On a page, put navy text on every Tier 01 fill except blue, and use navy instead of the ink for small amber or teal text.

Focus rings are `2px` solid blue `#263AEA` with a `2px` offset on light surfaces, and teal `#21D4A9` on navy (10.4:1).

## Light and dark

The default is light: white reading surfaces inside a navy frame. A dark variant uses navy `#00003A` as the surface, Tier 02 tints for accents and white text. Keep one mode per document unless the project already has both.
