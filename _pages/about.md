---
permalink: /
title: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

👨🏻‍💻 I am a PhD candidate at <a href="https://www.tum.de/" target="_blank" rel="noopener noreferrer">TU Munich</a>.

🔬 My research interests are in blockchain, entrepreneurial finance and AI agent.

📽️ I am also a data engineer at <a href="https://biteam.de" target="_blank" rel="noopener noreferrer">B.i.Team</a>, specializing in Azure Cloud, Databricks, Power BI.

In addition to that, I am an advisor at <a href="https://www.cnoteslab.com" target="_blank" rel="noopener noreferrer">CNoteS</a>, a startup that aims to build the Next Generation Traceable Research Data Platform.

<section class="news" aria-labelledby="news">
  <h2 id="news">News</h2>
  {% assign months = site.data.news | sort: "month" | reverse %}
  {% for group in months %}
    <div class="news__month">
      <time datetime="{{ group.month }}">{{ group.month | append: "-01" | date: "%b %Y" }}</time>
      <ul>
        {% for item in group.items %}
          <li>{{ item | markdownify }}</li>
        {% endfor %}
      </ul>
    </div>
  {% endfor %}
</section>
