# IITD course finder

An installable web app for IIT Delhi students. It works offline and needs no account.

- **Find courses:** filter 1,263 courses by credits, hours per week, L-T-P, labs, tutorials, department, and OC / core / elective for your B.Tech programme. Results are ranked from easiest to hardest.
- **Shortlist:** star courses and see their total credits.
- **CGPA:** work out the SGPA you need for a target CGPA, or the CGPA an expected SGPA leads to.

Everything you enter stays in your browser.

## Install

Open the site on your phone, then:

- **Android (Chrome):** tap **Install app**, or menu > Add to Home screen.
- **iPhone (Safari):** Share > Add to Home Screen.

## Run it locally

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly does not work, because the page loads its data with `fetch`.

## Host it on GitHub Pages

Settings > Pages > Deploy from a branch > `main`, `/ (root)`. There is no build step.

## About the difficulty score

It is an estimate, not grading data. It combines weekly hours, course level, prerequisite depth and how mathematical the syllabus is (an AI rating from 0 to 3). It knows nothing about professors or grading leniency. You can change the weights, or paste real grade averages to replace the estimate.

## Data

Collected in December 2026 from IIT Delhi's [curriculum site](https://curriculum.iitd.ac.in/) (2025 onwards). Known gaps:

- Courses with no published details are missing, including some 3000-level core courses.
- 5000 and 6000 level courses, projects and non-graded courses are mostly left out.
- It does not say which courses are running in a given semester.

To correct or add courses, edit the text files in `data/` and run `python3 data/build.py`.

This is a student project, not an official IIT Delhi site. Check the official curriculum before you register.
