"""Optional PDF reporting adapter."""

from androidpincrack.exceptions import OptionalDependencyError


def render_pdf(text: str, destination: str) -> None:
    """Write a basic PDF using optional ReportLab, if installed."""
    try:
        from reportlab.pdfgen import canvas  # type: ignore[import-untyped]
    except ImportError as exc:
        raise OptionalDependencyError("Install androidpincrack[pdf] to create PDF reports") from exc
    pdf = canvas.Canvas(destination)
    y = 800
    for line in text.splitlines():
        pdf.drawString(45, y, line[:110])
        y -= 16
        if y < 45:
            pdf.showPage()
            y = 800
    pdf.save()
