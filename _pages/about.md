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
  {% assign groups = site.data.news %}
  {% if site.data.github_news %}
    {% assign groups = site.data.github_news | concat: groups %}
  {% endif %}
  {% assign months = groups | group_by: "month" | sort: "name" | reverse %}
  {% for group in months limit: 8 %}
    <div class="news__month">
      <time datetime="{{ group.name }}">{{ group.name | append: "-01" | date: "%b %Y" }}</time>
      <ul>
        {% for batch in group.items %}
          {% for item in batch.items %}
            {% if item.url %}
              <li>{{ item.before | escape }} <a href="{{ item.url | escape }}">{{ item.title | escape }}</a>{{ item.after | escape }}</li>
            {% else %}
              <li>{{ item | markdownify }}</li>
            {% endif %}
          {% endfor %}
        {% endfor %}
      </ul>
    </div>
  {% endfor %}
</section>
