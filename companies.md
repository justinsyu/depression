---
layout: default
title: Companies
permalink: /companies/
description: Per-company entry points for pharmaceutical companies and academic or government investigators developing or marketing depression treatments.
---

{% assign industry = site.data.companies | where: "type", "Industry" %}
{% assign academic = site.data.companies | where: "type", "Academic / investigator-initiated" %}
{% assign government = site.data.companies | where: "type", "Government" %}

<section class="hero">
  <h1>Companies</h1>
  <p class="lead">Companies and investigators in the archive, grouped by company type and ordered by number of treatments. Each card links to a per-company page listing its branded and investigational treatments.</p>
</section>

<section>
  <h2>Industry ({{ industry | size }})</h2>
  <ul class="document-list company-card-grid">
    {% for s in industry %}
      <li data-company-color="true" style="--card-primary: {{ s.primary }}; --card-secondary: {{ s.secondary }}; --card-accent: {{ s.accent }};">
        {% assign logo_class = "company-card-logos" %}
        {% if s.logo_class %}{% assign logo_class = logo_class | append: " " | append: s.logo_class %}{% endif %}
        <a class="topic-card-link company-card-link" href="{{ s.page_url | relative_url }}">
          <span class="brand-chip">{{ s.code }}</span>
          {% if s.logo %}
            <span class="{{ logo_class }}" aria-hidden="true">
              <img class="company-card-logo" src="{{ s.logo | relative_url }}" alt="" loading="eager">
              {% if s.logo_label %}
                <span class="company-card-logo-name">{{ s.logo_label }}</span>
              {% endif %}
              {% if s.secondary_logo %}
                <img class="company-card-logo company-card-logo-secondary" src="{{ s.secondary_logo | relative_url }}" alt="" loading="eager">
              {% endif %}
            </span>
          {% endif %}
          <span class="topic-card-title">{{ s.name }}</span>
          <span class="topic-card-meta">{{ s.branded_count }} branded &middot; {{ s.investigational_count }} investigational</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>

<section>
  <h2>Academic and investigator-initiated ({{ academic | size }})</h2>
  <ul class="document-list company-card-grid">
    {% for s in academic %}
      <li data-company-color="true" style="--card-primary: {{ s.primary }}; --card-secondary: {{ s.secondary }}; --card-accent: {{ s.accent }};">
        {% assign logo_class = "company-card-logos" %}
        {% if s.logo_class %}{% assign logo_class = logo_class | append: " " | append: s.logo_class %}{% endif %}
        <a class="topic-card-link company-card-link" href="{{ s.page_url | relative_url }}">
          <span class="brand-chip">{{ s.code }}</span>
          {% if s.logo %}
            <span class="{{ logo_class }}" aria-hidden="true">
              <img class="company-card-logo" src="{{ s.logo | relative_url }}" alt="" loading="eager">
              {% if s.logo_label %}
                <span class="company-card-logo-name">{{ s.logo_label }}</span>
              {% endif %}
              {% if s.secondary_logo %}
                <img class="company-card-logo company-card-logo-secondary" src="{{ s.secondary_logo | relative_url }}" alt="" loading="eager">
              {% endif %}
            </span>
          {% endif %}
          <span class="topic-card-title">{{ s.name }}</span>
          <span class="topic-card-meta">{{ s.branded_count }} branded &middot; {{ s.investigational_count }} investigational</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>

{% if government.size > 0 %}
<section>
  <h2>Government ({{ government | size }})</h2>
  <ul class="document-list company-card-grid">
    {% for s in government %}
      <li data-company-color="true" style="--card-primary: {{ s.primary }}; --card-secondary: {{ s.secondary }}; --card-accent: {{ s.accent }};">
        {% assign logo_class = "company-card-logos" %}
        {% if s.logo_class %}{% assign logo_class = logo_class | append: " " | append: s.logo_class %}{% endif %}
        <a class="topic-card-link company-card-link" href="{{ s.page_url | relative_url }}">
          <span class="brand-chip">{{ s.code }}</span>
          {% if s.logo %}
            <span class="{{ logo_class }}" aria-hidden="true">
              <img class="company-card-logo" src="{{ s.logo | relative_url }}" alt="" loading="eager">
              {% if s.logo_label %}
                <span class="company-card-logo-name">{{ s.logo_label }}</span>
              {% endif %}
              {% if s.secondary_logo %}
                <img class="company-card-logo company-card-logo-secondary" src="{{ s.secondary_logo | relative_url }}" alt="" loading="eager">
              {% endif %}
            </span>
          {% endif %}
          <span class="topic-card-title">{{ s.name }}</span>
          <span class="topic-card-meta">{{ s.branded_count }} branded &middot; {{ s.investigational_count }} investigational</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>
{% endif %}
