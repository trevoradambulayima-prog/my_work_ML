# Task 3: Label Quality Audit and Clean-Up

> **For your certificate you only need the steps in START-HERE.md.** This file describes the full project. It is optional.

**Field:** AI & Machine Learning · **Level:** Applied · **Time:** about 18 hours
**Organisation:** Tantuvi Textiles (fictional), a power-loom weaving mill in Ichalkaranji, Maharashtra

## The situation

Tantuvi Textiles checks every metre of finished cloth on a lit inspection frame. A camera cuts small patches around anything unusual. Three inspectors then label each patch as `ok`, `hole`, `stain`, `broken_end` or `slub`.

The quality head wants a model that sorts patches automatically, so inspectors can spend their time on hard cases. A first model trained on the inspectors' labels was disappointing. Before anyone buys a bigger model, she wants to know: **are the labels the problem?**

Your job is to audit 450 labelled training patches, find out what is wrong with the labels and why, fix what you can, and show the effect on a trusted test set.

## What is in the kit

| File | What it is |
| --- | --- |
| `README.md` | This brief. |
| `labelling_guide.md` | What each label means, who labelled which batches, how labels are entered, the house rule for final labels, and the rules for the gold set. Read it first. |
| `images/train/` | 450 training patches, `patch_0001.png` to `patch_0450.png`. 48 x 48 greyscale PNG. |
| `images/gold/` | 120 test patches, `gold_001.png` to `gold_120.png`, labelled by the quality head. |
| `annotations.csv` | One row per inspector judgement. Columns: `image_id`, `batch`, `inspector`, `label`, `labelled_on`, `entry_method`. |
| `gold_labels.csv` | Trusted labels for the gold set. Columns: `image_id`, `label`. |
| `patch_features.py` | Turns a patch into 19 hand-made numbers (shading, streaks, dark blobs). Needs only numpy and Pillow. Use it, change it, or replace it with your own model. |
| `starter/label_audit_starter.ipynb` | Starter notebook: loading code, an image-grid helper for contact sheets, and TODO cells. |

There is more than one kind of problem in this data. Some come from people. Some come from process. Some have nothing to do with labels.

## What to do

1. **Get to know the data.** Read the guide. Make one table with a row per training patch and a column per inspector. Count labels per inspector and per batch. Look at 20 patches of each label with your own eyes.
2. **Hygiene checks.** Find patches that are not usable pictures of cloth. Find any training patch that also appears in the gold set (compare pixels, not file names). Remove such patches from training and record why. Do not change the gold set.
3. **Measure agreement.** Compute Cohen's kappa for each pair of inspectors who labelled the same patches. Then compute it **per batch**. Build a confusion table for each pair. Look for patterns: one inspector, one label, one batch, one entry method.
4. **Explain what you find.** For each problem, write what it is, which patches it affects, the evidence, and the most likely cause. If you suspect a process mistake, test your idea with the data (for example, by comparing labels after a shift).
5. **Train a baseline on house-rule labels.** Apply the house rule from the guide. Train one model (for example logistic regression on `patch_features`). Get **out-of-fold** predicted probabilities for every training patch with 5-fold stratified cross-validation.
6. **Flag and review.** Rank patches by how little probability the model gives to their house-rule label. Review **at least the 60 lowest** by eye. Save a contact sheet of them, with the given label and the model's suggestion under each image. For each reviewed patch decide: keep, relabel or remove, and give a reason. Where a whole block of labels is wrong for one process reason, fix it with one documented rule rather than patch by patch.
7. **Retrain and compare.** Use the same model and settings each time. Train on three label sets:
   - (a) house-rule labels
   - (b) only the patches where every inspector agreed
   - (c) your cleaned labels
   
   Score each **once** on the gold set: macro-F1 and per-class recall. The gold set must not influence any choice you make before this step.
8. **Write a memo** to the quality head (300 words or fewer): what went wrong with the labels, how much it hurt the model, and three changes to the labelling process.

## What to hand in

One **public GitHub repository** with:

- your notebook, saved **with all outputs visible**
- `agreement_report.md`: kappa for every inspector pair, kappa per batch, and your explanation of each problem with evidence
- `label_audit.csv`: one row per patch you reviewed or removed. Columns: `image_id`, `labels_given` (for example `A=stain;B=ok;C=`), `house_rule_label`, `model_suggestion`, `model_confidence`, `final_label`, `action` (`kept`, `relabelled` or `removed`), `reason`
- `clean_labels.csv`: `image_id`, `final_label` for every training patch you kept
- `flagged_contact_sheet.png`: the 60 (or more) lowest-ranked patches with captions
- `README.md` with the results table for (a), (b) and (c)
- `memo.md`

## Also part of this project: Write the labelling guide

Write one page that would have prevented the label problems you found: each class with a short rule, one clear example and one difficult example from the data. Let another person label 20 patches with it, and calculate how often they agree with your final labels.

- **Hand in:** labelling_guide.md (one page with pictures) and the agreement for the 20 patches
- **Your reviewer checks:** A person who does not know the data could use the guide, and the agreement was calculated and discussed.

## How to submit

1. Make the repository public. Check the link in a private browser window.
2. Paste the repository link into the Task 3 box on your Torodo dashboard.
3. Do not push changes after you submit until your review is complete. A person reviews every submission within 24 hours.

## How your work is checked

A reviewer will check that:

- The repository is public, has every file listed above, and the notebook shows its outputs.
- `agreement_report.md` gives kappa for each inspector pair and per batch, and explains at least two different kinds of label problem with evidence from the data.
- No training patch in `clean_labels.csv` is also in the gold set, unusable frames are gone, and only the five label names appear.
- `label_audit.csv` covers at least 60 reviewed patches, each with an action and a reason.
- The results table shows gold-set macro-F1 for (a), (b) and (c), trained the same way, with the gold set used only at the end.
- The contact sheet is readable and matches the audit file.
- The memo is 300 words or fewer and proposes concrete process changes.

## Check yourself before you submit

- Did you compare images by their pixels, not by their file names?
- For every problem you report, can you point to a number or a picture that proves it?
- Did you separate "an inspector made mistakes" from "the process moved labels around"?
- Did the gold set influence any decision before the final comparison?
- If (c) does not beat (a), can you explain why honestly?
- Would the quality head know exactly what to change on Monday morning?

## Tools

Python 3 with numpy, pandas, scikit-learn, matplotlib and Pillow. Jupyter or Google Colab (free). A small CNN in PyTorch or Keras is allowed but not needed. Git and a free GitHub account.

---

**Data notice:** all data is synthetic and created for Torodo. Tantuvi Textiles and its inspectors are fictional. The patches were drawn by a computer program, not photographed from real cloth.
