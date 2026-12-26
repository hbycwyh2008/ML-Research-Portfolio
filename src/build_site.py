"""Build a dependency-free, static project portfolio from data/projects.json."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

def e(value):
    return escape(str(value), quote=True)

def project(p):
    metrics = "".join(f'<div><strong>{e(m["value"])}</strong><span>{e(m["label"])}</span></div>' for m in p.get("metrics", []))
    methods = "".join(f'<li>{e(m)}</li>' for m in p.get("methods", []))
    milestones = "".join(f'<a href="{e(m["url"])}">{e(m["label"])} <span aria-hidden="true">↗</span></a>' for m in p.get("milestones", []))
    figure = ""
    if p.get("image"):
        figure = f'<figure><img src="{e(p["image"])}" alt="{e(p["image_alt"])}" width="1274" height="492"><figcaption>{e(p.get("image_caption", ""))}</figcaption></figure>'
    return f'''
    <article class="project" id="{e(p["slug"])}">
      <div class="project-copy">
        <p class="category">{e(p["category"])}</p>
        <h3><a href="{e(p["report_url"])}">{e(p["title"])}</a></h3>
        <p class="summary">{e(p["summary"])}</p>
        <div class="metrics">{metrics}</div>
        <p class="finding"><strong>Key finding.</strong> {e(p["finding"])}</p>
        <ul class="methods" aria-label="Methods">{methods}</ul>
        <div class="links"><a class="primary" href="{e(p["report_url"])}">Explore project <span aria-hidden="true">↗</span></a><a class="secondary" href="{e(p["repository_url"])}">Source code <span aria-hidden="true">↗</span></a></div>
      </div>
      <div class="project-evidence">
        {figure}
        <div class="reports"><h4>Research documents</h4><div class="report-links">{milestones}</div></div>
      </div>
    </article>'''

def build():
    projects = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
    if len({p["slug"] for p in projects}) != len(projects):
        raise ValueError("Project slugs must be unique.")
    cards = "\n".join(project(p) for p in projects)
    noun = "project" if len(projects) == 1 else "projects"
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Morgan Wang’s independent machine learning research portfolio, with reproducible experiments and project reports.">
<title>Morgan Wang | ML Research Portfolio</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar">
  <div class="wrap header-inner">
    <a href="./" class="wordmark">Morgan Wang<span> ML Research</span></a>
    <nav aria-label="Main navigation">
      <a href="#projects">Projects</a><a href="#interests">Research interests</a><a href="#about">About</a>
      <a class="github" href="https://github.com/hbycwyh2008">GitHub ↗</a>
    </nav>
  </div>
</header>
<main id="main">
  <section class="hero wrap">
    <div>
      <p class="eyebrow">Independent research portfolio</p>
      <h1>Machine learning,<br><em>through experiments.</em></h1>
      <p class="lead">I’m Morgan Wang, a computer science educator developing a research portfolio in machine learning through reproducible experiments, critical evaluation and clear documentation.</p>
      <a class="primary" href="#projects">Explore research <span aria-hidden="true">↓</span></a>
    </div>
    <aside class="approach">
      <h2>Research approach</h2>
      <ol>
        <li><strong>Formulate</strong><span>Define a research question and a testable hypothesis.</span></li>
        <li><strong>Experiment</strong><span>Compare models under a consistent evaluation design.</span></li>
        <li><strong>Evaluate</strong><span>Analyze errors, limitations and alternative explanations.</span></li>
        <li><strong>Reproduce</strong><span>Publish reports, code and evidence together.</span></li>
      </ol>
    </aside>
  </section>
  <section class="section wrap" id="projects">
    <div class="section-heading"><div><h2>Research projects</h2><p>Completed independent studies with accessible reports and code.</p></div><span class="count">{len(projects)} published {noun}</span></div>
    <div class="project-list">{cards}</div>
  </section>
  <section class="section interests" id="interests"><div class="wrap">
    <div class="section-heading"><div><h2>Research interests</h2><p>Future study directions, not completed projects.</p></div></div>
    <div class="interest-grid">
      <article><h3>Supervised learning</h3><p>Classification, generalization, regularization, model complexity and error analysis.</p></article>
      <article><h3>Unsupervised learning</h3><p>High-dimensional structure, clustering, PCA, mixture models and representation learning.</p></article>
      <article><h3>Deep learning</h3><p>Neural networks, computer vision and the evaluation of learned representations.</p></article>
    </div>
  </div></section>
  <section class="section wrap about" id="about">
    <div><h2>About</h2><p>My focus is connecting mathematical understanding with practical experimentation in machine learning. This portfolio records independent learning and research practice; it is not a collection of peer-reviewed publications or official university submissions.</p></div>
    <a class="secondary" href="https://github.com/hbycwyh2008">GitHub profile ↗</a>
  </section>
</main>
<footer><div class="wrap footer-inner"><span>Morgan Wang · ML Research Portfolio</span><a href="https://github.com/hbycwyh2008/ML-Research-Portfolio">Portfolio source ↗</a></div></footer>
</body>
</html>'''
    (DOCS / "index.html").write_text(html, encoding="utf-8")
    return html

if __name__ == "__main__":
    build()
