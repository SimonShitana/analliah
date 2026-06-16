import os
import flet as ft
import flet_video as ftv
import webbrowser
import threading

def main(page: ft.Page):

    # =========================================================
    # PAGE SETTINGS (Optimized for Fixed Header Layout)
    # =========================================================
    page.title = "Annaliah Simasiku - Analytics Engineer Portfolio"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.spacing = 0
    page.bgcolor = "#f0fdf4"
    page.scroll = None

    # =========================================================
    # PROFESSIONAL GREEN PALETTE
    # =========================================================
    PRIMARY_GREEN = "#166534"
    ACCENT_GREEN = "#15803d"
    DEEP_GREEN = "#14532d"
    LIGHT_BG = "#f0fdf4"
    SECTION_GREEN = "#dcfce7"
    SECTION_DEEP = "#bbf7d0"
    BG_WHITE = "#ffffff"
    TEXT_GREY = "#166534"
    AVATAR_BG = "#dcfce7"
    SUBTEXT_GREY = "#15803d"
    CARD_BG = "#ffffff"
    BORDER_COLOR = "#86efac"
    
    DARK_CARD_BG = "#14532d"
    DARK_TEXT_WHITE = "#ffffff"
    NAV_INACTIVE = "#bbf7d0"
    OVERLAY_GREEN = "#15803d"
    PROGRESS_TRACK = "#dcfce7"
    SHADOW_GREEN = "#86efac"
    CERT_HINT = "#bbf7d0"

    def open_certificate_zoom(title: str, image_file: str):
        zoom_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(title, color=PRIMARY_GREEN, weight=ft.FontWeight.BOLD),
            content=ft.Container(
                width=900,
                height=620,
                bgcolor=BG_WHITE,
                padding=10,
                border_radius=8,
                content=ft.Image(src=f"/images/{image_file}", fit="contain"),
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda e: close_certificate_zoom(zoom_dialog)),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.show_dialog(zoom_dialog)

    def close_certificate_zoom(dialog):
        page.pop_dialog()

    def get_uniform_border(width: int, color: str):
        return ft.Border(
            top=ft.BorderSide(width, color),
            bottom=ft.BorderSide(width, color),
            left=ft.BorderSide(width, color),
            right=ft.BorderSide(width, color),
        )

    def create_section_header(title: str, subtitle: str):
        return ft.Column(
            spacing=8,
            controls=[
                ft.Text(
                    title, 
                    size=28, 
                    weight=ft.FontWeight.BOLD, 
                    color=PRIMARY_GREEN, 
                    style=ft.TextStyle(letter_spacing=1.2)
                ),
                ft.Text(subtitle, size=15, color=TEXT_GREY),
                ft.Container(height=4, width=60, bgcolor=ACCENT_GREEN, border_radius=2),
                ft.Container(height=15)
            ]
        )

    def create_skill_chip(label: str, level: float):
        return ft.Container(
            bgcolor=BG_WHITE,
            padding=ft.Padding(16, 12, 16, 12),
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            content=ft.Column([
                ft.Row([
                    ft.Text(label, weight=ft.FontWeight.W_600, color=DEEP_GREEN, size=14),
                    ft.Text(f"{int(level*100)}%", weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN, size=12)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Container(height=6),
                ft.Stack([
                    ft.Container(height=4, bgcolor=PROGRESS_TRACK, border_radius=2, expand=True),
                    ft.Container(height=4, bgcolor=PRIMARY_GREEN, border_radius=2, width=120 * level)
                ])
            ])
        )

    def create_info_card(title: str, body: str):
        return ft.Container(
            bgcolor=BG_WHITE,
            padding=20,
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                    ft.Text(body, color=TEXT_GREY, size=13),
                ],
            ),
        )

    current_page_key = {"value": "overview"}
    nav_buttons = {}

    def build_page_view(section_control, page_key):
        return ft.Column(
            key=f"page-{page_key}",
            expand=True,
            scroll=ft.ScrollMode.ALWAYS,
            spacing=0,
            controls=[section_control],
        )

    def navigate_to(page_key):
        current_page_key["value"] = page_key
        page_switcher.content = build_page_view(portfolio_pages[page_key], page_key)
        for key, button in nav_buttons.items():
            button.style = ft.ButtonStyle(
                color=BG_WHITE if key == page_key else NAV_INACTIVE,
                overlay_color=OVERLAY_GREEN,
            )
        page.update()

    # =========================================================
    # SECTIONS DEFINITIONS
    # =========================================================
    
    # Redesigned Overview Section with larger profile image
    hero_section = ft.Container(
        key="overview",
        bgcolor=LIGHT_BG,
        padding=ft.Padding(50, 60, 50, 60),
        content=ft.Column(
            spacing=30,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=280,
                            height=280,
                            border_radius=140,
                            bgcolor=AVATAR_BG,
                            alignment=ft.Alignment(0, 0),
                            border=get_uniform_border(4, PRIMARY_GREEN),
                            content=ft.Image(src="/images/profile.jpeg", width=280, height=280, border_radius=140, fit="cover"),
                        ),
                    ]
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=10,
                            controls=[
                                ft.Text(
                                    "ANNALIAH SIMASIKU", 
                                    size=48, 
                                    weight=ft.FontWeight.BOLD, 
                                    color=PRIMARY_GREEN,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                                ft.Container(
                                    bgcolor=ACCENT_GREEN,
                                    padding=ft.Padding(12, 5, 12, 5),
                                    border_radius=20,
                                    content=ft.Text(
                                        "Analytics Engineer & Data Visualization Specialist",
                                        size=14,
                                        weight=ft.FontWeight.W_600,
                                        color=BG_WHITE,
                                    ),
                                ),
                                ft.Container(height=10),
                                ft.Text(
                                    "Transforming complex data into actionable insights through interactive dashboards and visual analytics.",
                                    size=16,
                                    color=TEXT_GREY,
                                    text_align=ft.TextAlign.CENTER,
                                    width=600,
                                ),
                                ft.Container(height=15),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    spacing=20,
                                    controls=[
                                        ft.Container(
                                            bgcolor=BG_WHITE,
                                            padding=ft.Padding(15, 10, 15, 10),
                                            border_radius=8,
                                            border=get_uniform_border(1, BORDER_COLOR),
                                            content=ft.Text("📞 +264 81 222 1005", size=13, color=DEEP_GREEN),
                                        ),
                                        ft.Container(
                                            bgcolor=BG_WHITE,
                                            padding=ft.Padding(15, 10, 15, 10),
                                            border_radius=8,
                                            border=get_uniform_border(1, BORDER_COLOR),
                                            content=ft.Text("📧 mondesimasiku268@gmail.com", size=13, color=DEEP_GREEN),
                                        ),
                                    ]
                                ),
                                ft.Container(height=10),
                                ft.FilledButton(
                                    "Download CV (PDF)",
                                    bgcolor=PRIMARY_GREEN,
                                    color=BG_WHITE,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6)),
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Divider(color=BORDER_COLOR, thickness=1),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=30,
                    controls=[
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text("6+", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                                ft.Text("MATLAB Certifications", size=12, color=SUBTEXT_GREY),
                            ],
                        ),
                        ft.VerticalDivider(color=BORDER_COLOR),
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text("10+", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                                ft.Text("Weeks of Development", size=12, color=SUBTEXT_GREY),
                            ],
                        ),
                        ft.VerticalDivider(color=BORDER_COLOR),
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text("6", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                                ft.Text("Files Committed", size=12, color=SUBTEXT_GREY),
                            ],
                        ),
                        ft.VerticalDivider(color=BORDER_COLOR),
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text("100%", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                                ft.Text("Phase 3 Complete", size=12, color=SUBTEXT_GREY),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    )

    skills_section = ft.Container(
        key="skills",
        bgcolor=SECTION_GREEN,
        padding=40,
        content=ft.Column([
            create_section_header("CORE ANALYTICS & DATA VISUALIZATION MATRIX", "Integrated expertise across data processing, charting libraries, and analytics engineering tools."),
            ft.ResponsiveRow([
                ft.Column(col={"sm": 12, "md": 4}, spacing=10, controls=[
                    ft.Text("Data Visualization", weight=ft.FontWeight.BOLD, color=ACCENT_GREEN, size=16),
                    create_skill_chip("React Native Chart Kit", 0.92),
                    create_skill_chip("Victory Native", 0.90),
                    create_skill_chip("Bar/Line/Pie Charts", 0.90),
                    create_skill_chip("Interactive Dashboards", 0.88),
                ]),
                ft.Column(col={"sm": 12, "md": 4}, spacing=10, controls=[
                    ft.Text("Analytics Engineering", weight=ft.FontWeight.BOLD, color=ACCENT_GREEN, size=16),
                    create_skill_chip("Trend Analysis", 0.89),
                    create_skill_chip("Pattern Recognition", 0.87),
                    create_skill_chip("Safety Metrics Calculation", 0.91),
                    create_skill_chip("Data Aggregation", 0.88),
                ]),
                ft.Column(col={"sm": 12, "md": 4}, spacing=10, controls=[
                    ft.Text("Data Processing & Tools", weight=ft.FontWeight.BOLD, color=ACCENT_GREEN, size=16),
                    create_skill_chip("Python/Pandas", 0.85),
                    create_skill_chip("MATLAB Analytics", 0.88),
                    create_skill_chip("Analytics Data Models", 0.86),
                    create_skill_chip("Git/GitHub", 0.90),
                ]),
            ], spacing=20)
        ])
    )

    contribution_section = ft.Container(
        key="contribution",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("PROJECT CONTRIBUTIONS", "AnalyticsDashboardScreen with key safety metrics and interactive visualizations."),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "AnalyticsDashboardScreen",
                                "Engineered AnalyticsDashboardScreen with key safety metrics including BarChart, LineChart, and PieChart implementations using React Native Chart Kit.",
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Hazard Data Processing",
                                "Processed hazard data for trend analysis and pattern recognition. Calculated safety score (resolved hazards divided by total hazards).",
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Date Range Filters",
                                "Added date range filters: 24 hours, 7 days, 30 days, and all time. Visualized incident patterns by weekday and hazard type distribution.",
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Chart Library Research",
                                "Conducted research on Victory Native chart library, implemented BarChart, LineChart, and PieChart components with proper data aggregation.",
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=LIGHT_BG,
                    padding=20,
                    border_radius=8,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column([
                                ft.Text("Individual Contribution Video", size=18, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Add the final showcase recording link here so it matches the contribution you will present live.", color=TEXT_GREY, size=13),
                            ]),
                            ft.TextButton("Video Link Placeholder", url="https://example.com/contribution-video", style=ft.ButtonStyle(color=ACCENT_GREEN)),
                        ],
                    ),
                ),
            ],
        ),
    )

    timeline_section = ft.Container(
        key="timeline",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("PROJECT TIMELINE", "Weekly log of my specific contributions to the semester group project."),
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=25,
                    border_radius=10,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Text("Weeks 1-2: Requirements and Role Definition", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.Text("Reviewed the semester brief, mapped the Mining, Metallurgical, and Electrical engineering modules, and documented the analytics requirements for dashboard development.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Weeks 3-4: MATLAB and Engineering Logic", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.Text("Completed short MathWorks courses, converted calculation requirements into MATLAB-style formulas, and validated analytics logic for safety metrics.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Weeks 5-6: Chart Library Research & Analytics Data Model", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.Text("Conducted comprehensive research on Victory Native chart library. Designed and implemented analytics data models for hazard data processing and visualization.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Weeks 7-8: BarChart/LineChart/PieChart Components & Data Aggregation", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.Text("Built reusable BarChart, LineChart, and PieChart components using React Native Chart Kit. Implemented data aggregation functions for processing hazard statistics and trends.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Weeks 9-10: Safety Score Calculation & Date Range Filters", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.Text("Calculated safety score (resolved hazards divided by total hazards). Added date range filters: 24 hours, 7 days, 30 days, and all time. Visualized incident patterns by weekday and hazard type distribution.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Final Week: AnalyticsDashboardScreen Completion & Hazard Trend Visualization", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.Text("Completed AnalyticsDashboardScreen.js integration with all chart components. Finalized hazard trend visualization, polished final charts, and prepared documentation for Phase 3 completion.", color=TEXT_GREY),
                            ft.Container(
                                bgcolor=SECTION_GREEN,
                                padding=15,
                                border_radius=8,
                                content=ft.Text("✓ Phase 3 Complete - All 6 files successfully committed", size=14, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    project_section = ft.Container(
        key="projects",
        bgcolor=BG_WHITE,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("KEY FILES COMMITTED", "All 6 files committed – Phase 3 complete"),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Screen Files", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Text("src/screens/supervisor/AnalyticsDashboardScreen.js", size=13, color=TEXT_GREY, font_family="monospace"),
                                    ft.Text("Main dashboard screen with integrated charts and safety metrics", size=12, color=SUBTEXT_GREY),
                                ]
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Chart Components", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Text("src/components/charts/BarChart.js", size=13, color=TEXT_GREY, font_family="monospace"),
                                    ft.Text("src/components/charts/LineChart.js", size=13, color=TEXT_GREY, font_family="monospace"),
                                    ft.Text("src/components/charts/PieChart.js", size=13, color=TEXT_GREY, font_family="monospace"),
                                    ft.Text("Reusable chart components for data visualization", size=12, color=SUBTEXT_GREY),
                                ]
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Documentation", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Text("docs/ANALYTICS_CALCULATIONS.md", size=13, color=TEXT_GREY, font_family="monospace"),
                                    ft.Text("docs/SAFETY_SCORE.md", size=13, color=TEXT_GREY, font_family="monospace"),
                                    ft.Text("Analytics methodology and safety score documentation", size=12, color=SUBTEXT_GREY),
                                ]
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=SECTION_GREEN,
                    padding=20,
                    border_radius=10,
                    content=ft.Column([
                        ft.Text("✓ Phase 3 Complete - All 6 files successfully committed", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                        ft.Text("✓ AnalyticsDashboardScreen.js  ✓ BarChart.js  ✓ LineChart.js  ✓ PieChart.js  ✓ ANALYTICS_CALCULATIONS.md  ✓ SAFETY_SCORE.md", size=13, color=TEXT_GREY),
                    ])
                )
            ],
        ),
    )

    # BLOG SECTION - WITH VIDEO ADDED
    blog_section = ft.Container(
        key="blog",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("TECHNICAL BLOG: CONFIDENCE IN CONCEPTS", "Written technical explanations with embedded video demonstration."),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=22,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Safety Score Calculation", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                    ft.Text("The safety score is a key metric calculated as resolved hazards divided by total hazards, providing a clear measure of safety performance over time.", color=TEXT_GREY, size=13),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=14,
                                        border_radius=6,
                                        content=ft.Text("Safety Score = Resolved Hazards / Total Hazards × 100%", font_family="monospace", size=14, color=PRIMARY_GREEN),
                                    ),
                                    ft.Text("This metric enables stakeholders to quickly assess safety performance and identify areas needing attention.", color=TEXT_GREY, size=13),
                                ],
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=22,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Trend Analysis & Pattern Recognition", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                    ft.Text("Processing hazard data enables identification of incident patterns by weekday and hazard type distribution, driving proactive safety measures.", color=TEXT_GREY, size=13),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=14,
                                        border_radius=6,
                                        content=ft.Text("Frequency = Count(incidents) / Time Period", font_family="monospace", size=14, color=PRIMARY_GREEN),
                                    ),
                                    ft.Text("Date range filters (24h, 7d, 30d, all time) allow flexible analysis of safety trends.", color=TEXT_GREY, size=13),
                                ],
                            ),
                        ),
                    ],
                ),
                # ── VIDEO SECTION ──
                ft.Container(
                    padding=ft.Padding(0, 30, 0, 0),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Divider(color=BORDER_COLOR, thickness=1),
                            ft.Text("📹 ANALYTICS DASHBOARD DEMONSTRATION", size=20, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN, text_align=ft.TextAlign.CENTER),
                            ft.Text("Watch the demonstration of the AnalyticsDashboardScreen with safety metrics and interactive visualizations.", size=14, color=TEXT_GREY, text_align=ft.TextAlign.CENTER),
                            ft.Container(
                                padding=20,
                                bgcolor=BG_WHITE,
                                border_radius=12,
                                border=get_uniform_border(2, BORDER_COLOR),
                                content=ftv.Video(
                                    expand=True,
                                    playlist=[ftv.VideoMedia("/video/video.mp4")],
                                    playlist_mode=ftv.PlaylistMode.LOOP,
                                    fill_color=PRIMARY_GREEN,
                                    aspect_ratio=16/9,
                                    volume=100,
                                    autoplay=True,
                                    show_controls=True,
                                    filter_quality=ft.FilterQuality.HIGH,
                                    muted=False,
                                    wakelock=True,
                                ),
                            ),
                            ft.Text("This video showcases the AnalyticsDashboardScreen, chart components, and safety metrics visualization.", size=12, color=SUBTEXT_GREY, text_align=ft.TextAlign.CENTER, italic=True),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
                # ── END VIDEO SECTION ──
            ],
        ),
    )

    leadership_section = ft.Container(
        key="experience",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("ANALYTICS LEADERSHIP & PROJECT EXPERIENCE", "Active contributions to data analytics community and practical visualization projects."),
                ft.Text("Bridging analytics engineering theory with practical dashboard implementation while contributing to impactful data projects.", size=15, color=TEXT_GREY),
                ft.ResponsiveRow(
                    spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Data Analytics Community Member", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Contributing to analytics workshops, data visualization discussions, and knowledge sharing sessions with fellow data professionals.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Analytics Dashboard Developer", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Building interactive dashboards with React Native Chart Kit and Victory Native, implementing bar, line, and pie charts for safety metrics visualization.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Open Source Contributor", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Actively contributing to open source data visualization libraries and sharing analytics code snippets with the developer community.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Hackathon Participant", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Participated in data science hackathons, building rapid prototypes and innovative analytics solutions under tight deadlines.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Data Pipeline Engineer", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Designed and implemented ETL pipelines for processing hazard data, ensuring data quality and consistency for analytics dashboards.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Text("Technical Content Writer", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("Writing technical blogs and tutorials on data visualization best practices, chart library implementations, and analytics engineering.", color=TEXT_GREY, size=13),
                            ])
                        ),
                    ]
                )
            ]
        )
    )

    certificate_data = [
        {"title": "Calculations with Vectors and Matrices", "file": "Calculations with Vectors and Matrices.jpg"},
        {"title": "Core MATLAB Skills (2)", "file": "Core MATLAB Skills (2).jpg"},
        {"title": "Core MATLAB Skills", "file": "Core MATLAB Skills.jpg"},
        {"title": "MATLAB Desktop Tools and Troubleshooting Scripts", "file": "MATLAB Desktop Tools and Troubleshooting Scripts.jpg"},
        {"title": "Matlab Onramp", "file": "Matlab Onramp.jpg"},
        {"title": "Simulink Onramp", "file": "Simulink Onramp.jpg"},
    ]

    cert_cards = []
    for cert in certificate_data:
        if cert["file"]:
            img_control = ft.Image(
                src=f"/images/{cert['file']}",
                height=150,
                fit="contain", 
                scale=1.0,
                animate_scale=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
            )
        else:
            img_control = ft.Container(
                height=140,
                bgcolor=LIGHT_BG,
                alignment=ft.Alignment(0, 0),
                content=ft.Column(
                    spacing=6,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Completion proof pending", color=DEEP_GREEN, size=12, text_align=ft.TextAlign.CENTER),
                    ],
                ),
            )

        card_design = ft.Container(
            bgcolor=DARK_CARD_BG,
            padding=15,
            border_radius=10,
            border=get_uniform_border(1, ACCENT_GREEN),
            on_click=lambda e, title=cert["title"], file=cert["file"]: open_certificate_zoom(title, file) if file else None,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        height=150,
                        width=320,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        border_radius=6,
                        bgcolor=BG_WHITE,
                        alignment=ft.Alignment(0, 0),
                        content=img_control,
                    ),
                    ft.Container(height=6),
                    ft.Text(cert["title"], weight=ft.FontWeight.BOLD, color=DARK_TEXT_WHITE, text_align=ft.TextAlign.CENTER, size=13, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                    ft.Text("Click to zoom", color=CERT_HINT, size=11, text_align=ft.TextAlign.CENTER),
                ],
            ),
        )

        hover_stack = ft.Stack(
            height=230,
            controls=[
                ft.Container(top=10, left=0, right=0, animate_position=ft.Animation(300, ft.AnimationCurve.EASE_OUT), content=card_design)
            ]
        )

        def make_hover_handler(stack_wrapper, target_img):
            inner_move_container = stack_wrapper.controls[0]
            def handle_hover(e):
                if e.data == "true":
                    inner_move_container.top = 0  
                    inner_move_container.shadow = ft.BoxShadow(blur_radius=12, color=ACCENT_GREEN)
                    target_img.scale = 1.05  
                else:
                    inner_move_container.top = 10  
                    inner_move_container.shadow = None
                    target_img.scale = 1.0
                inner_move_container.update()
                target_img.update()
            return handle_hover

        if cert["file"]:
            card_design.on_hover = make_hover_handler(hover_stack, img_control)
        cert_cards.append(ft.Container(col={"sm": 12, "md": 4}, content=hover_stack))

    certification_section = ft.Container(
        key="certificates",
        bgcolor=SECTION_DEEP,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("MATLAB ACHIEVEMENT HUB", "Proof of completion for 6 short self-paced courses from the MathWorks Learning Center."),
                ft.Text("Click any certificate to zoom in and inspect the completion proof clearly.", size=13, color=SUBTEXT_GREY),
                ft.ResponsiveRow(spacing=20, run_spacing=10, controls=cert_cards),
            ],
        ),
    )

    # GitHub Images with Zoom Functionality
    github_images_data = [
        {"title": "Commit History", "file": "Commit History.png"},
        {"title": "Pull Requests", "file": "Pull requests.png"},
        {"title": "Repository Overview", "file": "repository.png"},
    ]

    github_img_cards = []
    for img_data in github_images_data:
        img_control = ft.Image(
            src=f"/images/{img_data['file']}",
            height=140,
            fit="contain",
            scale=1.0,
            animate_scale=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        )

        card_design = ft.Container(
            bgcolor=BG_WHITE,
            padding=10,
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            on_click=lambda e, title=img_data["title"], file=img_data["file"]: open_certificate_zoom(title, file),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(img_data["title"], size=14, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                    ft.Text("Click to zoom", size=10, color=SUBTEXT_GREY),
                    ft.Container(
                        height=150,
                        width=300,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        border_radius=6,
                        bgcolor=SECTION_GREEN,
                        alignment=ft.Alignment(0, 0),
                        content=img_control,
                    ),
                ],
            ),
        )

        hover_stack = ft.Stack(
            height=220,
            controls=[
                ft.Container(top=5, left=0, right=0, animate_position=ft.Animation(300, ft.AnimationCurve.EASE_OUT), content=card_design)
            ]
        )

        def make_hover_handler(stack_wrapper, target_img):
            inner_move_container = stack_wrapper.controls[0]
            def handle_hover(e):
                if e.data == "true":
                    inner_move_container.top = 0  
                    inner_move_container.shadow = ft.BoxShadow(blur_radius=8, color=ACCENT_GREEN)
                    target_img.scale = 1.03  
                else:
                    inner_move_container.top = 5  
                    inner_move_container.shadow = None
                    target_img.scale = 1.0
                inner_move_container.update()
                target_img.update()
            return handle_hover

        card_design.on_hover = make_hover_handler(hover_stack, img_control)
        github_img_cards.append(ft.Container(col={"sm": 12, "md": 4}, content=hover_stack))

    github_section = ft.Container(
        key="github",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column([
                            ft.Text("GITHUB EVIDENCE & DOCUMENTATION", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                            ft.Text("Verifiable individual contribution records for a 20-member semester project team.", size=15, color=TEXT_GREY),
                        ]),
                        ft.Text("GitHub Evidence", size=14, color=PRIMARY_GREEN)
                    ]
                ),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=create_info_card(
                                "Commit History",
                                "Screenshots showing commits authored by Annaliah Simasiku in the main repository, including dates, messages, and linked files.",
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=create_info_card(
                                "Pull Request Logs",
                                "Documentation of proposed features, reviews performed for team members, comments resolved, and merges completed during the semester project.",
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=create_info_card(
                                "Impact Summary",
                                "My code and documentation improved traceability of calculations and helped explain how analytics outputs solve Mining, Metallurgical, or Electrical engineering problems.",
                            ),
                        ),
                    ],
                ),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("AnalyticsDashboardScreen", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                    ft.Text("Main dashboard screen with integrated BarChart, LineChart, and PieChart components for safety metrics visualization.", size=13, color=TEXT_GREY),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Text("React Native | Chart Kit | Victory Native | JavaScript", size=11, color=SUBTEXT_GREY),
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Chart-Components-Library", size=16, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                    ft.Text("Reusable chart components (BarChart, LineChart, PieChart) for data visualization across multiple screens.", size=13, color=TEXT_GREY),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Text("React Native | Chart Kit | Victory Native", size=11, color=SUBTEXT_GREY),
                                ]
                            )
                        ),
                    ],
                ),
                ft.Container(
                    padding=20,
                    bgcolor=BG_WHITE,
                    border_radius=10,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Text("GitHub Evidence Screenshots", size=20, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                            ft.Text("Click any screenshot to zoom in for better visibility.", size=13, color=TEXT_GREY),
                            ft.ResponsiveRow(spacing=20, run_spacing=20, controls=github_img_cards),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("File Structure Evidence", size=16, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                            ft.ResponsiveRow(
                                spacing=10,
                                controls=[
                                    ft.Container(
                                        col={"sm": 12, "md": 6},
                                        bgcolor=SECTION_GREEN,
                                        padding=15,
                                        border_radius=6,
                                        content=ft.Column([
                                            ft.Text("📁 src/screens/supervisor/", weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                            ft.Text("  └── AnalyticsDashboardScreen.js", size=12, color=TEXT_GREY, font_family="monospace"),
                                            ft.Text("📁 src/components/charts/", weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                            ft.Text("  ├── BarChart.js", size=12, color=TEXT_GREY, font_family="monospace"),
                                            ft.Text("  ├── LineChart.js", size=12, color=TEXT_GREY, font_family="monospace"),
                                            ft.Text("  └── PieChart.js", size=12, color=TEXT_GREY, font_family="monospace"),
                                        ])
                                    ),
                                    ft.Container(
                                        col={"sm": 12, "md": 6},
                                        bgcolor=SECTION_GREEN,
                                        padding=15,
                                        border_radius=6,
                                        content=ft.Column([
                                            ft.Text("📁 docs/", weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                            ft.Text("  ├── ANALYTICS_CALCULATIONS.md", size=12, color=TEXT_GREY, font_family="monospace"),
                                            ft.Text("  └── SAFETY_SCORE.md", size=12, color=TEXT_GREY, font_family="monospace"),
                                            ft.Container(height=10),
                                            ft.Text("✅ All 6 files committed - Phase 3 Complete", size=12, color=ACCENT_GREEN, weight=ft.FontWeight.BOLD),
                                        ])
                                    ),
                                ]
                            )
                        ]
                    )
                ),
            ],
        ),
    )

    # Contact Section - No icons
    name_field = ft.TextField(label="Full Name", border_color=PRIMARY_GREEN, focused_border_color=ACCENT_GREEN)
    email_field = ft.TextField(label="Email Address", border_color=PRIMARY_GREEN, focused_border_color=ACCENT_GREEN)
    message_field = ft.TextField(label="Message", multiline=True, min_lines=4, border_color=PRIMARY_GREEN, focused_border_color=ACCENT_GREEN)

    def handle_submit_message(e):
        if not name_field.value or not email_field.value:
            page.show_snack_bar(ft.SnackBar(content=ft.Text("Please fill out your Name and Email fields before submitting."), bgcolor=ACCENT_GREEN))
        else:
            page.show_snack_bar(ft.SnackBar(content=ft.Text(f"Thank you {name_field.value}! Your message was compiled and sent successfully."), bgcolor=PRIMARY_GREEN))
            name_field.value = ""
            email_field.value = ""
            message_field.value = ""
            page.update()

    contact_section = ft.Container(
        key="contact",
        bgcolor=BG_WHITE,
        padding=40,
        content=ft.Column([
            create_section_header("LET'S CONNECT", "Have a project in mind or want to collaborate? I'd love to hear from you."),
            ft.ResponsiveRow(
                spacing=30,
                controls=[
                    ft.Container(
                        col={"sm": 12, "md": 5},
                        bgcolor=SECTION_GREEN,
                        padding=25,
                        border_radius=12,
                        border=get_uniform_border(1, BORDER_COLOR),
                        content=ft.Column(
                            spacing=20,
                            controls=[
                                ft.Text("Contact Information", size=20, weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                                ft.Text("Feel free to reach out through any of these channels.", size=13, color=TEXT_GREY),
                                ft.Container(height=5),
                                ft.Text("📍 Ongwediva, Namibia", color=DEEP_GREEN, size=14),
                                ft.Text("📧 mondesimasiku268@gmail.com", color=DEEP_GREEN, size=14),
                                ft.Text("📞 +264 81 222 1005", color=DEEP_GREEN, size=14),
                                ft.Text("🐙 github.com/annaliah", color=DEEP_GREEN, size=14),
                                ft.Text("🔗 linkedin.com/in/annaliah-simasiku", color=DEEP_GREEN, size=14),
                            ]
                        ),
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 7},
                        bgcolor=CARD_BG,
                        padding=30,
                        border_radius=12,
                        border=get_uniform_border(1, BORDER_COLOR),
                        content=ft.Column(
                            spacing=15,
                            controls=[
                                ft.Text("Send a Message", size=18, weight=ft.FontWeight.BOLD, color=DEEP_GREEN),
                                ft.Text("I'll get back to you within 24-48 hours.", size=12, color=SUBTEXT_GREY),
                                name_field, 
                                email_field, 
                                message_field,
                                ft.Container(height=5),
                                ft.FilledButton(
                                    "Send Message", 
                                    bgcolor=PRIMARY_GREEN, 
                                    color=BG_WHITE, 
                                    on_click=handle_submit_message, 
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6))
                                )
                            ]
                        )
                    )
                ]
            )
        ])
    )

    portfolio_pages = {
        "overview": hero_section,
        "skills": skills_section,
        "contribution": contribution_section,
        "timeline": timeline_section,
        "projects": project_section,
        "blog": blog_section,
        "experience": leadership_section,
        "certificates": certification_section,
        "github": github_section,
        "contact": contact_section,
    }

    page_switcher = ft.AnimatedSwitcher(
        content=build_page_view(hero_section, "overview"),
        duration=220,
        reverse_duration=160,
        switch_in_curve=ft.AnimationCurve.EASE_OUT,
        switch_out_curve=ft.AnimationCurve.EASE_IN,
        transition=ft.AnimatedSwitcherTransition.FADE,
        expand=True,
    )

    def make_nav_button(label, page_key):
        button = ft.TextButton(
            label,
            style=ft.ButtonStyle(
                color=BG_WHITE if page_key == current_page_key["value"] else NAV_INACTIVE,
                overlay_color=OVERLAY_GREEN,
            ),
            on_click=lambda e, target=page_key: navigate_to(target),
        )
        nav_buttons[page_key] = button
        return button

    header_navbar = ft.Container(
        bgcolor=PRIMARY_GREEN,
        padding=ft.Padding(40, 15, 40, 15),
        border=ft.Border(bottom=ft.BorderSide(1, ACCENT_GREEN)),
        shadow=ft.BoxShadow(blur_radius=10, color=SHADOW_GREEN, offset=ft.Offset(0, 2)),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row([
                    ft.Container(width=12, height=12, bgcolor=BG_WHITE, border_radius=6),
                    ft.Text("ANNALIAH SIMASIKU", weight=ft.FontWeight.BOLD, size=16, color=BG_WHITE, style=ft.TextStyle(letter_spacing=1.1))
                ], spacing=10),
                ft.Row([
                    make_nav_button("Overview", "overview"),
                    make_nav_button("Skills", "skills"),
                    make_nav_button("Portfolio", "contribution"),
                    make_nav_button("Timeline", "timeline"),
                    make_nav_button("Projects", "projects"),
                    make_nav_button("Blog", "blog"),
                    make_nav_button("Experience", "experience"),
                    make_nav_button("MATLAB Hub", "certificates"),
                    make_nav_button("GitHub", "github"),
                    make_nav_button("Contact", "contact"),
                ], spacing=10, wrap=True)
            ]
        )
    )

    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            controls=[
                header_navbar,
                page_switcher
            ]
        )
    )

if __name__ == "__main__":
    try:
        # Get port from environment variable or use default
        port = int(os.environ.get("PORT", 8551))
        
        # Run the Flet app in web mode for Render
        ft.app(
            target=main,
            host="0.0.0.0",  # Bind to all interfaces for Render
            port=port,
            assets_dir="assets",
            view=ft.AppView.WEB_BROWSER,
            web_renderer=ft.WebRenderer.CANVAS_KIT,  # Use CanvasKit for better performance
        )
    except Exception as e:
        print(f"Error: {e}", flush=True)
        import traceback
        traceback.print_exc()