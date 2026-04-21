from datetime import date

from django.db import migrations


LEGACY_SEEDED_SLUGS = [
    "uae-corporate-tax-guide-2026",
    "business-setup-dubai-2026",
    "vat-compliance-tips-uae",
    "financial-planning-smes-uae",
    "economic-substance-regulations",
    "audit-preparation-guide",
]


DEFAULT_BLOG_AUTHOR = "Finora Editorial Team"


def build_article_html(intro, sections, closing):
    html_parts = [f"<p>{intro}</p>"]

    for section in sections:
        html_parts.append(f"<h2>{section['heading']}</h2>")

        for paragraph in section.get("paragraphs", []):
            html_parts.append(f"<p>{paragraph}</p>")

        bullets = section.get("bullets", [])
        if bullets:
            html_parts.append("<ul>")
            for bullet in bullets:
                html_parts.append(f"<li>{bullet}</li>")
            html_parts.append("</ul>")

    html_parts.append(f"<p>{closing}</p>")
    return "".join(html_parts)


BLOG_POSTS = [
    {
        "title": "Monthly Bookkeeping Checklist for UAE Businesses That Want Cleaner Reports",
        "slug": "monthly-bookkeeping-checklist-uae",
        "excerpt": "A practical month-end bookkeeping routine for UAE businesses that want timely reconciliations, cleaner ledgers, and more dependable reporting.",
        "category": "Bookkeeping Services",
        "cover_image": "services-accounting",
        "content": build_article_html(
            "Bookkeeping works best when it follows a rhythm. Businesses that close their books on time each month usually spot cash flow issues earlier, respond faster to compliance deadlines, and make better management decisions.",
            [
                {
                    "heading": "What a strong monthly close should cover",
                    "paragraphs": [
                        "A reliable monthly close is not only about data entry. It is the process of reviewing whether the numbers actually reflect what happened in the business during the period.",
                    ],
                    "bullets": [
                        "Reconcile every active bank account and payment gateway.",
                        "Review receivables and identify overdue customer balances.",
                        "Match supplier statements against the accounts payable ledger.",
                        "Post payroll, accruals, and routine month-end adjustments.",
                        "Check VAT treatment before reports are finalized.",
                    ],
                },
                {
                    "heading": "Why bookkeeping falls behind",
                    "paragraphs": [
                        "In many growing companies, bookkeeping slips because finance tasks are spread across operations, founders, and external vendors. When invoices, expense support, and payment records are not gathered in one workflow, errors build up quietly.",
                        "The cost is not limited to untidy books. Delayed bookkeeping can affect tax filing quality, audit readiness, budgeting, and management confidence in the numbers.",
                    ],
                },
                {
                    "heading": "When outsourcing makes sense",
                    "paragraphs": [
                        "If your team is spending too much time collecting records, cleaning ledgers, or explaining variances after the month has ended, it is often more efficient to move the process into a structured bookkeeping service.",
                    ],
                    "bullets": [
                        "You are closing late every month.",
                        "Reconciliations are incomplete or inconsistent.",
                        "Management reports change after they are first shared.",
                        "VAT and tax deadlines are being prepared from rushed data.",
                    ],
                },
            ],
            "Finora helps businesses build a bookkeeping process that is timely, documented, and usable by management, auditors, and tax teams alike.",
        ),
        "author_name": DEFAULT_BLOG_AUTHOR,
        "meta_title": "Monthly Bookkeeping Checklist for UAE Businesses | Finora",
        "meta_description": "Learn the month-end bookkeeping routine Finora recommends for UAE businesses that want accurate reports, reconciled balances, and smoother compliance work.",
        "read_time_minutes": 6,
        "published_at": date(2026, 4, 18),
        "featured": True,
        "is_published": True,
    },
    {
        "title": "How to Catch Up Backlog Accounts Without Disrupting Daily Operations",
        "slug": "catch-up-backlog-accounts-uae",
        "excerpt": "A clear approach to recovering overdue bookkeeping, reconciling missing periods, and bringing backlog accounts under control without freezing day-to-day finance work.",
        "category": "Backlog Accounts",
        "cover_image": "blog-business",
        "content": build_article_html(
            "Backlog accounts are rarely caused by one mistake. They usually build over time through missing support, delayed reconciliations, staff changes, system migrations, or a period of rapid growth when the books simply could not keep up.",
            [
                {
                    "heading": "Start with a recovery plan",
                    "paragraphs": [
                        "The first goal is to define the period that needs to be cleaned up and identify which balances are the highest risk. Bank accounts, VAT balances, receivables, payables, and suspense accounts usually need immediate attention.",
                    ],
                    "bullets": [
                        "List every open period that is incomplete.",
                        "Prioritize balances that affect tax, payroll, cash, and external reporting.",
                        "Separate historical cleanup work from current month processing.",
                    ],
                },
                {
                    "heading": "Protect current operations while cleaning the past",
                    "paragraphs": [
                        "One of the biggest risks in backlog projects is allowing the current month to become another problem period. A catch-up exercise works best when the business keeps current bookkeeping moving while the older periods are rebuilt methodically.",
                    ],
                },
                {
                    "heading": "What a backlog cleanup should deliver",
                    "paragraphs": [
                        "The real outcome is not only posting old transactions. Management should come out of the process with reconciled balances, documented assumptions, and a repeatable monthly close process that prevents the issue from returning.",
                    ],
                    "bullets": [
                        "Reconciled opening and closing balances.",
                        "Documented adjustments and working papers.",
                        "A clear handoff into regular monthly bookkeeping.",
                    ],
                },
            ],
            "Finora approaches backlog recovery as both a cleanup project and a process reset, so businesses can regain control without losing momentum.",
        ),
        "author_name": DEFAULT_BLOG_AUTHOR,
        "meta_title": "How to Catch Up Backlog Accounts in the UAE | Finora",
        "meta_description": "Finora explains how UAE businesses can recover delayed books, reconcile missing periods, and clear backlog accounts without disrupting ongoing operations.",
        "read_time_minutes": 7,
        "published_at": date(2026, 4, 15),
        "featured": True,
        "is_published": True,
    },
    {
        "title": "Audit Assistance in the UAE: What to Prepare Before the Auditor Arrives",
        "slug": "audit-assistance-preparation-uae",
        "excerpt": "A practical guide to audit assistance, including the schedules, reconciliations, and supporting records management should organize before an external audit begins.",
        "category": "Audit Assistance",
        "cover_image": "services-consulting",
        "content": build_article_html(
            "Audit pressure usually comes from timing, not from the concept of an audit itself. When schedules are incomplete and supporting records are scattered, even a straightforward audit can become disruptive for management.",
            [
                {
                    "heading": "The documents auditors ask for first",
                    "paragraphs": [
                        "Most audit teams begin by requesting a trial balance, lead schedules, bank reconciliations, customer and supplier listings, fixed asset support, payroll data, and tax-related reconciliations. Delays happen when those items are not prepared in a consistent format.",
                    ],
                },
                {
                    "heading": "Why audit assistance matters",
                    "paragraphs": [
                        "Audit assistance is not a replacement for the auditor. It is the support layer that helps management prepare, respond, and organize the finance side of the engagement so requests are handled properly and on time.",
                    ],
                    "bullets": [
                        "Prepare schedules in an auditor-friendly format.",
                        "Resolve obvious reconciliation gaps before fieldwork starts.",
                        "Track open queries and outstanding documents.",
                        "Coordinate responses across finance, HR, operations, and management.",
                    ],
                },
                {
                    "heading": "Where businesses lose time",
                    "paragraphs": [
                        "The most common bottlenecks are unreconciled control accounts, missing supporting documents, weak fixed asset registers, and unclear explanations for manual journal entries. Fixing those areas early shortens the entire audit cycle.",
                    ],
                },
            ],
            "Finora supports audit preparation by helping management organize schedules, strengthen reconciliations, and keep the audit process moving with less disruption.",
        ),
        "author_name": DEFAULT_BLOG_AUTHOR,
        "meta_title": "Audit Assistance in the UAE: What to Prepare First | Finora",
        "meta_description": "Finora outlines the reconciliations, schedules, and supporting documents UAE businesses should prepare before an external audit begins.",
        "read_time_minutes": 6,
        "published_at": date(2026, 4, 12),
        "featured": True,
        "is_published": True,
    },
    {
        "title": "VAT Registration in the UAE: When Your Business Should Register and What to Prepare",
        "slug": "vat-registration-uae-business-guide",
        "excerpt": "An easy-to-follow overview of VAT registration thresholds, supporting documents, and the practical preparation businesses should complete before applying.",
        "category": "VAT & Corporate Tax",
        "cover_image": "services-vat",
        "content": build_article_html(
            "VAT registration is one of the most important compliance milestones for a growing business in the UAE. The registration decision should not be treated as a last-minute filing task because the underlying records and documentation matter just as much as the application itself.",
            [
                {
                    "heading": "Know the turnover thresholds",
                    "paragraphs": [
                        "Businesses that cross the mandatory taxable turnover threshold need to register on time, while others may choose voluntary registration if they meet the lower qualifying threshold. Management should monitor rolling revenue instead of waiting until year-end.",
                    ],
                },
                {
                    "heading": "Prepare the finance records before applying",
                    "paragraphs": [
                        "A clean VAT registration process usually depends on having organized trade license details, owner documents, turnover support, business activity information, and reliable bookkeeping records that explain how the business has reached the registration threshold.",
                    ],
                    "bullets": [
                        "Current trade license and corporate documents.",
                        "Passport and Emirates ID details for key stakeholders where required.",
                        "Turnover support from accounting records and sales summaries.",
                        "Bank details and operational information for the application.",
                    ],
                },
                {
                    "heading": "Registration is only the beginning",
                    "paragraphs": [
                        "Once registered, the business must issue compliant invoices, maintain supporting records, reconcile VAT balances, and file returns accurately. Registration without a workable monthly VAT process often leads to avoidable errors later.",
                    ],
                },
            ],
            "Finora helps businesses prepare for VAT registration with cleaner records, complete documentation, and a practical compliance workflow after approval.",
        ),
        "author_name": DEFAULT_BLOG_AUTHOR,
        "meta_title": "VAT Registration in the UAE: What Businesses Should Prepare | Finora",
        "meta_description": "Finora explains when VAT registration becomes necessary in the UAE and what records, turnover support, and documents businesses should prepare first.",
        "read_time_minutes": 5,
        "published_at": date(2026, 4, 10),
        "featured": False,
        "is_published": True,
    },
    {
        "title": "Corporate Tax Registration and Filing in the UAE: A Practical Compliance Calendar",
        "slug": "corporate-tax-registration-filing-calendar-uae",
        "excerpt": "A practical look at how UAE businesses can prepare for corporate tax registration, maintain records during the year, and approach filing deadlines with fewer surprises.",
        "category": "VAT & Corporate Tax",
        "cover_image": "services-vat",
        "content": build_article_html(
            "Corporate tax compliance becomes easier when it is managed as a calendar, not as a year-end scramble. Registration, bookkeeping quality, supporting schedules, and filing readiness all depend on decisions made long before the deadline arrives.",
            [
                {
                    "heading": "Build the registration file properly",
                    "paragraphs": [
                        "Before registration, businesses should confirm entity information, trade license details, ownership records, and the accounting basis used in the books. Incomplete records at this stage often create delays later when return preparation begins.",
                    ],
                },
                {
                    "heading": "Keep the books filing-ready throughout the year",
                    "paragraphs": [
                        "Corporate tax filings depend on dependable financial records. Month-end reconciliations, documented adjustments, and a clear separation between business and non-business expenses make the eventual filing process far smoother.",
                    ],
                    "bullets": [
                        "Reconcile bank accounts and major control balances monthly.",
                        "Retain support for related-party transactions and unusual journals.",
                        "Review expense classifications before year-end.",
                        "Maintain management accounts that can be traced to the ledger.",
                    ],
                },
                {
                    "heading": "Plan backwards from the filing deadline",
                    "paragraphs": [
                        "The best filing calendars leave room for internal review, management questions, and final adjustments. Waiting until the deadline month increases the risk of rushed numbers and missing support.",
                    ],
                },
            ],
            "Finora supports businesses through corporate tax registration and filing by combining clean bookkeeping, practical timelines, and hands-on compliance support.",
        ),
        "author_name": DEFAULT_BLOG_AUTHOR,
        "meta_title": "Corporate Tax Registration and Filing Calendar for UAE Businesses | Finora",
        "meta_description": "Finora shares a practical approach to corporate tax registration, recordkeeping, and filing preparation for UAE businesses.",
        "read_time_minutes": 6,
        "published_at": date(2026, 4, 7),
        "featured": False,
        "is_published": True,
    },
]


def refresh_blog_posts(apps, schema_editor):
    BlogPost = apps.get_model("finoraapp", "BlogPost")

    new_slugs = []

    for entry in BLOG_POSTS:
        BlogPost.objects.update_or_create(
            slug=entry["slug"],
            defaults=entry,
        )
        new_slugs.append(entry["slug"])

    BlogPost.objects.filter(slug__in=LEGACY_SEEDED_SLUGS).exclude(slug__in=new_slugs).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("finoraapp", "0003_blogpost_rich_content_and_seo"),
    ]

    operations = [
        migrations.RunPython(refresh_blog_posts, migrations.RunPython.noop),
    ]
