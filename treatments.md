---
layout: default
title: All depression treatments
permalink: /treatments/
description: The complete sortable table of branded marketed and Phase 2 or later investigational depression treatments.
---

{% assign treatments = site.data.treatments %}
{% assign branded = treatments | where: "type", "Branded marketed" %}
{% assign invest = treatments | where: "type", "Investigational" %}

<section class="hero">
  <h1>All treatments</h1>
  <p class="lead">Every record in the archive, branded and investigational, in one sortable table. Use the controls to sort by development stage, name, company, indication, mechanism, or type. Each row links to its source.</p>
</section>

<section class="summary-grid" aria-label="Treatment summary">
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
  {% include treatment_list.html treatments=treatments sort_by="stage" sort_dir="desc" %}
</section>
