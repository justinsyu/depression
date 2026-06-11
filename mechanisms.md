---
layout: default
title: Mechanisms
permalink: /mechanisms/
description: Drug class and mechanism categories for depression treatments, pairing marketed agents with the Phase 2 or later pipeline in the same class.
---

<section class="hero">
  <h1>Mechanisms</h1>
  <p class="lead">Drug class and mechanism categories. Where a class spans both, the page shows marketed agents and the Phase 2 or later pipeline side by side, ordered by number of treatments.</p>
</section>

<section>
  <ul class="document-list company-card-grid">
    {% for mech in site.data.mechanisms %}
      <li data-company-color="true" style="--card-primary: var(--accent-navy); --card-secondary: var(--accent-teal); --card-accent: var(--accent-pink);">
        <a class="topic-card-link" href="{{ '/mechanisms/' | append: mech.slug | append: '/' | relative_url }}">
          <span class="topic-card-title">{{ mech.name }}</span>
          <span class="topic-card-meta">{{ mech.count }} treatments &middot; {{ mech.branded_count }} branded &middot; {{ mech.investigational_count }} investigational</span>
          <span class="topic-card-description">{{ mech.description }}</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>
