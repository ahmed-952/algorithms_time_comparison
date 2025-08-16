# make_report.py
# Create a PDF report from results.csv + performance.png
# Usage: python make_report.py --csv results.csv --plot performance.png --out report.pdf
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.units import cm
import csv, argparse

ALGOS = {
    "merge": ("Mergesort", "Divide-and-conquer. Splits array and merges sorted halves. Stable." ,
              "O(n log n) worst/avg/best", "O(n) extra"),
    "quick": ("Quicksort", "Partition-based with median-of-three, Hoare partition, insertion cutoff.",
              "O(n log n) avg/best; O(n^2) worst", "O(log n) stack (avg)"),
    "heap": ("Heapsort", "Binary heap; in-place; not stable.",
             "O(n log n) worst/avg/best", "O(1) extra"),
}

def load_rows(csv_path):
    rows = []
    with open(csv_path) as f:
        rdr = csv.DictReader(f)
        for row in rdr:
            rows.append((row["algorithm"], int(row["n"]), float(row["time_seconds"]),
                         int(row["comparisons"]), int(row["moves"])))
    rows.sort(key=lambda x: (x[1], x[0]))
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="results.csv")
    ap.add_argument("--plot", default="performance.png")
    ap.add_argument("--out", default="report.pdf")
    args = ap.parse_args()

    rows = load_rows(args.csv)
    doc = SimpleDocTemplate(args.out, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("<b>Sorting Algorithms Performance Report (Python)</b>", styles["Title"]))
    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("We implemented Mergesort, Quicksort, and Heapsort from scratch in Python and benchmarked them on random arrays with values in [1, n]. We report wall time, comparisons, and moves (writes/swaps).", styles["BodyText"]))

    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("<b>Algorithms</b>", styles["Heading2"]))
    for key in ("merge","quick","heap"):
        name, desc, timec, spacec = ALGOS[key]
        story.append(Paragraph(f"<b>{name}</b> — {desc}", styles["BodyText"]))
        story.append(Paragraph(f"Time complexity: {timec} | Space: {spacec}", styles["BodyText"]))
        story.append(Spacer(1, 0.15*cm))

    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("<b>Results</b>", styles["Heading2"]))
    table_data = [["Algorithm","n","Time (s)","Comparisons","Moves"]]
    for algo, n, t, cmpc, movc in rows:
        table_data.append([algo, f"{n:,}", f"{t:.6f}", f"{cmpc:,}", f"{movc:,}"])
    tbl = Table(table_data, hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ALIGN', (2,1), (-1,-1), 'RIGHT')
    ]))
    story.append(tbl)

    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("<b>Performance Graph</b>", styles["Heading2"]))
    try:
        story.append(Image(args.plot, width=15*cm, height=9*cm))
    except Exception as e:
        story.append(Paragraph(f"Plot missing: {e}", styles["BodyText"]))

    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("<b>Conclusions & Observations</b>", styles["Heading2"]))
    story.append(Paragraph("• For small n, constant factors dominate; insertion cutoffs help.\n"
                           "• Quicksort often leads in wall time thanks to in-place partitioning.\n"
                           "• Heapsort is in-place but typically slower due to more comparisons and cache behavior.\n"
                           "• Mergesort needs O(n) extra memory but offers predictable performance and stability.", styles["BodyText"]))

    doc.build(story)
    print(f"Wrote {args.out}")

if __name__ == "__main__":
    main()
