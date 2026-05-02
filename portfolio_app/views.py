from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import render

from .forms import ContactForm
from .models import ContactMessage

PROFILE = {
    "name": "Aashish Chapagain",
    "role": "Software Developer",
    "tagline": "Python wrangler. Lets make something together.",
    "location": "Nepal",
    "email": "chapagainaashish07@gmail.com",
    "phone": "9869278433",
    "whatsapp": "https://wa.me/9869278433",
    "github": "https://github.com/Aashish-Chapagain",
    "linkedin": "https://www.linkedin.com/in/aashish-chapagain-166aa4239/",
    "summary": (
        "I build AI-first products with Python, focusing on ML/DL, RAG systems, and fine-tuning. "
        "I care about reliable pipelines, evaluation, and shipping models that solve real problems."
    ),
    "skills": [
        "Python",
        "Django",
        "Machine Learning",
        "Deep Learning",
        "RAG",
        "Fine-tuning",
        "Vector Databases",
    ],
}

PROJECTS = [
    {
        "name": "pypro",
        "stack": "Python",
        "link": "https://github.com/Aashish-Chapagain/pypro",
        "summary": "Python experiments and utilities.",
    },
    {
        "name": "c_program",
        "stack": "C",
        "link": "https://github.com/Aashish-Chapagain/c_program",
        "summary": "C practice projects and exercises.",
    },
    {
        "name": "numpy_",
        "stack": "Python",
        "link": "https://github.com/Aashish-Chapagain/numpy_",
        "summary": "Learning and practicing NumPy basics.",
    },
    {
        "name": "lifepatch",
        "stack": "HTML",
        "link": "https://github.com/Aashish-Chapagain/lifepatch",
        "summary": "Static web experiments and layouts.",
    },
    {
        "name": "simplechatbot",
        "stack": "Python",
        "link": "https://github.com/Aashish-Chapagain/simplechatbot",
        "summary": "A simple chatbot prototype.",
    },
    {
        "name": "microframework",
        "stack": "HTML",
        "link": "https://github.com/Aashish-Chapagain/microframework",
        "summary": "Minimal frontend framework exploration.",
    },
]

TIMELINE = [
    {
        "title": "Open to roles",
        "detail": "Looking for AI/ML engineer, LLM engineer, or AI backend roles.",
        "year": "2026",
    }
]


def home(request):
    return render(
        request,
        "portfolio_app/home.html",
        {
            "profile": PROFILE,
            "projects": PROJECTS[:3],
            "timeline": TIMELINE,
        },
    )


def about(request):
    return render(request, "portfolio_app/about.html", {"profile": PROFILE})


def projects(request):
    return render(
        request,
        "portfolio_app/projects.html",
        {"profile": PROFILE, "projects": PROJECTS},
    )


def _build_faq_snippet(message: str) -> str:
    keywords = {
        "rate": "Rates vary by scope, timeline, and complexity. Share details and I will quote quickly.",
        "budget": "I tailor work to your scope and budget. Share a range and timeline to start.",
        "availability": "I usually reply within 24-48 hours with current availability.",
        "stack": "I work with Python, ML/DL, RAG, fine-tuning, and Django for AI products.",
        "location": "I am based in Nepal and work remotely with global teams.",
    }

    lowered = message.lower()
    responses = [text for key, text in keywords.items() if key in lowered]
    if not responses:
        return ""

    return "\n\nFAQ:\n- " + "\n- ".join(responses)


def _send_contact_emails(name: str, email: str, phone: str, message: str) -> None:
    subject = f"New portfolio message from {name}"
    body = (
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Phone: {phone or 'N/A'}\n\n"
        f"Message:\n{message}"
    )

    owner_message = EmailMessage(
        subject=subject,
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.CONTACT_DESTINATION_EMAIL],
        reply_to=[email],
    )
    owner_message.send(fail_silently=False)

    auto_reply = (
        "Thanks for reaching out. I got your message and will reply soon."
        "\n\nIn the meantime, feel free to share project goals, timelines, and budget."
    )
    auto_reply += _build_faq_snippet(message)

    reply_message = EmailMessage(
        subject="Thanks for your message",
        body=auto_reply,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[email],
    )
    reply_message.send(fail_silently=False)


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data["name"],
                email=form.cleaned_data["email"],
                phone=form.cleaned_data["phone"],
                message=form.cleaned_data["message"],
            )
            try:
                _send_contact_emails(
                    name=form.cleaned_data["name"],
                    email=form.cleaned_data["email"],
                    phone=form.cleaned_data["phone"],
                    message=form.cleaned_data["message"],
                )
                messages.success(request, "Message sent. I will reply soon.")
            except Exception:
                messages.warning(
                    request,
                    "Message saved, but email delivery is not configured yet.",
                )
            form = ContactForm()
    else:
        form = ContactForm()

    return render(
        request,
        "portfolio_app/contact.html",
        {"profile": PROFILE, "form": form},
    )
