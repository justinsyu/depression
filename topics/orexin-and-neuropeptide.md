---
layout: default
title: Orexin and neuropeptide approaches
permalink: /topics/orexin-and-neuropeptide/
description: Orexin receptor antagonists and neuropeptide-targeted candidates for depression.
---

{% assign rows = site.data.treatments | where: "mechanism_slug", "orexin-neuropeptide" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Orexin and neuropeptide approaches</h1>
  <p class="lead">Targets in the sleep-wake and stress-signaling systems, reached through orexin receptor antagonism and neuropeptide modulation.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>The most advanced is seltorexant, a selective orexin-2 receptor antagonist that reported a positive pivotal trial in adjunctive major depressive disorder with insomnia symptoms. The group also includes the orexin-1 antagonist JNJ-61393215, Eli Lilly's Phase 3 peptide brenipatide, and repurposed dual orexin receptor antagonists (suvorexant, lemborexant) studied in investigator-led trials.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
