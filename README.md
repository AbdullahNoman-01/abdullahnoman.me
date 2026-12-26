<div align="center">

<!-- Header Wave Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:07090e,45:1e1b4b,100:0891b2&height=210&section=header&text=abdullahnoman.me&fontSize=56&fontColor=f8fafc&fontAlignY=38&desc=Interactive%20Full-Stack%20Developer%20Portfolio%20%E2%80%A2%20Django%20%2B%20Three.js&descSize=19&descAlignY=58&descColor=38bdf8&animation=fadeIn" width="100%" alt="abdullahnoman.me banner" />

<!-- Animated Typing Subtitle -->
<a href="https://github.com/AbdullahNoman-01/abdullahnoman.me">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=3200&pause=1000&color=00F2FE&center=true&vCenter=true&width=720&lines=Python+%26+Django+Full-Stack+Portfolio;Interactive+3D+WebGL+with+Three.js;Admin-Managed+CMS+%26+Dual-Mode+Resume+Viewer;Built+with+Clean+UI%2C+Dark%2FLight+Themes+%26+AJAX" alt="Typing SVG" />
</a>

<br />

<!-- Tech & Status Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=00f2fe" alt="Three.js" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=111827" alt="JavaScript" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" />
</p>

<p>
  <a href="https://github.com/AbdullahNoman-01/abdullahnoman.me/stargazers">
    <img src="https://img.shields.io/github/stars/AbdullahNoman-01/abdullahnoman.me?style=flat-square&color=8b5cf6&label=Stars" alt="GitHub Stars" />
  </a>
  <a href="https://github.com/AbdullahNoman-01/abdullahnoman.me/network/members">
    <img src="https://img.shields.io/github/forks/AbdullahNoman-01/abdullahnoman.me?style=flat-square&color=00f2fe&label=Forks" alt="GitHub Forks" />
  </a>
  <a href="https://github.com/AbdullahNoman-01/abdullahnoman.me/issues">
    <img src="https://img.shields.io/github/issues/AbdullahNoman-01/abdullahnoman.me?style=flat-square&color=10b981&label=Issues" alt="GitHub Issues" />
  </a>
  <img src="https://img.shields.io/badge/Theme-Dark%20%2F%20Light-0f172a?style=flat-square&labelColor=38bdf8" alt="Dark and Light Theme" />
</p>

<!-- Quick Navigation -->
<p>
  <a href="#-overview">Overview</a> •
  <a href="#-key-features">Features</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-routes--endpoints">Routes</a> •
  <a href="#-database-models">Models</a> •
  <a href="#-getting-started">Setup</a> •
  <a href="#-connect-with-me">Contact</a>
</p>

</div>

---

## ✨ Overview

**`abdullahnoman.me`** is a dynamic, interactive personal portfolio web application for **Md. Abdul Al Noman** — a Computer Science & Engineering student and Full-Stack Developer specializing in **Python, Django, Django REST Framework, and React**.

Rather than a static brochure page, this portfolio combines a **Django-powered CMS backend** with **Three.js 3D WebGL visuals**, scroll-driven animations, a **dual-mode Resume preview & download hub**, and an **AJAX contact workflow** — all wrapped in a custom glassmorphic cyber-dark design system with persistent Dark/Light theme switching.

> [!NOTE]
> Most content — including profile info, avatar, resume file, skills, projects, education, certifications, achievements, and incoming contact messages — is managed dynamically through the built-in **Django Admin Panel**.

---

## 🚀 Key Features

| Module | What It Delivers |
| :--- | :--- |
| **🧊 Interactive 3D Hero** | Draggable Three.js scene with a metallic Torus Knot core, wireframe Icosahedron cage, orbiting particle cloud, dynamic typewriter title, status pill, and 3D tilt avatar card. |
| **🧭 Floating Rail & ScrollSpy** | Left vertical glass pill navigation with `IntersectionObserver` active-section tracking, smooth offset scrolling, and a responsive mobile slide-out drawer. |
| **📜 Scroll-Driven Career Timeline** | Central glowing vertical timeline track with a traveling bead and dynamic progress fill synced to scroll position (`2022` → `NOW`). |
| **🌪️ 3D Vortex Tech Stack Funnel** | Symmetrical inverted-tree skill showcase layered over an animated Three.js wireframe tornado vortex, glowing core sphere, and floating particles. |
| **💼 Pinned Horizontal Project Track** | Vertical-to-horizontal pinned scrolling on desktop (`My Work`), alternating card layouts, live project counter (`01 / XX`), progress bar, and GitHub / Live Demo overlays. |
| **🎓 Academic & Credentials Hub** | Database-driven **Education**, **Certifications** (with credential IDs & verification links), and **Achievements** sections with 3D hover tilt cards. |
| **📄 Dual-Mode Resume Hub** | Dedicated modal offering both an interactive printable **Digital CV** tab and an embedded **PDF Document** viewer (`/resume/view/`), plus one-click download (`/resume/download/`) with static fallback. |
| **📊 GitHub & LeetCode Showcase** | Activity stat cards, JS-generated contribution heatmap grid, LeetCode difficulty breakdown (`Easy / Medium / Hard`), and algorithmic focus topic chips. |
| **📬 AJAX Contact System** | Asynchronous CSRF-protected form (`POST /contact/submit/`) with spinner state, inline alerts, toast notifications, and persistent database storage in Django Admin. |
| **🌗 Design System & Theme Engine** | Custom CSS variables, ambient grid & glowing orbs, cursor spotlight effect, floating back-to-top button, and `localStorage`-persisted Dark / Light mode toggle. |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    Visitor["Visitor Browser\n(HTML / CSS / JS / Three.js)"]

    subgraph Django["Django Application (core + portfolio)"]
        URLs["URL Router\n(core/urls.py → portfolio/urls.py)"]
        Views["Views\nhome_view | contact_submit\ndownload_resume | view_resume"]
        Admin["Django Admin CMS\n(/admin/)"]
        ORM["Django ORM"]
    end

    subgraph Storage["Storage Layer"]
        DB[("SQLite3 DB\n(PostgreSQL-ready)")]
        Media["Media Files\n(avatars, projects, resumes)"]
        Static["Static Assets\n(CSS, JS, fallback resume)"]
    end

    Visitor -- "GET /" --> URLs
    Visitor -- "POST /contact/submit/ (AJAX)" --> URLs
    Visitor -- "GET /resume/view/ & /download/" --> URLs
    URLs --> Views
    Views --> ORM
    Admin --> ORM
    ORM --> DB
    Views --> Media
    Views --> Static
    Views -- "Template Render / JSON / FileResponse" --> Visitor
```

---

## 🛠️ Tech Stack

### Backend & CMS
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite3-003B57?style=flat-square&logo=sqlite&logoColor=white)
![PostgreSQL Ready](https://img.shields.io/badge/PostgreSQL-Ready-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![python-dotenv](https://img.shields.io/badge/python--dotenv-ECD53F?style=flat-square&logo=dotenv&logoColor=111827)
![Pillow](https://img.shields.io/badge/Pillow-Images-3776AB?style=flat-square)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF_Script-1e293b?style=flat-square)

### Frontend & Interactive 3D
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=flat-square&logo=javascript&logoColor=111827)
![Three.js](https://img.shields.io/badge/Three.js-r128-000000?style=flat-square&logo=threedotjs&logoColor=00f2fe)
![Font Awesome](https://img.shields.io/badge/Font_Awesome-6.5.1-528DD7?style=flat-square&logo=fontawesome&logoColor=white)
![Devicon](https://img.shields.io/badge/Devicon-Icons-60BE86?style=flat-square)
![Google Fonts](https://img.shields.io/badge/Fonts-Syne_%7C_Outfit_%7C_JetBrains_Mono-4285F4?style=flat-square&logo=googlefonts&logoColor=white)

> [!TIP]
> `core/settings.py` uses **SQLite3** out of the box for zero-config local development and includes a commented PostgreSQL environment-variable block ready for production.

---

## 🌐 Routes & Endpoints

| Method | Endpoint | View | URL Name | Description |
| :---: | :--- | :--- | :--- | :--- |
| `GET` | `/` | `portfolio.views.home_view` | `home` | Renders the full single-page portfolio with context from all active models. |
| `POST` | `/contact/submit/` | `portfolio.views.contact_submit` | `contact_submit` | Validates and stores contact inquiries in `ContactMessage`, returning JSON feedback. |
| `GET` | `/resume/download/` | `portfolio.views.download_resume` | `download_resume` | Streams the uploaded resume (or static fallback PDF) as an attachment download. |
| `GET` | `/resume/view/` | `portfolio.views.view_resume` | `view_resume` | Serves the PDF inline (`SAMEORIGIN`) for the embedded preview modal iframe. |
| `GET/POST` | `/admin/` | Django Admin | — | Full CMS dashboard to manage portfolio content and read contact messages. |

---

## 🗄️ Database Models

Defined in [`portfolio/models.py`](portfolio/models.py) and registered in [`portfolio/admin.py`](portfolio/admin.py):

| Model | Purpose | Key Admin Features |
| :--- | :--- | :--- |
| `Profile` | Name, title, tagline, status pill, bio, avatar, resume file, availability, and social links. | Grouped fieldsets for Personal Info, Resume Upload, and Social Links. |
| `SkillCategory` | Logical skill grouping with display ordering. | Inline `Skill` table editor (`TabularInline`). |
| `Skill` | Individual skill name, proficiency (`1–100`), icon class, badge color, and order. | Category filter + inline editable `proficiency` and `order`. |
| `Project` | Title, slug, category (`fullstack`, `ml`, `frontend`, `backend`), descriptions, image, tech list, demo/GitHub URLs. | Searchable, filterable by category/featured, inline editable. |
| `MLModelShowcase` | Algorithm, evaluation metric label/value, dataset info, architecture, and links. | Ordered showcase entries for ML experiments. |
| `Education` | Degree, institution, field of study, years, grade/CGPA, and description. | Custom sort order via `order`. |
| `Certification` | Title, issuer, issue date, credential ID, verification URL, and badge image. | Custom sort order via `order`. |
| `Achievement` | Award title, organization, date, description, and Font Awesome icon. | Custom sort order via `order`. |
| `ContactMessage` | Stored visitor inquiries with timestamp and `is_read` status. | Read-only message audit fields + `is_read` filter & search. |

---

## 🌟 Featured Projects Highlighted in Resume CV

| Project | Stack | Links |
| :--- | :--- | :--- |
| **Property Rental & Management System** | Django, Python, PostgreSQL, HTML, CSS, Bootstrap | [GitHub](https://github.com/AbdullahNoman-01/Property-Rental-Management-System) |
| **Restaurant Website** | Django, Python, SQLite, HTML, CSS, Bootstrap | [Live Demo](https://restaurant-website-28vd.onrender.com/) |
| **Bank Account Management API** | Django REST Framework, Python, SQLite | [Live Demo](https://mini-bank-management-system-api.onrender.com/) |

---

## 📁 Project Structure

```text
My portfoilo/
├── core/                       # Django project configuration
│   ├── asgi.py                 # ASGI entry point
│   ├── settings.py             # Settings, dotenv, SQLite/Postgres config, static & media
│   ├── urls.py                 # Root URL routing & DEBUG media/static serving
│   ├── views.py                # Core views module
│   └── wsgi.py                 # WSGI entry point
├── portfolio/                  # Main portfolio app
│   ├── migrations/             # Database migrations
│   ├── admin.py                # Django Admin CMS customization
│   ├── apps.py                 # App config
│   ├── models.py               # 9 relational models
│   ├── tests.py                # Test module placeholder
│   ├── urls.py                 # App-level routes
│   └── views.py                # Home, AJAX contact, resume view & download handlers
├── scripts/
│   └── generate_resume.py      # ReportLab ATS PDF resume generator & profile updater
├── static/
│   ├── css/base.css            # Design system, themes, layouts & animations
│   ├── js/base.js              # Three.js scenes, ScrollSpy, pinned scroll, AJAX, modal
│   └── media/                  # Fallback avatar & resume PDF assets
├── media/                      # User-uploaded content via Django Admin
│   ├── avatars/
│   ├── projects/
│   └── resumes/
├── templates/
│   └── base.html               # Complete single-page portfolio template & Resume modal
├── .gitignore                  # Ignores virtual environments & .env
├── db.sqlite3                  # Default SQLite database
├── manage.py                   # Django CLI entry point
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

---

## ⚡ Getting Started

### Prerequisites
- **Python 3.10+** (tested with virtual environment)
- **Git**

### 1. Clone the Repository

```bash
git clone https://github.com/AbdullahNoman-01/abdullahnoman.me.git
cd abdullahnoman.me
```

### 2. Create & Activate Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables *(Optional)*

Create a `.env` file in the project root if you want to override the development `SECRET_KEY`:

```env
SECRET_KEY=your-strong-secret-key-here
```

*(For PostgreSQL in production, uncomment the PostgreSQL `DATABASES` block in `core/settings.py` and provide `ENGINE`, `NAME`, `USER`, `PASSWORD`, `HOST`, and `PORT` in `.env`.)*

### 5. Apply Migrations & Create Admin Account

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

- **Portfolio:** `http://127.0.0.1:8000/`
- **Django Admin CMS:** `http://127.0.0.1:8000/admin/`

---

## 🧾 Resume PDF Utility Script

The project includes a helper script at [`scripts/generate_resume.py`](scripts/generate_resume.py) that updates the `Profile` record in the database and generates ATS-friendly PDF copies at `static/media/Abdullah_Noman_Resume.pdf` and `static/media/resume.pdf`.

> [!IMPORTANT]
> `scripts/generate_resume.py` requires **ReportLab**, which is not currently listed in `requirements.txt`. Install it separately before running the script:
>
> ```bash
> pip install reportlab
> python scripts/generate_resume.py
> ```

---

## ⚙️ Managing Content Without Code

Log in to **`/admin/`** to customize your live portfolio data:

1. **Profile & Resume** — Update your name, headline, bio, avatar photo, social URLs, availability flag, and upload a fresh PDF/Word resume.
2. **My Work (`Project`)** — Add, reorder, feature, or edit project cards, cover images, technologies, live demos, and GitHub links.
3. **Education, Certifications & Achievements** — Keep academic history, verification URLs, and awards up to date.
4. **Contact Inbox (`ContactMessage`)** — Review incoming form submissions and filter unread messages.

> [!CAUTION]
> Before deploying to production, make sure to set `DEBUG = False`, restrict `ALLOWED_HOSTS`, configure a strong `SECRET_KEY` via environment variables, and serve static/media files through your web server or cloud storage.

---

## 🤝 Connect With Me

<div align="center">

**Md. Abdul Al Noman**  
B.Sc. in Computer Science & Engineering • Jamalpur Science and Technology University  
📍 Chuadanga District, Bangladesh

<p>
  <a href="https://github.com/AbdullahNoman-01">
    <img src="https://img.shields.io/badge/GitHub-AbdullahNoman--01-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="https://linkedin.com/in/abdullahnoman1/">
    <img src="https://img.shields.io/badge/LinkedIn-abdullahnoman1-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://leetcode.com/u/abdullah_noman1/">
    <img src="https://img.shields.io/badge/LeetCode-abdullah__noman1-FFA116?style=for-the-badge&logo=leetcode&logoColor=111827" alt="LeetCode" />
  </a>
  <a href="mailto:abdullahalnoman4343n@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact_Me-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <a href="https://www.facebook.com/abdulal.noman.543792/">
    <img src="https://img.shields.io/badge/Facebook-Connect-1877F2?style=for-the-badge&logo=facebook&logoColor=white" alt="Facebook" />
  </a>
</p>

<br />

<sub>If you find this portfolio helpful or inspiring, consider giving it a ⭐ on GitHub!</sub>

<!-- Footer Wave Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0891b2,55:1e1b4b,100:07090e&height=110&section=footer" width="100%" alt="footer wave" />

</div>
