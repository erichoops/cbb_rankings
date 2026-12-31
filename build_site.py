from datetime import datetime
from zoneinfo import ZoneInfo

from cbb_rankings.methods.late_season import generate_rankings


df = generate_rankings()

# Ensure rank columns display as integers
rank_columns = [
    "Rank",
    "Projected Tournament Seed",
    "Predictive Rank",
    "Resume Rank",
]

for col in rank_columns:
    if col in df.columns:
        df[col] = df[col].round().astype("Int64")


# Stack the tournament seed header to keep its column compact
if "Projected Tournament Seed" in df.columns:
    df = df.rename(
        columns={
            "Projected Tournament Seed": "Projected Tournament Seed",
            "Eric_Hoops_Score": "EricHoops Score",
            "SOR": "Strength of Record",
            "WAB": "Wins Above Bubble",
            "resume_metric_avg": "Resume Average",
            "KP": "KenPom Rating",
            "TRK": "Torvik Rating",
            "predictive_metric_avg": "Predictive Average",
        }
    )


# Descriptions shown underneath table headers
# header_descriptions = {
#     "Eric_Hoops_Score": "Weighted selection metrics",
#     "SOR": "Strength of Record",
#     "WAB": "Wins Above Bubble",
#     "KP": "KenPom Rating",
#     "TRK": "Torvik Rating",
# }


# Add descriptions to matching column headers
# new_columns = []

# for col in df.columns:
#     if col in header_descriptions:
#         new_columns.append(
#             f"{col}<div class='column-desc'>" f"{header_descriptions[col]}</div>"
#         )
#     else:
#         new_columns.append(col)

# df.columns = new_columns


# Generate HTML table
table_html = df.to_html(
    index=False,
    classes="rankings-table",
    border=0,
    escape=False,
)


# Updated date in Eastern Time
updated = datetime.now(ZoneInfo("America/New_York")).strftime("%B %d, %Y, %I:%M %p ET")


html = f"""<!DOCTYPE html>
<html lang="en">
<head>

<script>
(function(w,d,s,l,i){{ 
    w[l]=w[l]||[];
    w[l].push({{'gtm.start': new Date().getTime(),event:'gtm.js'}});
    var f=d.getElementsByTagName(s)[0],
        j=d.createElement(s),
        dl=l!='dataLayer'?'&l='+l:'';
    j.async=true;
    j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;
    f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','GTM-NN8KLBLJ');
</script>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Eric Hoops College Basketball Rankings</title>

<link
    href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&display=swap"
    rel="stylesheet"
>

<link
    rel="stylesheet"
    href="https://cdn.datatables.net/1.13.8/css/dataTables.dataTables.min.css"
>

<style>

/* =========================
   Page
   ========================= */

body {{
    background-color: #2e3743;
    color: #f8fafc;
    font-family: "Segoe UI", Roboto, Helvetica, sans-serif;
    margin: 24px;
}}

.page-container {{
    max-width: 1150px;
    margin: 0 auto;
}}


/* =========================
   Header
   ========================= */

.dashboard-header {{
    margin: 0 auto 1.5rem auto;
}}

.season-label {{
    color: #60a5fa;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}}

.dashboard-header h1 {{
    font-family: "Montserrat", "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-weight: 700;
    font-size: clamp(1.7rem, 4vw, 2.4rem);
    letter-spacing: -0.04em;
    line-height: 1.2;
    margin: 0;
    color: #f8fafc;
}}


/* =========================
   Methodology
   ========================= */

.purpose-card {{
    margin-top: 1.25rem;
    padding: 1.1rem 1.4rem;
    background: #374151;
    border: 1px solid #475569;
    border-left: 4px solid #1d4ed8;
    border-radius: 8px;
    max-width: 850px;
}}

.purpose-card strong {{
    display: block;
    font-size: 0.75rem;
    color: #60a5fa;
    margin-bottom: 0.5rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}}

.purpose-card p {{
    margin: 0;
    font-size: 0.95rem;
    color: #e2e8f0;
    line-height: 1.65;
}}


/* =========================
   Updated date
   ========================= */

.subtitle {{
    display: inline-block;
    margin-top: 1rem;
    padding: 0.35rem 0.65rem;
    background: #1f2937;
    border: 1px solid #475569;
    border-radius: 5px;
    font-size: 0.8rem;
    color: #cbd5e1;
}}


/* =========================
   Table wrapper
   ========================= */

.table-wrapper {{
    width: 100%;
    max-width: 100%;
    border-radius: 10px;
    overflow-x: auto;
    background: #1e293b;
    border: 1px solid #475569;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.18);
}}


/* =========================
   Rankings table
   ========================= */

.rankings-table {{
    border-collapse: separate;
    border-spacing: 0;
    width: 100%;
    background: #f8fafc;
    color: #1e293b;
    table-layout: auto;
}}

.rankings-table th,
.rankings-table td {{
    padding: 11px 7px;
    text-align: center;
    border-bottom: 1px solid #2e3743;
    border-right: 1px solid #2e3743;
    font-variant-numeric: tabular-nums;
}}

.rankings-table th {{
    background: #e2e8f0;
    color: #334155;
    font-weight: 700;
    font-size: 0.76rem;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    white-space: normal;
    line-height: 1.3;
}}

.rankings-table th:first-child,
.rankings-table td:first-child {{
    border-left: 1px solid #2e3743;
}}

.rankings-table thead th {{
    border-top: 1px solid #2e3743;
    position: sticky;
    top: 0;
    z-index: 2;
    background: #e2e8f0;
}}

.rankings-table td {{
    font-size: 0.85rem;
    white-space: nowrap;
}}

.rankings-table tr:nth-child(even) {{
    background: #f1f5f9;
}}

.rankings-table tr:hover {{
    background: #dbeafe;
}}


/* =========================
   Team column
   ========================= */

.rankings-table th:nth-child(2),
.rankings-table td:nth-child(2) {{
    text-align: center;
    width: 90px;
    min-width: 90px;
    max-width: 90px;
}}


/* =========================
   Rank column
   ========================= */

.rankings-table th:nth-child(3),
.rankings-table td:nth-child(3) {{
    width: 96px;
    max-width: 96px;
}}

.rankings-table td:first-child {{
    font-weight: 800;
    color: #1d4ed8;
    font-size: 0.95rem;
}}


/* =========================
   Column descriptions
   ========================= */

.column-desc {{
    font-size: 0.65rem;
    font-weight: 400;
    letter-spacing: normal;
    text-transform: none;
    color: #64748b;
    margin-top: 4px;
    line-height: 1.3;
    white-space: normal;
}}


/* =========================
   Top 25 / Top 10
   ========================= */

.rankings-table tr.top-25 td:first-child {{
    background: #e0e7ff;
}}

.rankings-table tr.top-10 td:first-child {{
    color: #1e40af;
    border-left: 3px solid #1d4ed8;
}}


/* =========================
   DataTables
   ========================= */

.dataTables_wrapper {{
    color: #e2e8f0;
}}

.dataTables_wrapper .dataTables_filter,
.dataTables_wrapper .dataTables_length,
.dataTables_wrapper .dataTables_info,
.dataTables_wrapper .dataTables_paginate {{
    color: #cbd5e1;
}}


/* =========================
   Responsive - Mobile only
   ========================= */

@media (max-width: 768px) {{

    body {{
        margin: 0;
        padding: 12px;
        width: 100%;
    }}

    .page-container {{
        width: 100%;
        max-width: 100%;
    }}

    .dashboard-header {{
        margin-bottom: 1rem;
    }}

    .dashboard-header h1 {{
        font-size: clamp(1.45rem, 6vw, 1.9rem);
    }}

    .purpose-card {{
        padding: 1rem;
        max-width: 100%;
    }}

    .purpose-card p {{
        font-size: 0.88rem;
    }}

    .table-wrapper {{
        width: 100%;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
    }}

    .rankings-table {{
        width: 100%;
        min-width: 850px;
    }}

    .rankings-table th,
    .rankings-table td {{
        padding: 8px 9px;
        font-size: 0.75rem;
        white-space: nowrap;
    }}

    .rankings-table th {{
        font-size: 0.68rem;
    }}

    .column-desc {{
        font-size: 0.58rem;
    }}

}}


/* =========================
   Small phones
   ========================= */

@media (max-width: 400px) {{

    body {{
        padding: 8px;
    }}

    .rankings-table th,
    .rankings-table td {{
        padding: 7px;
    }}

    .column-desc {{
        font-size: 0.55rem;
    }}

}}

</style>

<script src="https://code.jquery.com/jquery-3.7.0.min.js"></script>
<script src="https://cdn.datatables.net/1.13.8/js/dataTables.min.js"></script>

</head>

<body>

<div class="page-container">

    <div class="dashboard-header">

        <div class="season-label">
            2026–27 Season
        </div>

        <h1>Eric Hoops College Basketball Rankings</h1>

        <div class="purpose-card">
            <strong>Methodology</strong>

            <p>
                These rankings combine resume-based metrics
                (what teams have accomplished) with predictive
                metrics (how strong they appear) to balance
                results and team quality. 
            </p>
        </div>

        <div class="subtitle">
            Updated {updated}
        </div>

    </div>

    <div class="table-wrapper">
        {table_html}
    </div>

</div>

<script>

$(document).ready(function() {{

    $('.rankings-table').DataTable({{
        paging: false,
        info: false,
        searching: false,
        ordering: true,
        autoWidth: false,
        order: [[0, 'asc']],

        columnDefs: [{{
            targets: '_all',
            orderSequence: ["asc", "desc"]
        }}],

        createdRow: function(row, data) {{
            const rank = Number(data[0]);

            if (rank <= 25) {{
                $(row).addClass('top-25');
            }}

            if (rank <= 10) {{
                $(row).addClass('top-10');
            }}
        }}
    }});

}});

</script>

</body>
</html>
"""


# Write website HTML
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Website successfully built: index.html")
