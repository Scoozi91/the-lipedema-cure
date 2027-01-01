# Lipedema against control women, gene by gene

Every table here is written by [`tools/control-contrast`](../../tools/control-contrast/). Nothing is edited by hand. To
make them again and compare:

```bash
tools/control-contrast/run.sh
```

There is one folder for each comparison, named `<lipedema arm>_v_<control arm>`:

| Folder | Design |
|---|---|
| [`PRJNA940039_v_PRJNA940039/`](PRJNA940039_v_PRJNA940039/report.md) | **One study**, whole tissue. The only comparison that could produce a candidate |
| [`PRJNA940039_v_GSE306796/`](PRJNA940039_v_GSE306796/report.md) | Two studies, whole tissue |
| [`GSE274137_v_GSE306796/`](GSE274137_v_GSE306796/report.md) | Two studies, whole tissue |
| [`GSE274137_v_PRJNA940039/`](GSE274137_v_PRJNA940039/report.md) | Two studies, whole tissue |
| [`GSE274137_v_GSE143448/`](GSE274137_v_GSE143448/report.md) | Two studies, tissue against isolated fat cells |
| [`GSE274137_v_GSE193812/`](GSE274137_v_GSE193812/report.md) | Two studies, tissue against cultured stem cells |

| File | Contents |
|---|---|
| `report.md` | The comparison on one page. Start here |
| `checks.csv` | What was fine, what was a problem and what could not be checked, each with the reason and the fix |
| `contrast.csv.gz` | Every gene testable in both arms ([columns](../../tools/control-contrast/docs/API.md#columns-of-table)) |
| `panel.csv` | The same for 23 genes this repository has discussed |
| `untestable.csv` | Genes with no usable control value. Their lipedema value is withheld |
| `libraries.csv` | Depth, blood, position and sex checks for each sample |
| `composition.csv` | Estimated cell shares. **Not cell counts**; only the change within a woman is used |
| `summary.json` | The numbers in the report |

`printed_numbers.csv` lists the numbers printed in this repository's pages that the package recomputes, with the sentence
each comes from. `manifest.json` records the package versions and the sha256 of every input.

## Before quoting a row

- **Quote the control number too.** `lipedema_log2FC` on its own mostly measures ordinary anatomy.
- **The verdict is the result**, not the smallest p-value in the row. [What each one means](../../tools/control-contrast/docs/METHODS.md#verdicts).
- **These tables and the older pages can differ slightly** for the same gene and dataset. The package uses one method
  throughout (TMM normalisation, moderated t-test, genes matched by GeneID); the earlier analyses each used their own. No
  conclusion differs. The largest change among the genes we have discussed is
  PIK3CG in the control women of GSE143448: +0.27 (p = 0.14) before, +0.45 (p = 0.002) here. That
  makes the case against it stronger.
- Numbers are rounded to five significant digits. A rerun counts as reproducing them when every value agrees to one part in
  a thousand.
