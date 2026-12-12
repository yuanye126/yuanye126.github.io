---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

Education
======
* Ph.D student in Entrepreneurial Finance, Technical University of Munich, ongoing
* M.S. in Computer Science, Technical University of Munich, 2024
* B.S. in Computer Science, Ludwig Maximilian University of Munich, 2021

Research Visits
======
* **December 2026**: Department of Finance, Rotterdam School of Management, Erasmus University Rotterdam, hosted by [Thomas Lambert](https://www.eur.nl/en/people/thomas-lambert).

Work experience
======
* Ongoing: Data Engineer at B.i.Team
  
* 2022-2023: Research Assistant at TU Munich and TU Dresden

* Summer 2022: Consulting Intern at KPMG

* 2021-2022: Business Analytics intern at BNP Paribas


Publications
======
  <ul>{% for post in site.publications reversed %}
    {% if post.category != 'working_papers' %}
      {% include archive-single-cv.html %}
    {% endif %}
  {% endfor %}</ul>

Working Papers
======
  <ul>{% for post in site.publications reversed %}
    {% if post.category == 'working_papers' %}
      {% include archive-single-cv.html %}
    {% endif %}
  {% endfor %}</ul>
  
Talks
======
  <ul>{% for post in site.talks reversed %}
    {% include archive-single-talk-cv.html  %}
  {% endfor %}</ul>
  
Teaching
======
  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
  
Other Roles
======
* Coordinator of [Frontiers in Blockchain](https://www.frontiersin.org/journals/blockchain)
* Reviewer at [Journal of International Financial Markets, Institutions & Money(JIFMIM)](https://www.sciencedirect.com/journal/journal-of-international-financial-markets-institutions-and-money)
* Reviewer at [Small Business Economics(SBE)](https://link.springer.com/journal/11187)
* Reviewer at [Review of Corporate Finance(RCF)](https://www.nowpublishers.com/rcf)
