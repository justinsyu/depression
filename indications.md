---
layout: default
title: Indications
permalink: /indications/
description: Depression subtype entry points covering major depressive disorder, treatment-resistant depression, bipolar depression, postpartum depression, adjunctive MDD, and seasonal affective disorder.
---

<section class="hero">
  <h1>Indications</h1>
  <p class="lead">Depression subtype entry points. Each page lists the branded and investigational treatments that target that population. A treatment can appear under more than one subtype.</p>
</section>

<section>
  <ul class="document-list company-card-grid">
    {% for ind in site.data.indications %}
      <li data-company-color="true" style="--card-primary: var(--accent-navy); --card-secondary: var(--accent-teal); --card-accent: var(--accent-pink);">
        <a class="topic-card-link" href="{{ '/indications/' | append: ind.slug | append: '/' | relative_url }}">
          <span class="topic-card-title">{{ ind.name }}</span>
          <span class="topic-card-meta">{{ ind.count }} treatments &middot; {{ ind.branded_count }} branded &middot; {{ ind.investigational_count }} investigational</span>
          <span class="topic-card-description">{{ ind.description }}</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>
