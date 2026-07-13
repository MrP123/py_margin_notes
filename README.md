# PDF margin notes

A short `Python` script to add margin notes to a PDF file.

## Usage

```bash
python margin_notes.py input.pdf
```

### Help

```bash
python margin_notes.py --help
````

```
usage: Margin Notes [-h] [-m MARGIN] [--vertical-alignment {top,center,bottom}] [--even-odd] input_pdf

Add margin (for notes) to the right side of a PDF file

positional arguments:
  input_pdf             Path to the input PDF file

options:
  -h, --help            show this help message and exit
  -m, --margin MARGIN   Margin size in mm
  --vertical-alignment {top,center,bottom}
                        Vertical alignment of the content
  --even-odd            If passed, apply margin to even and odd pages differently for printing/binding double-sided documents
```

By default the margin size is `25.4mm` (1 inch) and the vertical alignment is `bottom` to allow for notes on the top of the page.