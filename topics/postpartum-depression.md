---
layout: default
title: Postpartum depression
permalink: /topics/postpartum-depression/
description: Marketed neuroactive steroids and the investigational pipeline for postpartum depression.
---

{% assign rows = site.data.treatments | where_exp: "t", "t.indication_tags contains 'postpartum-depression'" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Postpartum depression</h1>
  <p class="lead">Postpartum depression is the depression subtype with the most distinct drug development, including the first agents developed specifically for the indication.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>Two neuroactive steroids reached the market, the intravenous brexanolone (later withdrawn) and the oral zuranolone, and the investigational pipeline is dominated by further neurosteroids in oral or long-acting form (LPCN 1154A, BRII-296, NORA520, MI078, KH607). It also includes the psychedelic prodrug RE104, which reported a positive Phase 2 trial, and a transdermal estradiol prevention strategy in high-risk participants.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
