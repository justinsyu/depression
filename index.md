---
layout: default
title: Depression Treatments Archive
description: Structured catalog of branded marketed medications and Phase 2 or later investigational treatments for depression, browsable by company, indication, and mechanism.
---

{% assign treatments = site.data.treatments %}
{% assign branded = treatments | where: "type", "Branded marketed" %}
{% assign invest = treatments | where: "type", "Investigational" %}

<section class="hero">
  <h1>Branded and investigational treatments for depression</h1>
  <p class="lead">A structured catalog of {{ branded | size }} branded marketed medications and {{ invest | size }} Phase 2 or later investigational candidates for depression, across {{ site.data.companies | size }} companies. Browse by company, depression subtype, or mechanism. Each record links to its source.</p>
</section>

<section class="summary-grid" aria-label="Archive summary">
  <div>
    <strong>Treatments</strong>
    <span>{{ treatments | size }}</span>
  </div>
  <div>
    <strong>Branded</strong>
    <span>{{ branded | size }}</span>
  </div>
  <div>
    <strong>Investigational</strong>
    <span>{{ invest | size }}</span>
  </div>
  <div>
    <strong>Companies</strong>
    <span>{{ site.data.companies | size }}</span>
  </div>
</section>

<section>
  <h2>Browse</h2>
  <ul class="document-list">
    <li>
      <a class="topic-card-link" href="{{ '/treatments/' | relative_url }}">
        <span class="topic-card-title">All treatments</span>
        <span class="topic-card-description">The complete sortable table of every branded and investigational record, each linking to its own page.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/topics/' | relative_url }}">
        <span class="topic-card-title">Topics</span>
        <span class="topic-card-description">Analytical entry points by mechanism class and depression subtype, each with a short narrative and the relevant treatments.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/infographics/' | relative_url }}">
        <span class="topic-card-title">Infographics</span>
        <span class="topic-card-description">Charts of the archive: pipeline by stage, mechanism distribution, company activity, and indication coverage.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/news/' | relative_url }}">
        <span class="topic-card-title">News</span>
        <span class="topic-card-description">A curated timeline of approvals, trial readouts, discontinuations, and acquisitions.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/companies/' | relative_url }}">
        <span class="topic-card-title">Companies</span>
        <span class="topic-card-description">Per-company landing pages for pharmaceutical companies and academic or government investigators.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/indications/' | relative_url }}">
        <span class="topic-card-title">Indications</span>
        <span class="topic-card-description">Depression subtype entry points: MDD, treatment-resistant, bipolar, postpartum, and more.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/mechanisms/' | relative_url }}">
        <span class="topic-card-title">Mechanisms</span>
        <span class="topic-card-description">Drug class categories, pairing marketed agents with the Phase 2 or later pipeline in the same class.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/methodology/' | relative_url }}">
        <span class="topic-card-title">Methodology</span>
        <span class="topic-card-description">How the catalog was assembled with parallel research agents and how saturation was assessed.</span>
      </a>
    </li>
  </ul>
</section>

<section>
  <h2>Indications</h2>
  <ul class="document-list company-card-grid">
    {% for ind in site.data.indications %}
      <li data-company-color="true" style="--card-primary: var(--accent-navy); --card-secondary: var(--accent-teal); --card-accent: var(--accent-pink);">
        <a class="topic-card-link" href="{{ '/indications/' | append: ind.slug | append: '/' | relative_url }}">
          <span class="topic-card-title">{{ ind.name }}</span>
          <span class="topic-card-meta">{{ ind.branded_count }} branded &middot; {{ ind.investigational_count }} investigational</span>
          <span class="topic-card-description">{{ ind.description }}</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>

<section>
  <h2>Data downloads</h2>
  <ul class="document-list">
    <li>
      <a class="topic-card-link" href="{{ '/branded_depression_treatments.csv' | relative_url }}">
        <span class="topic-card-title">branded_depression_treatments.csv</span>
        <span class="topic-card-description">{{ branded | size }} branded marketed depression medications with mechanism, indication, approval, regions, and information sources.</span>
      </a>
    </li>
    <li>
      <a class="topic-card-link" href="{{ '/investigational_depression_treatments_phase2plus.csv' | relative_url }}">
        <span class="topic-card-title">investigational_depression_treatments_phase2plus.csv</span>
        <span class="topic-card-description">{{ invest | size }} Phase 2 or later investigational candidates with mechanism category, target indication, phase, status, and trial identifiers.</span>
      </a>
    </li>
  </ul>
</section>
