from progressbar_utils import progress_bar

import argparse

from pypdf import PdfReader, PdfWriter, Transformation


def resize_pdf(
    input_pdf_path: str,
    output_pdf_path: str,
    margin_size_mm: float = 25.4,
    vertical_alignment: str = "top",
    even_odd: bool = False,
) -> None:
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    if margin_size_mm <= 0:
        raise ValueError("Margin size must be a positive number")

    margin_size_pt = margin_size_mm * (72.0 / 25.4)  # convert mm to points

    for i, page in enumerate(progress_bar(reader.pages)):
        page_width, page_height = page.mediabox.upper_right
        new_page_width = page_width + margin_size_pt  # add margin

        scale = page_width / new_page_width

        if even_odd:
            if i % 2 == 0:  # even page
                translate_x = 0
            else:  # odd page
                translate_x = margin_size_pt * scale
        else:
            translate_x = 0

        if vertical_alignment == "top":
            translate_y = page_height * (1 - scale)
        elif vertical_alignment == "center":
            translate_y = (page_height * (1 - scale)) / 2
        elif vertical_alignment == "bottom":
            translate_y = 0
        else:
            raise ValueError("vertical_alignment must be 'top', 'center', or 'bottom'")

        transformation = (
            Transformation().scale(scale, scale).translate(translate_x, translate_y)
        )
        page.add_transformation(transformation)
        writer.add_page(page)

    with open(output_pdf_path, "wb") as f:
        writer.write(f)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Margin Notes",
        description="Add margin (for notes) to the right side of a PDF file",
    )
    parser.add_argument("input_pdf", help="Path to the input PDF file")
    parser.add_argument(
        "-m", "--margin", type=float, default=25.4, help="Margin size in mm"
    )
    parser.add_argument(
        "--vertical-alignment",
        choices=["top", "center", "bottom"],
        default="bottom",
        help="Vertical alignment of the content",
    )
    parser.add_argument(
        "--even-odd",
        action="store_true",
        help="If passed, apply margin to even and odd pages differently for printing/binding double-sided documents",
    )
    args = parser.parse_args()

    input_pdf = args.input_pdf
    output_pdf = input_pdf.rsplit(".", 1)[0] + "-note-margins.pdf"

    resize_pdf(input_pdf, output_pdf, args.margin, args.vertical_alignment, args.even_odd)
    print(f"Processed {input_pdf} and created {output_pdf}")
