# ML Research Portfolio — Morgan Wang

A standalone, extensible index of independent machine learning research work. The portfolio is hosted on GitHub Pages. Each study keeps its own repository, full report, source code, data attribution and reproducibility instructions. It is not a formal course submission.

- Portfolio: https://hbycwyh2008.github.io/ML-Research-Portfolio/
- First study: [Bike Sharing ML Research](https://hbycwyh2008.github.io/Bike-Sharing-ML-Research/)
- [Bike Sharing repository](https://github.com/hbycwyh2008/Bike-Sharing-ML-Research)

## Add a project

1. Publish the new study independently, preferably with Proposal, Midterm, Final Report and Reproduce pages.
2. Add an entry with a unique slug to `data/projects.json`. Use real experiment results, links, and an attributed figure if applicable. Do not list planned work as published.
3. If using a figure, add it to `docs/assets/` and provide a useful alternative text and caption.
4. Run `python src/build_site.py` and `python -m unittest discover -s tests -v`.
5. Commit the registry and generated website to main. GitHub Pages publishes `main/docs`.

The site uses HTML/CSS and a Python standard library build script. No external runtime or production server is required.

For the first study, the demand plot is reused from the original Bike Sharing research report and refers to the UCI Bike Sharing dataset (CC BY 4.0, https://doi.org/10.24432/C5W894).
