---
layout: default
title: TAAR1 and novel monoaminergic agents
permalink: /topics/taar1-and-novel-monoaminergic/
description: TAAR1 agonists, triple reuptake inhibitors, and other novel monoaminergic and dopaminergic candidates for depression.
---

{% assign rows = site.data.treatments | where: "mechanism_slug", "taar1-monoaminergic-dopaminergic" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>TAAR1 and novel monoaminergic agents</h1>
  <p class="lead">A group spanning TAAR1 agonists, novel reuptake inhibitors, and dopaminergic agents. These approaches modulate monoamine signaling through targets other than the classic serotonin and norepinephrine transporters.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>The group includes ulotaront, a TAAR1 agonist studied as adjunctive therapy; the triple reuptake inhibitors centanafadine and liafensine; and solriamfetol, a dopamine-norepinephrine reuptake inhibitor in Phase 3 for major depressive disorder with excessive daytime sleepiness. Several biomarker-stratified candidates from Alto Neuroscience (ALTO-300, ALTO-203, ALTO-100) and dopaminergic strategies such as pramipexole and OSU6162 also fall here.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
