# Labelling guide: fabric patches from the inspection frame

Tantuvi Textiles (fictional), inspection and folding department. October 2026.

## Where the patches come from

Finished cloth runs over a lit inspection frame. A camera above it photographs the cloth. Software cuts a small square **patch** around anything that looks unusual, and also cuts some random patches of clean cloth.

- Each patch is **48 x 48 pixels**, greyscale. That is about 12 mm x 12 mm of cloth.
- Warp threads run top to bottom. Weft threads run left to right.
- The frame is lit from the front. The table under the cloth is dark.

## The five labels

Use exactly one of these words.

| Label | What it looks like in a patch |
| --- | --- |
| `ok` | Clean cloth. A gentle change in brightness from one side to the other is lighting, not a defect. |
| `hole` | Cloth torn or missing. The dark table shows through. Small, very dark, ragged edge. |
| `stain` | A soft, darker area with edges that fade out (oil, grease, dirt). Can be faint. **Any stain you can see counts as a stain.** |
| `broken_end` | A warp thread is missing or broken. A thin dark **vertical** line across most of the patch. |
| `slub` | A thick lump in the weft yarn. A short, bright, **horizontal** streak. |

## Who labelled what

Three inspectors labelled the training patches, in batches of 50. Their names are replaced by letters.

| Inspector | Role | Batches |
| --- | --- | --- |
| A | Senior inspector, 11 years at the frame | 1 to 9 |
| B | Inspector | 1 to 6 |
| C | Joined the department in October 2026 | 4 to 9 |

Labels are entered in one of two ways (`entry_method` in `annotations.csv`):

- `tablet`: the inspector taps the label on a tablet next to the frame.
- `paper sheet, typed later`: the inspector writes labels on a printed sheet, and the office types them in at the end of the day.

## The house rule for a final label

1. Take the label most inspectors gave.
2. If there is a tie, the senior inspector's (A's) label wins.

This rule is how the department makes final labels today.

## The gold set

The quality head labelled 120 further patches on a large monitor, then checked them again a week later. These are in `images/gold/` and `gold_labels.csv`. Treat them as correct. They are for the final test only. **Never train or tune on them.** Never change them.
