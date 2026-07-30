from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from quizzes.models import Quiz
from attempts.models import Attempt


def export_quiz_report_pdf(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)

    attempts = (
        Attempt.objects
        .filter(quiz=quiz, status=Attempt.Status.SUBMITTED)
        .select_related("student")
        .order_by("-percentage")
    )

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'attachment; filename="{quiz.title}_report.pdf"'
    )

    doc = SimpleDocTemplate(response, pagesize=letter)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph(f"<b>{quiz.title} Report</b>", styles["Title"]))
    elements.append(Spacer(1, 12))

    data = [["Rank", "Student", "Score", "Percentage"]]

    for index, attempt in enumerate(attempts, start=1):
        data.append([
            str(index),
            attempt.student.username,
            f"{attempt.score}/{quiz.total_marks}",
            f"{attempt.percentage}%",
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
    ]))

    elements.append(table)

    doc.build(elements)

    return response