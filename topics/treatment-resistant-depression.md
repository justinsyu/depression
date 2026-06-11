---
layout: default
title: Treatment-resistant depression
permalink: /topics/treatment-resistant-depression/
description: Marketed options and the investigational pipeline for treatment-resistant depression.
---

{% assign rows = site.data.treatments | where_exp: "t", "t.indication_tags contains 'treatment-resistant-depression'" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Treatment-resistant depression</h1>
  <p class="lead">Treatment-resistant depression, defined as an inadequate response to two or more antidepressants, is addressed by both marketed agents and a large investigational pipeline.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>Marketed options include esketamine (Spravato), which in 2025 became the first monotherapy approved for the indication, and the olanzapine-fluoxetine combination (Symbyax). The investigational set is led by psilocybin and 5-MeO-DMT programs and by glutamatergic candidates, reflecting the field's focus on rapid-acting and mechanistically novel agents for patients who have not responded to standard antidepressants.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
