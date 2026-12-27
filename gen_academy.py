#!/usr/bin/env python3
import argparse
import datetime
import html
import os
import random
import re

DEPARTMENTS = {
    "Computer Science": [
        "Introduction to Programming", "Data Structures and Algorithms",
        "Web Development Foundations", "Databases and SQL",
        "Operating Systems Concepts", "Computer Networks",
        "Software Design Patterns", "Discrete Mathematics for Computing",
    ],
    "Mathematics": [
        "College Algebra", "Precalculus", "Calculus I", "Calculus II",
        "Linear Algebra", "Probability and Statistics",
        "Number Theory", "Mathematical Reasoning and Proof",
    ],
    "Data Science": [
        "Foundations of Data Science", "Data Visualization",
        "Statistical Learning", "Python for Data Analysis",
        "Machine Learning Basics", "Working with Spreadsheets",
        "Data Ethics and Privacy",
    ],
    "Information Technology": [
        "IT Essentials", "Systems Administration", "Cloud Computing Fundamentals",
        "Networking and Infrastructure", "Help Desk and User Support",
        "Virtualization Basics", "Automation and Scripting",
    ],
    "Digital Media and Design": [
        "Principles of Design", "Typography and Layout",
        "Digital Illustration", "User Experience Foundations",
        "Introduction to Video Production", "Photography Basics",
        "Motion Graphics",
    ],
    "Cybersecurity": [
        "Introduction to Cybersecurity", "Network Defense",
        "Cryptography Fundamentals", "Secure Coding Practices",
        "Digital Forensics", "Risk and Compliance",
    ],
    "Business and Entrepreneurship": [
        "Principles of Business", "Introduction to Marketing",
        "Financial Literacy", "Project Management",
        "Entrepreneurship Lab", "Business Communication",
    ],
    "Applied Sciences": [
        "Introduction to Physics", "General Chemistry",
        "Environmental Science", "Human Biology",
        "Scientific Research Methods", "Astronomy and the Solar System",
    ],
    "Writing and Communication": [
        "Academic Writing", "Public Speaking", "Technical Writing",
        "Rhetoric and Argument", "Creative Writing Workshop",
        "Media Literacy",
    ],
    "Robotics and Engineering": [
        "Introduction to Engineering", "Fundamentals of Robotics",
        "Electronics and Circuits", "Computer-Aided Design",
        "Mechatronics", "Engineering Design Challenge",
    ],
}

TOPICS = [
    "algorithmic thinking", "problem solving", "data analysis", "logical reasoning",
    "collaborative projects", "critical inquiry", "experimental methods",
    "quantitative reasoning", "design principles", "systems thinking",
    "research skills", "computational tools", "written communication",
    "ethical reasoning", "applied mathematics", "scientific literacy",
]
SKILLS = [
    "independent research", "peer collaboration", "clear written communication",
    "structured problem decomposition", "evidence-based reasoning",
    "iterative design", "attention to detail", "time management",
    "self-directed learning", "analytical thinking",
]
CAREERS = [
    "further study at the university level", "internships in the field",
    "entry-level technical roles", "research assistantships",
    "capstone and portfolio projects", "regional academic competitions",
    "community service learning", "advanced placement coursework",
]
SENTENCES = [
    "Students in the {dept} program build a strong foundation in {topic} through structured coursework and guided practice.",
    "The {course} course introduces learners to {topic}, with an emphasis on {skill} and real-world application.",
    "Throughout the term, participants develop {skill} while exploring core ideas in {topic}.",
    "Coursework combines lectures, reading, and hands-on laboratory work so that students can connect theory to practice.",
    "Instructors guide small cohorts through weekly assignments designed to reinforce {topic} and encourage {skill}.",
    "By the end of the program, graduates are well prepared for {career}.",
    "Our curriculum is reviewed each year to keep pace with developments in {dept} and the broader academic community.",
    "Learners are encouraged to pursue {career} as they progress through the sequence of courses.",
    "Each module pairs conceptual instruction with practical exercises that strengthen {skill}.",
    "The department maintains small class sizes so that every student receives individual feedback and mentorship.",
    "Assessment is based on projects, written reflection, and collaborative work rather than high-stakes testing alone.",
    "Faculty hold regular office hours and support students in building a portfolio of completed work.",
    "Readings and resources are drawn from open educational materials and reviewed classroom texts.",
    "Students completing this course will be ready to advance to more specialized study in {dept}.",
]
NAME_A = [
    "Northfield", "Brightwater", "Cedar Ridge", "Summit", "Lakeview", "Westgate",
    "Hillcrest", "Maplewood", "Clearview", "Stonebridge", "Fairmont", "Riverside",
    "Oakhaven", "Highland", "Greenfield", "Meridian", "Parkview", "Ashford",
    "Brookline", "Kingsley", "Easton", "Lincoln Park", "Harborview", "Crestwood",
]
NAME_B = [
    "Academy", "Learning Academy", "Preparatory Academy", "Institute of Learning",
    "Academy of Science and Technology", "College Preparatory School",
    "Academy for Computing and Design", "Learning Center", "Academy of Applied Studies",
]
TAGLINES = [
    "Learning that lasts a lifetime.",
    "Where curiosity meets opportunity.",
    "Preparing students for college and career.",
    "A community of learners and makers.",
    "Rigorous academics, real-world skills.",
    "Study. Build. Grow.",
    "Education for the next generation of problem solvers.",
    "Small classes, big ideas.",
]
FIRST = [
    "Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Sam", "Jamie",
    "Avery", "Quinn", "Drew", "Reese", "Harper", "Rowan", "Elliot", "Parker",
    "Dana", "Blake", "Noel", "Sydney", "Marion", "Terry", "Lee", "Robin",
]
LAST = [
    "Carter", "Nguyen", "Patel", "Reyes", "Okafor", "Fischer", "Larson",
    "Marsh", "Delgado", "Holloway", "Underwood", "Castillo", "Bauer", "Feld",
    "Romano", "Hale", "Abbott", "Serrano", "Whitaker", "Kowalski", "Mercer",
]
TITLES = ["Dr.", "Prof.", "Ms.", "Mr.", "Mx."]
NEWS = [
    "{dept} students present projects at the annual showcase",
    "New {course} course added to the {dept} program this term",
    "Academy expands {dept} offerings for the coming year",
    "Students earn recognition in regional {dept} competition",
    "Faculty spotlight: a conversation about teaching {topic}",
    "Open house invites families to explore the {dept} program",
    "Study tips: building {skill} over the semester",
    "Alumni return to mentor students in {dept}",
    "Library adds new resources for {topic}",
    "Registration now open for next term's {dept} courses",
]
ACCENTS = ["#1f6feb", "#0f766e", "#7c3aed", "#b45309", "#be123c", "#2563eb",
           "#047857", "#4338ca", "#9333ea", "#c2410c", "#0e7490", "#1d4ed8"]


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "page"


def e(s):
    return html.escape(str(s), quote=True)


class Site:
    def __init__(self, seed=None, name=None):
        self.rng = random.Random(seed)
        self.name = name or (self.rng.choice(NAME_A) + " " + self.rng.choice(NAME_B))
        self.tagline = self.rng.choice(TAGLINES)
        self.accent = self.rng.choice(ACCENTS)
        self.year = datetime.date.today().year
        depts = list(DEPARTMENTS.items())
        self.rng.shuffle(depts)
        depts = depts[: self.rng.randint(6, 8)]
        self.depts = []
        self.courses = []
        for dname, pool in depts:
            pool = pool[:]
            self.rng.shuffle(pool)
            chosen = pool[: self.rng.randint(4, min(6, len(pool)))]
            clist = []
            for ct in chosen:
                c = {"title": ct, "dept": dname, "slug": "course-" + slug(ct),
                     "code": dname.split()[0][:2].upper() + str(self.rng.randint(101, 480))}
                clist.append(c)
                self.courses.append(c)
            self.depts.append({"name": dname, "slug": "dept-" + slug(dname), "courses": clist})
        self.faculty = []
        used = set()
        for _ in range(self.rng.randint(9, 14)):
            fn = self.rng.choice(FIRST) + " " + self.rng.choice(LAST)
            if fn in used:
                continue
            used.add(fn)
            d = self.rng.choice(self.depts)
            self.faculty.append({"name": fn, "title": self.rng.choice(TITLES),
                                 "slug": "faculty-" + slug(fn), "dept": d["name"]})
        self.news = []
        for i in range(self.rng.randint(7, 10)):
            d = self.rng.choice(self.depts)
            c = self.rng.choice(d["courses"])
            tmpl = self.rng.choice(NEWS)
            headline = tmpl.format(dept=d["name"], course=c["title"],
                                   topic=self.rng.choice(TOPICS), skill=self.rng.choice(SKILLS))
            day = datetime.date.today() - datetime.timedelta(days=i * self.rng.randint(5, 20))
            self.news.append({"title": headline, "slug": "news-" + slug(headline)[:60],
                              "date": day.isoformat(), "dept": d["name"]})

    def ctx(self, dept=None, course=None):
        return {"dept": dept or self.rng.choice(self.depts)["name"],
                "course": course or self.rng.choice(self.courses)["title"],
                "topic": self.rng.choice(TOPICS), "skill": self.rng.choice(SKILLS),
                "career": self.rng.choice(CAREERS)}

    def para(self, n, dept=None, course=None):
        c = self.ctx(dept, course)
        picks = self.rng.sample(SENTENCES, min(n, len(SENTENCES)))
        return " ".join(p.format(**c) for p in picks)

    def paras(self, k, **kw):
        return "".join("<p>" + e(self.para(self.rng.randint(3, 5), **kw)) + "</p>\n"
                       for _ in range(k))

    def nav(self):
        items = [("index.html", "Home"), ("about.html", "About"),
                 ("academics.html", "Academics"), ("admissions.html", "Admissions"),
                 ("campus-life.html", "Campus Life"), ("faculty.html", "Faculty"),
                 ("resources.html", "Resources"), ("news.html", "News"),
                 ("contact.html", "Contact")]
        return "".join(f'<a href="{h}">{e(t)}</a>' for h, t in items)

    def footer(self):
        progs = "".join(f'<li><a href="{d["slug"]}.html">{e(d["name"])}</a></li>' for d in self.depts)
        pop = "".join(f'<li><a href="{c["slug"]}.html">{e(c["title"])}</a></li>'
                      for c in self.rng.sample(self.courses, min(6, len(self.courses))))
        links = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in
                        [("library.html", "Library"), ("calendar.html", "Academic Calendar"),
                         ("resources.html", "Student Resources"), ("sitemap.html", "Site Map"),
                         ("admissions.html", "Admissions"), ("contact.html", "Contact Us")])
        return f"""<footer>
<div class="fcol"><h4>Programs</h4><ul>{progs}</ul></div>
<div class="fcol"><h4>Popular Courses</h4><ul>{pop}</ul></div>
<div class="fcol"><h4>Quick Links</h4><ul>{links}</ul></div>
<div class="fcol"><h4>{e(self.name)}</h4>
<p>{e(self.name)} is an independent learning academy offering courses in computing,
mathematics, science, design, and the humanities.</p></div>
</footer>
<div class="copyright">&copy; {self.year} {e(self.name)}. An educational institution. All materials for instructional use.</div>"""

    def page(self, fname, title, body, desc):
        doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | {e(self.name)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="education, academy, school, courses, learning, curriculum, students, {e(self.name)}">
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"EducationalOrganization","name":{e_json(self.name)},"description":{e_json(self.tagline)},"url":"index.html"}}
</script>
</head>
<body>
<header class="top">
<div class="brand"><a href="index.html">{e(self.name)}</a><span class="tag">{e(self.tagline)}</span></div>
<nav>{self.nav()}</nav>
</header>
<main>
{body}
</main>
{self.footer()}
</body>
</html>
"""
        return fname, doc


def e_json(s):
    import json
    return json.dumps(str(s))


def build(site, outdir):
    os.makedirs(outdir, exist_ok=True)
    pages = []

    featured_depts = "".join(
        f'<div class="card"><h3><a href="{d["slug"]}.html">{e(d["name"])}</a></h3>'
        f'<p>{e(site.para(3, dept=d["name"]))}</p>'
        f'<a class="more" href="{d["slug"]}.html">Explore {e(d["name"])} &raquo;</a></div>'
        for d in site.depts)
    latest = "".join(
        f'<li><span class="date">{e(n["date"])}</span> '
        f'<a href="{n["slug"]}.html">{e(n["title"])}</a></li>' for n in site.news[:5])
    home_body = f"""<section class="hero">
<h1>Welcome to {e(site.name)}</h1>
<p class="lead">{e(site.tagline)}</p>
{site.paras(2)}
<p><a class="btn" href="academics.html">Browse our programs</a>
<a class="btn alt" href="admissions.html">Admissions</a></p>
</section>
<section><h2>Our Programs</h2><div class="cards">{featured_depts}</div></section>
<section><h2>Latest News</h2><ul class="news">{latest}</ul>
<p><a href="news.html">See all news &raquo;</a></p></section>"""
    pages.append(site.page("index.html", "Home", home_body,
                           f"{site.name} is an educational academy offering courses in computing, mathematics, science and design."))

    pages.append(site.page("about.html", "About the Academy",
        f"<h1>About {e(site.name)}</h1>{site.paras(5)}"
        f"<h2>Our Mission</h2>{site.paras(3)}"
        f'<p><a href="faculty.html">Meet our faculty</a> or <a href="academics.html">explore our academics</a>.</p>',
        f"About {site.name}, an independent learning academy."))

    acad_list = "".join(
        f'<div class="card"><h3><a href="{d["slug"]}.html">{e(d["name"])}</a></h3>'
        f'<p>{e(site.para(2, dept=d["name"]))}</p>'
        f'<ul>' + "".join(f'<li><a href="{c["slug"]}.html">{e(c["title"])}</a></li>'
                          for c in d["courses"][:4]) + '</ul></div>'
        for d in site.depts)
    pages.append(site.page("academics.html", "Academics",
        f"<h1>Academics</h1>{site.paras(2)}<div class='cards'>{acad_list}</div>",
        f"Academic programs and courses at {site.name}."))

    for extra, title in [("admissions.html", "Admissions"), ("campus-life.html", "Campus Life"),
                         ("resources.html", "Student Resources"), ("library.html", "Library"),
                         ("calendar.html", "Academic Calendar"), ("contact.html", "Contact Us")]:
        body = f"<h1>{e(title)}</h1>{site.paras(4)}"
        if extra == "contact.html":
            body += ("<h2>Visit Us</h2><p>Our admissions office is open during regular school hours. "
                     "Prospective students and families are welcome to schedule a tour.</p>"
                     "<p>General inquiries: use the contact form in the student portal.</p>")
        body += f'<p><a href="academics.html">Return to academics</a></p>'
        pages.append(site.page(extra, title, body, f"{title} at {site.name}."))

    for d in site.depts:
        clist = "".join(
            f'<li><a href="{c["slug"]}.html">{e(c["code"])} &mdash; {e(c["title"])}</a></li>'
            for c in d["courses"])
        fac = [f for f in site.faculty if f["dept"] == d["name"]]
        faclist = "".join(f'<li><a href="{f["slug"]}.html">{e(f["title"])} {e(f["name"])}</a></li>'
                          for f in fac) or "<li>Faculty listings coming soon.</li>"
        body = (f"<h1>{e(d['name'])}</h1>{site.paras(4, dept=d['name'])}"
                f"<h2>Courses</h2><ul class='courses'>{clist}</ul>"
                f"<h2>Faculty</h2><ul>{faclist}</ul>"
                f'<p><a href="academics.html">All programs</a></p>')
        pages.append(site.page(d["slug"] + ".html", d["name"], body,
                               f"The {d['name']} program at {site.name}."))

    for c in site.courses:
        d = next(x for x in site.depts if x["name"] == c["dept"])
        related = [x for x in d["courses"] if x["slug"] != c["slug"]]
        site.rng.shuffle(related)
        rel = "".join(f'<li><a href="{x["slug"]}.html">{e(x["title"])}</a></li>' for x in related[:4])
        outcomes = "".join(f"<li>{e(site.para(1))}</li>" for _ in range(site.rng.randint(4, 6)))
        syllabus = "".join(f"<li>Unit {i+1}: {e(site.rng.choice(TOPICS).title())}</li>"
                           for i in range(site.rng.randint(6, 10)))
        body = (f'<p class="crumb"><a href="index.html">Home</a> / '
                f'<a href="academics.html">Academics</a> / '
                f'<a href="{d["slug"]}.html">{e(d["name"])}</a></p>'
                f"<h1>{e(c['code'])}: {e(c['title'])}</h1>"
                f"<p class='meta'>Department of {e(c['dept'])}</p>"
                f"{site.paras(4, dept=c['dept'], course=c['title'])}"
                f"<h2>What You Will Learn</h2><ul>{outcomes}</ul>"
                f"<h2>Course Outline</h2><ol>{syllabus}</ol>"
                f"<h2>Related Courses</h2><ul>{rel}</ul>"
                f'<p><a href="{d["slug"]}.html">Back to {e(d["name"])}</a></p>')
        pages.append(site.page(c["slug"] + ".html", c["title"], body,
                               f"{c['title']} ({c['code']}), a course in {c['dept']} at {site.name}."))

    for f in site.faculty:
        courses_taught = [c for c in site.courses if c["dept"] == f["dept"]]
        site.rng.shuffle(courses_taught)
        ct = "".join(f'<li><a href="{c["slug"]}.html">{e(c["title"])}</a></li>'
                     for c in courses_taught[:3])
        body = (f"<h1>{e(f['title'])} {e(f['name'])}</h1>"
                f"<p class='meta'>Department of {e(f['dept'])}</p>"
                f"{site.paras(3, dept=f['dept'])}"
                f"<h2>Courses Taught</h2><ul>{ct}</ul>"
                f'<p><a href="faculty.html">All faculty</a></p>')
        pages.append(site.page(f["slug"] + ".html", f["name"], body,
                               f"{f['title']} {f['name']}, faculty in {f['dept']} at {site.name}."))

    faclist = "".join(
        f'<div class="card"><h3><a href="{f["slug"]}.html">{e(f["title"])} {e(f["name"])}</a></h3>'
        f'<p class="meta">{e(f["dept"])}</p></div>' for f in site.faculty)
    pages.append(site.page("faculty.html", "Faculty",
        f"<h1>Faculty</h1>{site.paras(2)}<div class='cards'>{faclist}</div>",
        f"Faculty and instructors at {site.name}."))

    for n in site.news:
        body = (f"<p class='meta'>{e(n['date'])} &middot; {e(n['dept'])}</p>"
                f"<h1>{e(n['title'])}</h1>{site.paras(4, dept=n['dept'])}"
                f'<p><a href="news.html">More news</a></p>')
        pages.append(site.page(n["slug"] + ".html", n["title"], body, e(n["title"])))
    newslist = "".join(
        f'<li><span class="date">{e(n["date"])}</span> '
        f'<a href="{n["slug"]}.html">{e(n["title"])}</a></li>' for n in site.news)
    pages.append(site.page("news.html", "News",
        f"<h1>News and Announcements</h1><ul class='news'>{newslist}</ul>",
        f"News and announcements from {site.name}."))

    groups = [("Main", ["index.html", "about.html", "academics.html", "admissions.html",
                        "campus-life.html", "faculty.html", "resources.html", "news.html",
                        "library.html", "calendar.html", "contact.html"]),
              ("Programs", [d["slug"] + ".html" for d in site.depts]),
              ("Courses", [c["slug"] + ".html" for c in site.courses]),
              ("Faculty", [f["slug"] + ".html" for f in site.faculty]),
              ("News", [n["slug"] + ".html" for n in site.news])]
    smap = ""
    all_urls = []
    for g, lst in groups:
        all_urls += lst
        smap += f"<h2>{e(g)}</h2><ul>" + "".join(
            f'<li><a href="{u}">{e(u)}</a></li>' for u in lst) + "</ul>"
    pages.append(site.page("sitemap.html", "Site Map", f"<h1>Site Map</h1>{smap}",
                           f"Complete site map for {site.name}."))

    for fname, doc in pages:
        with open(os.path.join(outdir, fname), "w", encoding="utf-8") as fh:
            fh.write(doc)

    with open(os.path.join(outdir, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(CSS.replace("ACCENT", site.accent))
    with open(os.path.join(outdir, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: sitemap.xml\n")
    today = datetime.date.today().isoformat()
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in ["index.html"] + sorted(set(all_urls)):
        sm += f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n"
    sm += "</urlset>\n"
    with open(os.path.join(outdir, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sm)
    return len(pages), site


CSS = """:root{--accent:ACCENT}
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#1a1a1a;line-height:1.6;background:#fff}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
header.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;
padding:18px 28px;border-bottom:3px solid var(--accent);background:#fafafa}
.brand a{font-size:1.5rem;font-weight:bold;color:var(--accent)}
.brand .tag{display:block;font-size:.8rem;color:#666;font-style:italic}
nav{display:flex;flex-wrap:wrap;gap:16px;font-family:Arial,Helvetica,sans-serif;font-size:.92rem}
main{max-width:980px;margin:0 auto;padding:28px}
h1{color:#111;border-bottom:1px solid #ddd;padding-bottom:8px}
h2{color:var(--accent);margin-top:1.6em}
.hero{background:#f6f8fb;padding:32px;border-radius:8px;margin-bottom:24px}
.hero h1{border:0}
.lead{font-size:1.2rem;color:#444}
.btn{display:inline-block;background:var(--accent);color:#fff;padding:10px 18px;border-radius:5px;margin:6px 6px 0 0;font-family:Arial,sans-serif;font-size:.9rem}
.btn.alt{background:#555}
.btn:hover{text-decoration:none;opacity:.9}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.card{border:1px solid #e3e3e3;border-radius:8px;padding:16px;background:#fff}
.card h3{margin:0 0 8px}
.more{font-family:Arial,sans-serif;font-size:.85rem}
.news{list-style:none;padding:0}
.news li{padding:6px 0;border-bottom:1px dotted #ddd}
.date{color:#888;font-size:.85rem;margin-right:8px;font-family:Arial,sans-serif}
.meta{color:#777;font-style:italic}
.crumb{font-size:.85rem;font-family:Arial,sans-serif;color:#777}
ul.courses li{margin:4px 0}
footer{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:24px;
background:#222;color:#ccc;padding:32px 28px;margin-top:40px;font-family:Arial,sans-serif;font-size:.9rem}
footer a{color:#9ec5ff}
footer h4{color:#fff;margin:0 0 10px}
footer ul{list-style:none;padding:0;margin:0}
footer li{padding:3px 0}
.copyright{background:#111;color:#888;text-align:center;padding:14px;font-family:Arial,sans-serif;font-size:.8rem}
"""


def main():
    ap = argparse.ArgumentParser(description="Generate a static academy website.")
    ap.add_argument("--out", default="site", help="output directory")
    ap.add_argument("--name", default=None, help="academy name (default: random)")
    ap.add_argument("--seed", type=int, default=None, help="random seed (default: random each run)")
    args = ap.parse_args()
    site = Site(seed=args.seed, name=args.name)
    n, site = build(site, args.out)
    print(f"Generated '{site.name}'")
    print(f"  {n} pages + style.css + robots.txt + sitemap.xml -> {args.out}/")
    print(f"  accent {site.accent} | {len(site.depts)} departments | {len(site.courses)} courses | {len(site.faculty)} faculty")


if __name__ == "__main__":
    main()
