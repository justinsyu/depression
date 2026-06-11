---
layout: default
title: Bipolar depression
permalink: /topics/bipolar-depression/
description: Marketed atypical antipsychotics and the multi-mechanism investigational pipeline for bipolar depression.
---

{% assign rows = site.data.treatments | where_exp: "t", "t.indication_tags contains 'bipolar-depression'" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Bipolar depression</h1>
  <p class="lead">Depressive episodes of bipolar I and bipolar II disorder are treated by several marketed atypical antipsychotics and have a broad, multi-mechanism investigational pipeline.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>Marketed options include the atypical antipsychotics cariprazine, lumateperone, lurasidone, and quetiapine, plus the olanzapine-fluoxetine combination. The investigational pipeline spans ion channels (azetukalner), thyroid hormone receptor agonism (ABX-002), kappa-opioid antagonism (icalcaprant), the P2X7 antagonist JNJ-55308942, and anti-inflammatory and cannabinoid strategies, reflecting a wider mechanistic spread than the marketed set.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
