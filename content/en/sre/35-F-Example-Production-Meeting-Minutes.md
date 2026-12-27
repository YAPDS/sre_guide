{
  "title": "Appendix F. Example Production Meeting Minutes",
  "heading": "Appendix F. Example Production Meeting Minutes",
  "slug": "production-meeting",
  "weight": 48,
  "source": "https://sre.google/sre-book/production-meeting/",
  "license": "CC BY-NC-ND 4.0",
  "previous": "35-e-launch-coordination-checklist",
  "following": "36-bibliography"
}

<a id="appendix_effective-meetings"></a>

<strong>Date</strong>: 2015-10-23

<strong>Attendees</strong>: agoogler, clarac, docbrown, jennifer, martym

<strong>Announcements</strong>:

- Major outage (#465), blew through error budget

<strong>Previous Action Item Review</strong>

- Certify Goat Teleporter for use with cattle (bug 1011101) 

  - Nonlinearities in mass acceleration now predictable, should be able to target accurately in a few days.

<strong>Outage Review</strong>

- New Sonnet (outage 465) 

  - 1.21B queries lost due to cascading failure after interaction between latent bug (leaked file descriptor on searches with no results) + not having new sonnet in corpus + unprecedented &amp; unexpected traffic volume
  - File descriptor leak bug fixed (bug 5554825) and deployed to prod
  - Looking into using flux capacitor for load balancing (bug 5554823) and using load shedding (bug 5554826) to prevent recurrence
  - Annihilated availability error budget; pushes to prod frozen for 1 month unless docbrown can obtain exception on grounds that event was bizarre &amp; unforeseeable (but consensus is that exception is unlikely)

<strong>Paging Events</strong>

- <code>AnnotationConsistencyTooEventual</code>: paged 5 times this week, likely due to cross-regional replication delay between Bigtables. 

  - Investigation still ongoing, see bug 4821600
  - No fix expected soon, will raise acceptable consistency threshold to reduce unactionable alerts

<strong>Nonpaging Events</strong>

- None

<strong>Monitoring Changes and/or Silences</strong>

- <code>AnnotationConsistencyTooEventual</code>, acceptable delay threshold raised from 60s to 180s, see bug 4821600; TODO(martym).

<strong>Planned Production Changes</strong>

- USA-1 cluster going offline for maintenance between 2015-10-29 and 2015-11-02. 

  - No response required, traffic will automatically route to other clusters in region.

<strong>Resources</strong>

- Borrowed resources to respond to sonnet++ incident, will spin down additional server instances and return resources next week
- Utilization at 60% of CPU, 75% RAM, 44% disk (up from 40%, 70%, 40% last week)

<strong>Key Service Metrics</strong>

- <strong>OK</strong> 99ile latency: 88 ms &lt; 100 ms SLO target \[trailing 30 days\]
- <strong>BAD</strong> availability: 86.95% &lt; 99.99% SLO target \[trailing 30 days\]

<strong>Discussion / Project Updates</strong>

- Project Molière launching in two weeks.

<strong>New Action Items</strong>

- TODO(martym): Raise <code>AnnotationConsistencyTooEventual</code> threshold.
- TODO(docbrown): Return instance count to normal and return resources.

---

[Source · Google SRE, Appendix F. Example Production Meeting Minutes](https://sre.google/sre-book/production-meeting/)

Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
