{
  "title": "Appendix C. Example Incident State Document",
  "heading": "Appendix C. Example Incident State Document",
  "slug": "incident-document",
  "weight": 45,
  "source": "https://sre.google/sre-book/incident-document/",
  "license": "CC BY-NC-ND 4.0",
  "previous": "35-b-a-collection-of-best-practices-for-production-services",
  "following": "35-d-example-postmortem"
}

<a id="appendix_managing-incidents_template"></a>

<strong>Shakespeare Sonnet++ Overload: 2015-10-21</strong><br> Incident management info: <em>https://incident-management-cheat-sheet</em>

<em>(Communications lead to keep summary updated.)</em><br><strong>Summary</strong>: Shakespeare search service in cascading failure due to newly discovered sonnet not in search index.

<strong>Status</strong>: active, incident #465

<strong>Command Post(s)</strong>: <code>#shakespeare</code> on IRC

<strong>Command Hierarchy</strong> <em>(all responders)</em>

- Current Incident Commander: jennifer

  - Operations lead: docbrown
  - Planning lead: jennifer
  - Communications lead: jennifer
- Next Incident Commander: <em>to be determined</em>

<em>(Update at least every four hours and at handoff of Comms Lead role.)</em><br><strong>Detailed Status</strong> (last updated at 2015-10-21 15:28 UTC by jennifer)

<strong>Exit Criteria:</strong>

- New sonnet added to Shakespeare search corpus <strong>TODO</strong>
- Within availability (99.99%) and latency (99%ile &lt; 100 ms) SLOs for 30+ minutes <strong>TODO</strong>

<strong>TODO list and bugs filed:</strong>

- Run MapReduce job to reindex Shakespeare corpus <strong>DONE</strong>
- Borrow emergency resources to bring up extra capacity <strong>DONE</strong>
- Enable flux capacitor to balance load between clusters (Bug 5554823) <strong>TODO</strong>

<strong>Incident timeline</strong> <em>(most recent first: times are in UTC)</em>

- 2015-10-21 15:28 UTC jennifer

  - Increasing serving capacity globally by 2x
- 2015-10-21 15:21 UTC jennifer

  - Directing all traffic to USA-2 sacrificial cluster and draining traffic from other clusters so they can recover from cascading failure while spinning up more tasks
  - MapReduce index job complete, awaiting Bigtable replication to all clusters
- 2015-10-21 15:10 UTC martym

  - Adding new sonnet to Shakespeare corpus and starting index MapReduce
- 2015-10-21 15:04 UTC martym

  - Obtains text of newly discovered sonnet from <em>shakespeare-discuss@</em> mailing list
- 2015-10-21 15:01 UTC docbrown

  - Incident declared due to cascading failure
- 2015-10-21 14:55 UTC docbrown

  - Pager storm, <code>ManyHttp500s</code> in all clusters

---

[Source · Google SRE, Appendix C. Example Incident State Document](https://sre.google/sre-book/incident-document/)

Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
